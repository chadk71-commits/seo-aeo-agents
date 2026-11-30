#!/usr/bin/env python3
"""
AI-visibility tracker: asks every question in config/prompt_panel.yaml to each AI engine
(several times), saves the raw answers, and records whether the agency was mentioned/cited.

Engines run only if their API key is set:
  OPENAI_API_KEY       -> OpenAI Responses API with the web_search tool
  PERPLEXITY_API_KEY   -> Perplexity Sonar
  GEMINI_API_KEY       -> Gemini with Grounding with Google Search
  ANTHROPIC_API_KEY    -> Claude with the web search tool

Safety and cost controls (all keys stay in environment variables, never printed):
  * Preflight: key-shape check, a free "list models" auth check, then ONE real test request per
    engine, before any of the real questions are sent.
  * Errors are classified from the provider's own error code/message: billing (out of credits or
    quota), auth (bad key), model (wrong model name), rate (temporary limit), transient (5xx).
  * rate/transient errors are retried with exponential backoff + jitter, honouring Retry-After.
  * billing/auth/model errors stop that engine immediately (no more requests are sent), and the
    run exits non-zero so GitHub shows a red X.
  * Concurrency is capped (AI_CONCURRENCY, default 2) with a small delay between requests.
  * Resume: answers already collected this ISO week (same panel version) are not asked again.
  * Usage (requests, retries, tokens, web searches) and an estimated cost are written to
    data/ai_usage.csv. Cost needs prices from you (see *_PRICE_* below); none are hardcoded.

Environment (all optional except the keys):
  OPENAI_MODEL, PERPLEXITY_MODEL, GEMINI_MODEL, CLAUDE_MODEL   model names (empty = default)
  AI_CONCURRENCY=2  AI_MAX_RETRIES=5  AI_BACKOFF_BASE=2  AI_BACKOFF_CAP=60  AI_REQUEST_DELAY=0.5
  AI_MAX_OUTPUT_TOKENS=2000  OPENAI_SEARCH_CONTEXT=low
  <ENGINE>_PRICE_IN_PER_M, <ENGINE>_PRICE_OUT_PER_M   USD per 1M input/output tokens
  <ENGINE>_PRICE_PER_SEARCH                           USD per web-search call
  (ENGINE = OPENAI, CLAUDE, GEMINI, PERPLEXITY)

NOTE: API answers are NOT the same as what people see in the ChatGPT/Gemini apps or Google AI
Overviews. Treat this as a consistent trend line, not "what users see".

Usage:
  python scripts/ai_visibility.py                  # real run (resumes this week's partial run)
  python scripts/ai_visibility.py --preflight-only # key + billing + model check, then stop
  python scripts/ai_visibility.py --list-models    # model IDs your OpenAI key can use
  python scripts/ai_visibility.py --dry-run        # fake answers, no API calls
  python scripts/ai_visibility.py --fresh          # ignore earlier answers from this week
Outputs:
  data/ai_answers.csv            one row per (question, engine, sample)   [appended]
  data/ai_visibility_summary.csv one row per (run, engine), 95% ranges    [appended]
  data/ai_usage.csv              one row per (run, engine): requests, tokens, est. cost
  data/ai_raw/<date>/*.json      raw API responses (for audits)
"""
import argparse, concurrent.futures as cf, csv, datetime as dt, json, math, os, random, re, sys, threading, time
from pathlib import Path

from urllib.parse import urlparse

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+")
KEY_RE = re.compile(r"(sk-[A-Za-z0-9_\-\*\.]{4,}|AIza[0-9A-Za-z_\-]{10,}|pplx-[A-Za-z0-9\-]{6,})")
SECRET_ENVS = ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "PERPLEXITY_API_KEY")
TIMEOUT = 120
FATAL = ("billing", "auth", "model")


# ---------- small helpers ----------
def env(name, default=""):
    """Env var, treating an empty value (what GitHub passes for an unset variable) as unset."""
    v = os.getenv(name)
    return v.strip() if v and v.strip() else default


def env_num(name, default, cast=float):
    try:
        return cast(env(name, str(default)))
    except ValueError:
        return default


def redact(text):
    """Remove API keys from any text before it is printed or saved."""
    text = str(text)
    for n in SECRET_ENVS:
        v = os.getenv(n, "").strip()
        if len(v) >= 8:
            text = text.replace(v, "[REDACTED]")
    return KEY_RE.sub("[REDACTED]", text)


class ApiError(Exception):
    def __init__(self, kind, status, code, message, retry_after=None):
        super().__init__(f"{kind}")
        self.kind, self.status, self.code, self.message, self.retry_after = kind, status, code, message, retry_after

    def describe(self):
        return redact(f"[{self.kind}] HTTP {self.status or 'n/a'} code={self.code or 'n/a'}: {self.message}")


def classify(status, body):
    """Map a provider error response to billing / auth / model / rate / transient / bad_request / other."""
    err = body.get("error") if isinstance(body, dict) else None
    if isinstance(err, str):
        err = {"message": err}
    err = err if isinstance(err, dict) else {}
    code = str(err.get("code") or err.get("type") or err.get("status") or "")
    msg = str(err.get("message") or "")[:300]
    low = f"{code} {msg}".lower()
    if any(s in low for s in ("insufficient_quota", "exceeded your current quota", "billing_hard_limit",
                              "credit balance is too low", "insufficient_funds", "out of credits")):
        kind = "billing"
    elif status in (401, 403) or "invalid_api_key" in low or "authentication_error" in low:
        kind = "auth"
    elif status == 404 or "model_not_found" in low:
        kind = "model"
    elif status == 429 or "rate_limit" in low or "resource_exhausted" in low:
        kind = "rate"
    elif status in (408, 409, 500, 502, 503, 504, 529) or "overloaded" in low:
        kind = "transient"
    elif status == 400:
        kind = "bad_request"
    else:
        kind = "other"
    return kind, code, msg


FIX_HINT = {
    "billing": "Out of credits/quota. Add prepaid credits or raise the spend limit in the provider's billing page "
               "(a ChatGPT/Claude subscription does not cover API usage). Then re-run; finished answers are kept.",
    "auth": "The key was rejected. Re-create the key and re-save the GitHub secret (no spaces, quotes or 'Bearer ').",
    "model": "That model name is not available to this key. Run with --list-models (or the 'models' mode of the "
             "workflow) and set the *_MODEL variable to an ID from the list.",
}


# ---------- engines ----------
class Spec:
    def __init__(self, name, key_env, model, models_req, build, parse, label):
        self.name, self.key_env, self.model, self.models_req, self.build, self.parse, self.label = \
            name, key_env, model, models_req, build, parse, label


def spec_openai():
    base = env("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    hdr = {"Authorization": f"Bearer {env('OPENAI_API_KEY')}"}
    model = env("OPENAI_MODEL", "gpt-5.5")

    def build(q, max_out):
        return dict(method="POST", url=f"{base}/responses", headers=hdr, json={
            "model": model, "input": q, "max_output_tokens": max_out,
            "tools": [{"type": "web_search", "search_context_size": env("OPENAI_SEARCH_CONTEXT", "low")}]})

    def parse(j):
        text = " ".join(c.get("text", "") for o in j.get("output", []) if o.get("type") == "message"
                        for c in o.get("content", []))
        if not text.strip() and j.get("status") == "incomplete":
            raise ApiError("other", 200, "incomplete", "answer cut off before any text; raise AI_MAX_OUTPUT_TOKENS")
        u = j.get("usage") or {}
        return text, {"in": u.get("input_tokens", 0), "out": u.get("output_tokens", 0),
                      "searches": sum(1 for o in j.get("output", []) if o.get("type") == "web_search_call")}
    return Spec("openai", "OPENAI_API_KEY", model, dict(method="GET", url=f"{base}/models", headers=hdr),
                build, parse, "OpenAI")


def spec_claude():
    base = env("ANTHROPIC_BASE_URL", "https://api.anthropic.com/v1").rstrip("/")
    hdr = {"x-api-key": env("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"}
    model = env("CLAUDE_MODEL", "claude-sonnet-5-5")

    def build(q, max_out):
        return dict(method="POST", url=f"{base}/messages", headers=hdr, json={
            "model": model, "max_tokens": max_out,
            "tools": [{"type": env("CLAUDE_WEB_SEARCH_TOOL", "web_search_20250305"),
                       "name": "web_search", "max_uses": 3}],
            "messages": [{"role": "user", "content": q}]})

    def parse(j):
        text = " ".join(b.get("text", "") for b in j.get("content", []) if b.get("type") == "text")
        u = j.get("usage") or {}
        return text, {"in": u.get("input_tokens", 0), "out": u.get("output_tokens", 0),
                      "searches": (u.get("server_tool_use") or {}).get("web_search_requests", 0)}
    return Spec("claude", "ANTHROPIC_API_KEY", model, dict(method="GET", url=f"{base}/models", headers=hdr),
                build, parse, "Claude")


def spec_perplexity():
    hdr = {"Authorization": f"Bearer {env('PERPLEXITY_API_KEY')}"}
    model = env("PERPLEXITY_MODEL", "sonar")

    def build(q, max_out):
        return dict(method="POST", url=env("PERPLEXITY_URL", "https://api.perplexity.ai/v1/sonar"), headers=hdr,
                    json={"model": model, "max_tokens": max_out, "messages": [{"role": "user", "content": q}]})

    def parse(j):
        u = j.get("usage") or {}
        return j["choices"][0]["message"]["content"], {"in": u.get("prompt_tokens", 0),
                                                       "out": u.get("completion_tokens", 0), "searches": 0}
    return Spec("perplexity", "PERPLEXITY_API_KEY", model, None, build, parse, "Perplexity")


def spec_gemini():
    key = env("GEMINI_API_KEY")
    model = env("GEMINI_MODEL", "gemini-3.8-flash")
    base = "https://generativelanguage.googleapis.com/v1beta"

    def build(q, max_out):
        return dict(method="POST", url=f"{base}/models/{model}:generateContent", params={"key": key},
                    json={"contents": [{"parts": [{"text": q}]}], "tools": [{"google_search": {}}],
                          "generationConfig": {"maxOutputTokens": max_out}})

    def parse(j):
        parts = (j.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
        u = j.get("usageMetadata") or {}
        return " ".join(p.get("text", "") for p in parts), {"in": u.get("promptTokenCount", 0),
                                                            "out": u.get("candidatesTokenCount", 0), "searches": 0}
    return Spec("gemini", "GEMINI_API_KEY", model, dict(method="GET", url=f"{base}/models", params={"key": key}),
                build, parse, "Gemini")


SPECS = {"openai": spec_openai, "perplexity": spec_perplexity, "gemini": spec_gemini, "claude": spec_claude}


class Runner:
    """One engine's connection: retries, error classification, usage tracking, halting."""

    def __init__(self, spec, args):
        self.spec, self.name, self.args = spec, spec.name, args
        self.lock = threading.Lock()
        self.halt_reason = ""
        self.requests = self.retries = self.ok = self.failed = self.skipped = 0
        self.usage = {"in": 0, "out": 0, "searches": 0}
        self.first_fatal = None

    # one HTTP call, mapped to a dict or ApiError
    def _once(self, req):
        with self.lock:
            self.requests += 1
        try:
            r = requests.request(timeout=TIMEOUT, **req)
        except requests.RequestException as e:
            raise ApiError("transient", None, "network", f"{type(e).__name__}: {redact(e)}"[:200])
        try:
            body = r.json()
        except ValueError:
            body = {}
        if r.ok:
            return body
        kind, code, msg = classify(r.status_code, body)
        ra = None
        try:
            ra = float(r.headers.get("Retry-After", ""))
        except ValueError:
            pass
        raise ApiError(kind, r.status_code, code, msg or r.reason, ra)

    def send(self, req):
        """Call with exponential backoff for rate/transient errors; other errors raise at once."""
        base, cap = env_num("AI_BACKOFF_BASE", 2.0), env_num("AI_BACKOFF_CAP", 60.0)
        attempt = 0
        while True:
            try:
                return self._once(req)
            except ApiError as e:
                if e.kind not in ("rate", "transient") or attempt >= self.args.max_retries:
                    raise
                delay = min(cap, base * (2 ** attempt)) * (0.5 + random.random() / 2)
                if e.retry_after is not None:
                    delay = max(delay, min(e.retry_after, cap))
                with self.lock:
                    self.retries += 1
                print(f"  {self.spec.label}: {e.kind} error (code={e.code or 'n/a'}); retry {attempt + 1}/"
                      f"{self.args.max_retries} in {delay:.1f}s", flush=True)
                time.sleep(delay)
                attempt += 1

    def ask(self, q):
        j = self.send(self.spec.build(q, int(env_num("AI_MAX_OUTPUT_TOKENS", 2000, int))))
        text, u = self.spec.parse(j)
        with self.lock:
            for k in self.usage:
                self.usage[k] += int(u.get(k, 0) or 0)
        return text, j

    def halt(self, err):
        with self.lock:
            if not self.halt_reason:
                self.halt_reason = err.kind
                self.first_fatal = err

    # ---- preflight ----
    def key_report(self):
        raw = os.getenv(self.spec.key_env, "")
        notes = []
        if raw != raw.strip():
            notes.append("has leading/trailing spaces or a newline (stripped)")
        if raw.strip().startswith(("'", '"')) or raw.strip().endswith(("'", '"')):
            notes.append("is wrapped in quotes")
        if raw.strip().lower().startswith("bearer "):
            notes.append("starts with 'Bearer ' (remove it)")
        if self.name == "openai" and not raw.strip().startswith("sk-"):
            notes.append("does not start with 'sk-'")
        if self.name == "claude" and not raw.strip().startswith("sk-ant-"):
            notes.append("does not start with 'sk-ant-'")
        print(f"  {self.spec.label}: {self.spec.key_env} is set (length {len(raw.strip())}); "
              f"{'; '.join(notes) if notes else 'format looks right'}")

    def preflight(self):
        """Returns None if OK, else the fatal ApiError. Sends at most one billable request."""
        self.key_report()
        print(f"  {self.spec.label}: model = {self.spec.model}")
        if self.spec.models_req:  # free auth check: separates a bad key from a billing problem
            try:
                self._once(dict(self.spec.models_req))
                print(f"  {self.spec.label}: key accepted (model list check passed)")
            except ApiError as e:
                if e.kind in ("auth",):
                    return e
                print(f"  {self.spec.label}: model-list check: {e.describe()}")
        try:
            text, _ = self.ask("Reply with the single word OK.")
            print(f"  {self.spec.label}: test request succeeded")
            return None
        except ApiError as e:
            if e.kind in ("rate", "transient"):  # still failing after all backoff retries
                print(f"  {self.spec.label}: still rate-limited after {self.args.max_retries} retries")
            return e


# ---------- scoring ----------
HEDGE_RE = re.compile(r"\b(older|previous(ly)?|former(ly)?|closed|outdated|out[- ]of[- ]date|moved|no longer|"
                      r"old address|stale|different (location|address))\b", re.I)
DEFAULT_OTHER_AGENT = [r"chad\s+(?!kish)[a-z]+"]  # e.g. "Chad Cebula", a different agent at the old street address


def any_match(patterns, text):
    return any(re.search(p, text, re.I) for p in patterns)


def last_end(patterns, text):
    pos = -1
    for p in patterns:
        for m in re.finditer(p, text, re.I):
            pos = max(pos, m.end())
    return pos


def address_flags(cfg, text):
    """(wrong, old_flagged) for the closed-office address.
    wrong        = the old address is given as the agency's address.
    old_flagged  = the answer itself calls the address old/closed/previous (not counted as wrong).
    Ignored when another agent's name is the nearest name before the address."""
    others = list(cfg.get("other_agent_patterns", DEFAULT_OTHER_AGENT)) + [re.escape(c) for c in cfg.get("competitors", [])]
    wrong = flagged = 0
    for pat in cfg["wrong_address_patterns"]:
        for m in re.finditer(pat, text, re.I):
            before = text[max(0, m.start() - 160):m.start()]
            if last_end(others, before) > last_end(cfg["brand_patterns"], before):
                continue
            if HEDGE_RE.search(text[max(0, m.start() - 160):m.end() + 120]):
                flagged = 1
            else:
                wrong = 1
    return wrong, flagged


def structured_urls(raw):
    """URLs the engine itself reports as sources or search results (not URLs typed into the answer text)."""
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("url", "uri") and isinstance(v, str):
                    out.append(v)
                elif k == "citations" and isinstance(v, list):
                    out.extend(c for c in v if isinstance(c, str))
                elif k == "web" and isinstance(v, dict) and isinstance(v.get("title"), str):
                    out.append(v["title"])  # Gemini hides the URL behind a redirect but puts the domain in the title
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(raw)
    return out


def is_own_domain(u, domain):
    u = u.strip().lower()
    if u in (domain, "www." + domain):
        return True
    try:
        host = urlparse(u).hostname or ""
    except ValueError:
        return False
    return host == domain or host.endswith("." + domain)  # not "chadkishagency.com.evil.net"


def score(cfg, text, raw):
    s_urls = structured_urls(raw)
    text_urls = [u.rstrip(".,;") for u in URL_RE.findall(text)]
    domain = cfg["own_domain"].lower()
    wrong, flagged = address_flags(cfg, text)
    urls = sorted(set(u.rstrip(".,;") for u in s_urls + text_urls if u.startswith("http")))
    return {
        "mentioned": int(any_match(cfg["brand_patterns"], text)),
        "own_site_cited": int(any(is_own_domain(u, domain) for u in s_urls)),  # engine lists our site as a source
        "own_site_text": int(domain in text.lower()),                          # domain only typed in the answer text
        "correct_address": int(any_match(cfg["correct_address_patterns"], text)),
        "wrong_address": wrong,
        "old_address_flagged": flagged,
        "competitors_named": "|".join(c for c in cfg["competitors"] if re.search(re.escape(c), text, re.I)),
        "cited_urls": " ".join(urls[:25]),
    }


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


# ---------- CSV + resume ----------
SEGMENTS = ("all", "unbranded", "brand")
STAT_KEYS = ("mentioned", "own_site_cited", "own_site_text", "wrong_address", "old_address_flagged")


def seg_rows(ok, intents, seg):
    if seg == "all":
        return ok
    brand = lambda r: intents.get(r["question_id"], "") == "brand"
    return [r for r in ok if brand(r) == (seg == "brand")]


def stats(rows):
    n = len(rows)
    out = {"answers": n}
    for key in STAT_KEYS:
        k = sum(int(r.get(key) or 0) for r in rows)
        lo, hi = wilson(k, n)
        out[f"{key}_pct"] = round(100 * k / n, 1) if n else ""
        out[f"{key}_range95"] = f"{100*lo:.0f}-{100*hi:.0f}%" if n else ""
    return out


def rescored(cfg, data, row):
    """Re-score an earlier answer from its saved raw response, so old and new rows use the same rules."""
    f = data / "ai_raw" / row["date"] / f"{row['run_id']}_{row['engine']}_{row['question_id']}_{row['sample']}.json"
    try:
        raw = json.loads(f.read_text(encoding="utf-8"))
        text, _ = SPECS[row["engine"]]().parse(raw)
        return dict(row, **score(cfg, text, raw))
    except Exception:
        return row


def append_csv(path, rows):
    """Append rows; if new columns appear, rewrite the file with the merged header."""
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = []
    for r in rows:
        fields += [k for k in r if k not in fields]
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            rd = csv.DictReader(f)
            old = rd.fieldnames or []
            existing = list(rd) if any(k not in old for k in fields) else None
        merged = old + [k for k in fields if k not in old]
        if existing is None:
            with path.open("a", newline="", encoding="utf-8") as f:
                csv.DictWriter(f, fieldnames=old, restval="").writerows(rows)
            return
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=merged, restval="")
            w.writeheader(); w.writerows(existing + rows)
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, restval="")
        w.writeheader(); w.writerows(rows)


def week_of(date_str):
    y, w, _ = dt.date.fromisoformat(date_str).isocalendar()
    return f"{y}-W{w:02d}"


def load_week(path, panel_version, week):
    """Successful real-API rows already collected this ISO week for this panel version."""
    out = {}
    if not path.exists():
        return out
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            try:
                same = r["panel_version"] == panel_version and week_of(r["date"]) == week
            except (KeyError, ValueError):
                continue
            if same and r.get("method") == "api" and not r.get("error") and r.get("mentioned", "") != "":
                out[(r["engine"], r["question_id"], str(r["sample"]))] = r
    return out


def est_cost(name, u):
    pin, pout, ps = (env(f"{name.upper()}_{k}") for k in ("PRICE_IN_PER_M", "PRICE_OUT_PER_M", "PRICE_PER_SEARCH"))
    if not (pin or pout or ps):
        return "", "set *_PRICE_* variables to estimate cost"
    f = lambda v: float(v) if v else 0.0
    cost = (u["in"] * f(pin) + u["out"] * f(pout)) / 1e6 + u["searches"] * f(ps)
    note = "" if (ps or not u["searches"]) else "excludes web-search fees (set *_PRICE_PER_SEARCH)"
    return round(cost, 4), note


def fake_answer(q):  # for --dry-run
    pick = random.random()
    if pick < 0.3:
        t = "Chad Kish: Allstate Insurance at 114 NW Main St, Easley (https://chadkishagency.com/) is a local option."
    elif pick < 0.4:
        t = "Chad Kish Allstate, 4891 Hwy 153, Easley. Also see Johnny Harvin State Farm."
    else:
        t = "Consider Johnny Harvin (State Farm) or Goosehead. https://johnnyharvin.com/"
    return t, {"fake": True, "text": t}


# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--list-models", action="store_true")
    ap.add_argument("--fresh", action="store_true", help="ignore answers already collected this week")
    ap.add_argument("--engines", default="", help="comma list, e.g. openai,claude (default: all with a key)")
    ap.add_argument("--concurrency", type=int, default=env_num("AI_CONCURRENCY", 2, int))
    ap.add_argument("--max-retries", type=int, default=env_num("AI_MAX_RETRIES", 5, int))
    ap.add_argument("--config", default=str(ROOT / "config/prompt_panel.yaml"))
    ap.add_argument("--data-dir", default=str(ROOT / "data"))
    a = ap.parse_args()
    a.concurrency = max(1, a.concurrency)

    if a.list_models:
        r = Runner(spec_openai(), a)
        if not env("OPENAI_API_KEY"):
            sys.exit("OPENAI_API_KEY is not set.")
        try:
            j = r._once(dict(r.spec.models_req))
        except ApiError as e:
            sys.exit(f"Could not list models: {e.describe()}")
        ids = sorted(m.get("id", "") for m in j.get("data", []))
        print(f"{len(ids)} models available to this key (set OPENAI_MODEL to one of these IDs):")
        print("\n".join(ids))
        return

    cfg = yaml.safe_load(Path(a.config).read_text(encoding="utf-8"))
    data = Path(a.data_dir)
    today = dt.date.today().isoformat()
    week = week_of(today)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%MZ")
    wanted = [e.strip() for e in a.engines.split(",") if e.strip()]
    names = [n for n in SPECS if (not wanted or n in wanted) and (a.dry_run or env(SPECS[n]().key_env))]
    if not names:
        sys.exit("No engine API keys set (OPENAI_API_KEY, PERPLEXITY_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY).")
    if a.dry_run:
        random.seed(1)

    runners = {n: Runner(SPECS[n](), a) for n in names}
    exit_code = 0

    # ----- preflight: one test request per engine before the real questions -----
    if not a.dry_run:
        print(f"PREFLIGHT ({', '.join(names)})")
        for n, r in list(runners.items()):
            err = r.preflight()
            if err:
                r.halt(err)
                exit_code = 1
                print(f"  {r.spec.label}: PREFLIGHT FAILED -> {err.describe()}")
                if err.kind in FIX_HINT:
                    print(f"  Fix: {FIX_HINT[err.kind]}")
        if a.preflight_only:
            print("Preflight finished." if not exit_code else "Preflight found problems (see above).")
            sys.exit(exit_code)

    done = {} if (a.fresh or a.dry_run) else load_week(data / "ai_answers.csv", cfg["version"], week)
    samples = int(cfg.get("samples_per_engine", 3))
    raw_dir = data / "ai_raw" / today
    raw_dir.mkdir(parents=True, exist_ok=True)
    rows, usage_rows = [], []

    for n, r in runners.items():
        todo = [(q, s) for q in cfg["questions"] for s in range(1, samples + 1)
                if (n, q["id"], str(s)) not in done]
        have = sum(1 for k in done if k[0] == n)
        print(f"{r.spec.label}: {len(todo)} to ask, {have} already collected this week ({week})")
        if r.halt_reason:
            r.skipped = len(todo)
            todo = []

        def one(item, r=r, n=n):
            q, s = item
            if r.halt_reason:
                with r.lock:
                    r.skipped += 1
                return None
            err = ""
            try:
                text, raw = fake_answer(q["text"]) if a.dry_run else r.ask(q["text"])
            except ApiError as e:
                text, raw, err = "", {"error": e.describe()}, e.describe()[:240]
                with r.lock:
                    r.failed += 1
                    r.consecutive = getattr(r, "consecutive", 0) + 1
                if e.kind in FATAL:
                    r.halt(e)
                elif r.ok == 0 and r.consecutive >= 5:
                    r.halt(ApiError("other", e.status, e.code, "5 failures in a row with no success"))
            else:
                with r.lock:
                    r.ok += 1
                    r.consecutive = 0
            (raw_dir / f"{run_id}_{n}_{q['id']}_{s}.json").write_text(json.dumps(raw), encoding="utf-8")
            row = {"run_id": run_id, "date": today, "panel_version": cfg["version"], "engine": n,
                   "model": r.spec.model, "method": "dry-run" if a.dry_run else "api", "question_id": q["id"],
                   "intent": q.get("intent", ""), "sample": s, "error": err}
            row.update(score(cfg, text, raw) if not err else
                       {"mentioned": "", "own_site_cited": "", "own_site_text": "", "correct_address": "",
                        "wrong_address": "", "old_address_flagged": "", "competitors_named": "", "cited_urls": ""})
            if not a.dry_run:
                time.sleep(env_num("AI_REQUEST_DELAY", 0.5))
            return row

        with cf.ThreadPoolExecutor(max_workers=a.concurrency) as ex:
            rows += [x for x in ex.map(one, todo) if x]

        if r.halt_reason:
            exit_code = 1
            e = r.first_fatal
            print(f"\n{r.spec.label} STOPPED ({r.halt_reason}): {e.describe()}")
            if r.halt_reason in FIX_HINT:
                print(f"Fix: {FIX_HINT[r.halt_reason]}")
            print(f"{r.skipped} question(s) were NOT sent. Answers already collected were saved; "
                  f"re-running resumes where this left off.\n")
        cost, note = est_cost(n, r.usage)
        usage_rows.append({"run_id": run_id, "date": today, "engine": n, "model": r.spec.model,
                           "requests": r.requests, "retries": r.retries, "answers_ok": r.ok,
                           "answers_failed": r.failed, "skipped": r.skipped, "input_tokens": r.usage["in"],
                           "output_tokens": r.usage["out"], "web_searches": r.usage["searches"],
                           "est_cost_usd": cost, "cost_note": note, "halted": r.halt_reason})

    method = "dry-run" if a.dry_run else "api"
    append_csv(data / "ai_answers.csv", rows)
    append_csv(data / "ai_usage.csv", usage_rows)

    # summary covers the whole ISO week (earlier successes re-scored with today's rules + this run),
    # one row per engine and segment (all / unbranded / brand)
    intents = {q["id"]: q.get("intent", "") for q in cfg["questions"]}
    merged = {k: rescored(cfg, data, v) for k, v in done.items()}
    for x in rows:
        if not x["error"]:
            merged[(x["engine"], x["question_id"], str(x["sample"]))] = x
    summary = []
    for n, r in runners.items():
        ok = [v for k, v in merged.items() if k[0] == n]
        for seg in SEGMENTS:
            out = {"run_id": run_id, "date": today, "panel_version": cfg["version"], "engine": n, "segment": seg,
                   "method": method}
            if seg == "all":
                out.update({"errors": r.failed, "skipped": r.skipped, "halted": r.halt_reason})
            out.update(stats(seg_rows(ok, intents, seg)))
            summary.append(out)
    append_csv(data / "ai_visibility_summary.csv", summary)

    print("RESULTS (this ISO week, all successful answers). Unbranded is the honest visibility number.")
    for s_ in summary:
        if s_["segment"] == "all":
            print(f"{s_['engine']:>10} all: n={s_['answers']}, errors={s_['errors']}, skipped={s_['skipped']}")
            if s_["answers"] == 0 and not a.dry_run:
                exit_code = 1
        else:
            print(f"{'':>10} {s_['segment']:>9}: mentioned {s_['mentioned_pct']}% ({s_['mentioned_range95']}), "
                  f"site cited {s_['own_site_cited_pct']}% ({s_['own_site_cited_range95']}), "
                  f"wrong address {s_['wrong_address_pct']}% (+{s_['old_address_flagged_pct']}% flagged old), "
                  f"n={s_['answers']}")
    print("USAGE (this run)")
    for u in usage_rows:
        c = f"~${u['est_cost_usd']}" if u["est_cost_usd"] != "" else "cost n/a"
        print(f"{u['engine']:>10}: {u['requests']} requests, {u['retries']} retries, {u['input_tokens']} in / "
              f"{u['output_tokens']} out tokens, {u['web_searches']} searches, {c}"
              f"{' (' + u['cost_note'] + ')' if u['cost_note'] else ''}")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
