#!/usr/bin/env python3
"""
AI-visibility tracker: asks every question in config/prompt_panel.yaml to each AI engine
(several times), saves the raw answers, and records whether the agency was mentioned/cited.

Engines run only if their API key is set:
  OPENAI_API_KEY       -> OpenAI Responses API with the web_search tool
  PERPLEXITY_API_KEY   -> Perplexity Sonar
  GEMINI_API_KEY       -> Gemini with Grounding with Google Search
  ANTHROPIC_API_KEY    -> Claude with the web search tool

Model names change often: set OPENAI_MODEL, PERPLEXITY_MODEL, GEMINI_MODEL, CLAUDE_MODEL in
the environment (GitHub Secrets/Variables). The defaults below are placeholders to check.

NOTE: API answers are NOT the same as what people see in the ChatGPT/Gemini apps or Google AI
Overviews (see the research report). Treat this as a consistent trend line, not "what users see".

Usage:
  python scripts/ai_visibility.py              # real run
  python scripts/ai_visibility.py --dry-run    # fake answers, no API calls (for testing)
Outputs:
  data/ai_answers.csv            one row per (question, engine, sample)   [appended]
  data/ai_visibility_summary.csv one row per (run, engine) with 95% ranges [appended]
  data/ai_raw/<date>/*.json      raw API responses (for audits)
"""
import argparse, csv, datetime as dt, json, math, os, random, re, sys, time
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+")
TIMEOUT = 120


def env(name, default=""):
    return os.getenv(name, default).strip()


# ---------- engine callers: each returns (answer_text, raw_json) ----------
def ask_openai(q):
    r = requests.post("https://api.openai.com/v1/responses", timeout=TIMEOUT,
        headers={"Authorization": f"Bearer {env('OPENAI_API_KEY')}"},
        json={"model": env("OPENAI_MODEL", "gpt-5.5"), "tools": [{"type": "web_search"}], "input": q})
    r.raise_for_status(); j = r.json()
    text = " ".join(c.get("text", "") for o in j.get("output", []) if o.get("type") == "message"
                    for c in o.get("content", []))
    return text, j


def ask_perplexity(q):
    r = requests.post(env("PERPLEXITY_URL", "https://api.perplexity.ai/v1/sonar"), timeout=TIMEOUT,
        headers={"Authorization": f"Bearer {env('PERPLEXITY_API_KEY')}"},
        json={"model": env("PERPLEXITY_MODEL", "sonar"), "messages": [{"role": "user", "content": q}]})
    r.raise_for_status(); j = r.json()
    return j["choices"][0]["message"]["content"], j


def ask_gemini(q):
    model = env("GEMINI_MODEL", "gemini-3.8-flash")
    r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        params={"key": env("GEMINI_API_KEY")}, timeout=TIMEOUT,
        json={"contents": [{"parts": [{"text": q}]}], "tools": [{"google_search": {}}]})
    r.raise_for_status(); j = r.json()
    parts = (j.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
    return " ".join(p.get("text", "") for p in parts), j


def ask_claude(q):
    r = requests.post("https://api.anthropic.com/v1/messages", timeout=TIMEOUT,
        headers={"x-api-key": env("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"},
        json={"model": env("CLAUDE_MODEL", "claude-sonnet-5-5"), "max_tokens": 1500,
              "tools": [{"type": env("CLAUDE_WEB_SEARCH_TOOL", "web_search_20250305"),
                         "name": "web_search", "max_uses": 3}],
              "messages": [{"role": "user", "content": q}]})
    r.raise_for_status(); j = r.json()
    return " ".join(b.get("text", "") for b in j.get("content", []) if b.get("type") == "text"), j


ENGINES = {"openai": ("OPENAI_API_KEY", ask_openai), "perplexity": ("PERPLEXITY_API_KEY", ask_perplexity),
           "gemini": ("GEMINI_API_KEY", ask_gemini), "claude": ("ANTHROPIC_API_KEY", ask_claude)}


def fake_answer(q):  # for --dry-run
    pick = random.random()
    if pick < 0.3:
        t = "Chad Kish: Allstate Insurance at 114 NW Main St, Easley (https://chadkishagency.com/) is a local option."
    elif pick < 0.4:
        t = "Chad Kish Allstate, 4891 Hwy 153, Easley. Also see Johnny Harvin State Farm."
    else:
        t = "Consider Johnny Harvin (State Farm) or Goosehead. https://johnnyharvin.com/"
    return t, {"fake": True, "text": t}


# ---------- scoring ----------
def any_match(patterns, text):
    return any(re.search(p, text, re.I) for p in patterns)


def score(cfg, text, raw):
    raw_s = json.dumps(raw)
    urls = sorted(set(u.rstrip(".,;") for u in URL_RE.findall(raw_s + " " + text)))
    domain = cfg["own_domain"].lower()
    return {
        "mentioned": int(any_match(cfg["brand_patterns"], text)),
        # Gemini returns redirect links but puts the domain in the title, so search the whole raw JSON
        "own_site_cited": int(domain in raw_s.lower()),
        "correct_address": int(any_match(cfg["correct_address_patterns"], text)),
        "wrong_address": int(any_match(cfg["wrong_address_patterns"], text)),
        "competitors_named": "|".join(c for c in cfg["competitors"] if re.search(re.escape(c), text, re.I)),
        "cited_urls": " ".join(urls[:25]),
    }


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def append_csv(path, rows):
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        if new:
            w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--config", default=str(ROOT / "config/prompt_panel.yaml"))
    ap.add_argument("--data-dir", default=str(ROOT / "data"))
    a = ap.parse_args()

    cfg = yaml.safe_load(Path(a.config).read_text(encoding="utf-8"))
    data = Path(a.data_dir)
    today = dt.date.today().isoformat()
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%MZ")
    engines = {n: f for n, (k, f) in ENGINES.items() if a.dry_run or env(k)}
    if not engines:
        sys.exit("No engine API keys set (OPENAI_API_KEY, PERPLEXITY_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY).")
    if a.dry_run:
        random.seed(1)

    rows = []
    raw_dir = data / "ai_raw" / today
    raw_dir.mkdir(parents=True, exist_ok=True)
    for eng, fn in engines.items():
        for q in cfg["questions"]:
            for s in range(1, int(cfg.get("samples_per_engine", 3)) + 1):
                try:
                    text, raw = fake_answer(q["text"]) if a.dry_run else fn(q["text"])
                    err = ""
                except Exception as e:  # keep going; record the failure
                    text, raw, err = "", {"error": str(e)}, str(e)[:200]
                (raw_dir / f"{run_id}_{eng}_{q['id']}_{s}.json").write_text(json.dumps(raw), encoding="utf-8")
                row = {"run_id": run_id, "date": today, "panel_version": cfg["version"], "engine": eng,
                       "method": "dry-run" if a.dry_run else "api", "question_id": q["id"],
                       "intent": q.get("intent", ""), "sample": s, "error": err}
                row.update(score(cfg, text, raw) if not err else
                           {"mentioned": "", "own_site_cited": "", "correct_address": "", "wrong_address": "",
                            "competitors_named": "", "cited_urls": ""})
                rows.append(row)
                if not a.dry_run:
                    time.sleep(1)

    append_csv(data / "ai_answers.csv", rows)

    summary = []
    for eng in engines:
        ok = [r for r in rows if r["engine"] == eng and not r["error"]]
        n = len(ok)
        out = {"run_id": run_id, "date": today, "panel_version": cfg["version"], "engine": eng,
               "method": "dry-run" if a.dry_run else "api", "answers": n,
               "errors": sum(1 for r in rows if r["engine"] == eng and r["error"])}
        for key in ("mentioned", "own_site_cited", "wrong_address"):
            k = sum(int(r[key]) for r in ok); lo, hi = wilson(k, n)
            out[f"{key}_pct"] = round(100 * k / n, 1) if n else ""
            out[f"{key}_range95"] = f"{100*lo:.0f}-{100*hi:.0f}%" if n else ""
        summary.append(out)
    append_csv(data / "ai_visibility_summary.csv", summary)

    for s in summary:
        print(f"{s['engine']:>10}: mentioned {s['mentioned_pct']}% ({s['mentioned_range95']}), "
              f"site cited {s['own_site_cited_pct']}% ({s['own_site_cited_range95']}), "
              f"wrong address {s['wrong_address_pct']}%, n={s['answers']}, errors={s['errors']}")


if __name__ == "__main__":
    main()
