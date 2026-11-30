import csv, importlib.util, json, os, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


aiv = load("ai_visibility")
fresh = load("data_freshness")

CFG = {
    "version": "t1", "own_domain": "chadkishagency.com",
    "brand_patterns": [r"chad\s*kish"],
    "correct_address_patterns": [r"114\s*N\.?W\.?\s*Main"],
    "wrong_address_patterns": [r"\b4891\s+(hwy|highway|sc|s\.c\.)"],
    "competitors": ["Johnny Harvin", "Goosehead"],
    "questions": [{"id": "q01", "intent": "bundle", "text": "a"}, {"id": "q06", "intent": "brand", "text": "b"}],
}


class Classify(unittest.TestCase):
    def k(self, status, body):
        return aiv.classify(status, body)[0]

    def test_openai_quota_is_billing_not_rate(self):
        self.assertEqual(self.k(429, {"error": {"code": "insufficient_quota", "message": "You exceeded your current quota"}}), "billing")

    def test_openai_rate_limit_is_retryable(self):
        self.assertEqual(self.k(429, {"error": {"code": "rate_limit_exceeded", "message": "Rate limit reached"}}), "rate")

    def test_bad_key_model_overloaded_credit(self):
        self.assertEqual(self.k(401, {"error": {"code": "invalid_api_key", "message": "x"}}), "auth")
        self.assertEqual(self.k(404, {"error": {"code": "model_not_found", "message": "x"}}), "model")
        self.assertEqual(self.k(529, {"error": {"type": "overloaded_error", "message": "x"}}), "transient")
        self.assertEqual(self.k(400, {"error": {"type": "invalid_request_error", "message": "Your credit balance is too low"}}), "billing")


class Secrets(unittest.TestCase):
    def test_redact_removes_key_values_and_patterns(self):
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": "sk-abcdefghijklmnop12345"}):
            out = aiv.redact("bad key sk-abcdefghijklmnop12345 and sk-proj-ZZZZZZZZZZ here")
        self.assertNotIn("abcdefghijklmnop", out); self.assertNotIn("ZZZZZZ", out)

    def test_empty_variable_falls_back_to_default(self):
        with mock.patch.dict(os.environ, {"OPENAI_MODEL": ""}):
            self.assertEqual(aiv.env("OPENAI_MODEL", "dflt"), "dflt")


class Scoring(unittest.TestCase):
    def test_other_agent_at_old_street_number_is_not_ours(self):
        t = "- **Chad Cebula: Allstate Insurance** - 4891 Highway 153, Ste C, Easley. Phone 864-319-7033"
        self.assertEqual(aiv.address_flags(CFG, t), (0, 0))

    def test_competitor_name_nearest_is_ignored(self):
        t = "Chad Kish is at 114 NW Main. Goosehead has an office at 4891 Hwy 153."
        self.assertEqual(aiv.address_flags(CFG, t), (0, 0))

    def test_old_address_attributed_to_agency_is_wrong(self):
        self.assertEqual(aiv.address_flags(CFG, "Chad Kish Allstate, 4891 Hwy 153, Easley")[0], 1)

    def test_old_address_called_old_is_flagged_not_wrong(self):
        t = "Chad Kish Allstate. Some older listings show 4891 Hwy 153, a previous location."
        self.assertEqual(aiv.address_flags(CFG, t), (0, 1))

    def test_other_offices_on_highway_153_do_not_match(self):
        self.assertEqual(aiv.address_flags(CFG, "Amanda McGinty, 3401 Highway 153, Piedmont"), (0, 0))

    def test_citation_vs_text_mention_and_lookalike_domain(self):
        raw = {"output": [{"type": "message", "content": [{"text": "x", "annotations": [
            {"type": "url_citation", "url": "https://www.chadkishagency.com/home?utm_source=openai"}]}]}]}
        s = aiv.score(CFG, "Try Chad Kish.", raw)
        self.assertEqual((s["own_site_cited"], s["own_site_text"], s["mentioned"]), (1, 0, 1))
        s = aiv.score(CFG, "see chadkishagency.com", {"output": []})
        self.assertEqual((s["own_site_cited"], s["own_site_text"]), (0, 1))
        evil = {"citations": ["https://chadkishagency.com.evil.net/x"]}
        self.assertEqual(aiv.score(CFG, "", evil)["own_site_cited"], 0)

    def test_gemini_title_counts_as_source(self):
        raw = {"candidates": [{"groundingMetadata": {"groundingChunks": [
            {"web": {"uri": "https://vertexaisearch.cloud.google.com/x", "title": "chadkishagency.com"}}]}}]}
        self.assertEqual(aiv.score(CFG, "", raw)["own_site_cited"], 1)

    def test_wilson_bounds(self):
        lo, hi = aiv.wilson(0, 54); self.assertAlmostEqual(lo, 0.0); self.assertLess(hi, 0.08)
        self.assertEqual(aiv.wilson(0, 0), (0.0, 0.0))


class Segments(unittest.TestCase):
    def test_brand_and_unbranded_are_separate(self):
        intents = {"q01": "bundle", "q06": "brand"}
        rows = [{"question_id": "q01", "mentioned": "0"}, {"question_id": "q01", "mentioned": "1"},
                {"question_id": "q06", "mentioned": "1"}]
        self.assertEqual(aiv.stats(aiv.seg_rows(rows, intents, "unbranded"))["mentioned_pct"], 50.0)
        self.assertEqual(aiv.stats(aiv.seg_rows(rows, intents, "brand"))["mentioned_pct"], 100.0)
        self.assertEqual(aiv.stats([])["mentioned_pct"], "")  # no data is blank, never 0%


class Retry(unittest.TestCase):
    def runner(self):
        args = mock.Mock(max_retries=3)
        return aiv.Runner(aiv.SPECS["openai"](), args)

    def test_rate_limit_retries_with_backoff_then_succeeds(self):
        r = self.runner(); calls = []
        def once(req):
            calls.append(1)
            if len(calls) < 3: raise aiv.ApiError("rate", 429, "rate_limit_exceeded", "slow down", retry_after=0)
            return {"ok": True}
        with mock.patch.object(r, "_once", once), mock.patch.object(aiv.time, "sleep") as sl, \
             mock.patch.dict(os.environ, {"AI_BACKOFF_BASE": "0.01"}):
            self.assertEqual(r.send({}), {"ok": True})
        self.assertEqual((len(calls), r.retries, sl.call_count), (3, 2, 2))

    def test_billing_error_is_never_retried(self):
        r = self.runner(); n = []
        def once(req):
            n.append(1); raise aiv.ApiError("billing", 429, "insufficient_quota", "no credits")
        with mock.patch.object(r, "_once", once), mock.patch.object(aiv.time, "sleep") as sl:
            with self.assertRaises(aiv.ApiError): r.send({})
        self.assertEqual((len(n), sl.call_count), (1, 0))

    def test_gives_up_after_max_retries(self):
        r = self.runner(); n = []
        def once(req):
            n.append(1); raise aiv.ApiError("rate", 429, "rate_limit_exceeded", "x")
        with mock.patch.object(r, "_once", once), mock.patch.object(aiv.time, "sleep"), \
             mock.patch.dict(os.environ, {"AI_BACKOFF_BASE": "0.01"}):
            with self.assertRaises(aiv.ApiError): r.send({})
        self.assertEqual(len(n), 4)  # first try + 3 retries


class Csv(unittest.TestCase):
    def test_append_merges_new_columns_and_keeps_old_rows(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.csv"
            aiv.append_csv(p, [{"a": 1, "b": 2}])
            aiv.append_csv(p, [{"a": 3, "b": 4, "c": 5}])
            with p.open() as f:
                rows = list(csv.DictReader(f))
        self.assertEqual([r["a"] for r in rows], ["1", "3"]); self.assertEqual(rows[0]["c"], ""); self.assertEqual(rows[1]["c"], "5")

    def test_resume_skips_only_this_weeks_successes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ai_answers.csv"
            base = {"panel_version": "t1", "method": "api", "engine": "openai", "sample": "1", "mentioned": "1", "error": ""}
            aiv.append_csv(p, [dict(base, date="2026-11-30", question_id="q01"),                       # same week, ok
                               dict(base, date="2026-11-30", question_id="q02", mentioned="", error="429"),  # failed
                               dict(base, date="2026-11-30", question_id="q03", panel_version="t0"),   # other panel
                               dict(base, date="2026-11-20", question_id="q04")])                       # other week
            done = aiv.load_week(p, "t1", aiv.week_of("2026-12-02"))
        self.assertEqual(set(done), {("openai", "q01", "1")})


class Freshness(unittest.TestCase):
    def write(self, d, name, header, rows):
        p = Path(d) / "data"; p.mkdir(exist_ok=True)
        with (p / name).open("w", newline="") as f:
            w = csv.writer(f); w.writerow(header); w.writerows(rows)

    def test_fresh_stale_incomplete_missing(self):
        import datetime as dt
        today = dt.date(2026, 11, 30)
        hdr = ["date", "engine", "segment", "answers", "halted"]
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("MISSING", fresh.build_message(Path(d), today, 3))
            self.write(d, "ai_visibility_summary.csv", hdr, [["2026-11-30", "openai", "all", "54", ""]])
            self.assertIn("AI-visibility data: fresh", fresh.build_message(Path(d), today, 3))
            self.write(d, "ai_visibility_summary.csv", hdr, [["2026-11-30", "openai", "all", "0", "billing"]])
            self.assertIn("INCOMPLETE for openai", fresh.build_message(Path(d), today, 3))
            self.write(d, "ai_visibility_summary.csv", hdr, [["2026-11-20", "openai", "all", "54", ""]])
            m = fresh.build_message(Path(d), today, 3); self.assertIn("STALE", m); self.assertIn("Do NOT present", m)
            self.assertIn("not connected", m)


if __name__ == "__main__":
    unittest.main()


check_report = load("check_report")


class ReportCheck(unittest.TestCase):
    def make(self, d, report, todo=""):
        r = Path(d) / "outputs" / "2026-11-30"; r.mkdir(parents=True)
        (r / "weekly-report.md").write_text(report, encoding="utf-8")
        (Path(d) / "TODO.md").write_text(todo, encoding="utf-8")
        (Path(d) / "data").mkdir(); (Path(d) / "data" / "actions.csv").write_text("", encoding="utf-8")
        (Path(d) / "site" / "drafts" / "2026-11-30").mkdir(parents=True)
        (Path(d) / "site" / "drafts" / "2026-11-30" / "gbp-posts.md").write_text("x")

    def test_clean_report_passes(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d, "# R\nSee `site/drafts/2026-11-30/gbp-posts.md` and TODO.md. Notes in outputs/<date>/x.md.")
            _, problems = check_report.check(Path(d), "2026-11-30")
        self.assertEqual(problems, [])

    def test_placeholder_and_missing_file_are_caught(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d, "# R\n## Claims\nCLAIMS_SECTION\nDraft: `site/drafts/2026-11-30/claims.html`\n",
                      todo="- review (site/drafts/2026-11-30/claims.html)\n")
            _, problems = check_report.check(Path(d), "2026-11-30")
        text = " | ".join(problems)
        self.assertIn("CLAIMS_SECTION", text)
        self.assertIn("claims.html", text)
        self.assertTrue(any(p.startswith("TODO.md names") for p in problems))

    def test_check_ignores_its_own_banner(self):
        with tempfile.TemporaryDirectory() as d:
            self.make(d, "# R\nFine.\n")
            rp = Path(d) / "outputs" / "2026-11-30" / "weekly-report.md"
            check_report.annotate(rp, ["TODO text: 'TODO'"])
            self.assertIn("AUTOMATIC CHECK FAILED", rp.read_text())
            self.assertEqual(check_report.check(Path(d), "2026-11-30")[1], [])

    def test_missing_report_fails_and_banner_is_added_once(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "outputs").mkdir()
            self.assertIsNotNone(check_report.check(Path(d), "2026-11-30")[1])
            self.make(Path(d) / "x", "# R\nFIXME\n")
            rp = Path(d) / "x" / "outputs" / "2026-11-30" / "weekly-report.md"
            report, problems = check_report.check(Path(d) / "x", "2026-11-30")
            check_report.annotate(report, problems); check_report.annotate(report, problems)
            self.assertEqual(rp.read_text().count("AUTOMATIC CHECK FAILED"), 1)
