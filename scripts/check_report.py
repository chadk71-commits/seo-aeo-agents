#!/usr/bin/env python3
"""
Quality check for the weekly cycle's report. Catches the two failures seen on the first GitHub run:
  1. an unfilled placeholder left in the report (e.g. a line that just says CLAIMS_SECTION)
  2. files the report (or today's entries in TODO.md / data/actions.csv) say exist but are not in the repo

If it finds problems it prints them, adds a warning banner to the top of the report (once), and exits 1
so the run turns red. Nothing is deleted or rewritten except that banner.

Usage: python scripts/check_report.py [--date YYYY-MM-DD]     (default: today UTC, else newest report)
"""
import argparse, datetime as dt, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANNER = "> **AUTOMATIC CHECK FAILED: this report may be incomplete.** See the problems listed below the title.\n"
PATH_RE = re.compile(r"(?<![\w/.~-])((?:outputs|site/drafts|site/v4|data|config|prompts|memory|saas/docs|scripts|tests|"
                     r"\.claude/agents|docs)/[\w./<>*-]*[\w/])")
PLACEHOLDERS = [
    (re.compile(r"^\s*[A-Z][A-Z0-9_]{4,}\s*$", re.M), "a line that is only an unfilled placeholder"),
    (re.compile(r"\bTODO\b(?!\.md)|\bFIXME\b|\bPLACEHOLDER\b|(?i:lorem ipsum)"), "TODO/FIXME/PLACEHOLDER text"),
    (re.compile(r"\{\{[^}]*\}\}|\[\s*(?:insert|fill)[^\]]*\]", re.I), "an unfilled template field"),
]


def strip_banner(text):
    """Remove a warning banner written by an earlier failed check, so the check never reads its own output."""
    out, skipping = [], False
    for line in text.split("\n"):
        if line.startswith(BANNER.strip()):
            skipping = True
            continue
        if skipping and (line.startswith("> - ") or not line.strip()):
            continue
        skipping = False
        out.append(line)
    return "\n".join(out)


def find_report(root, date):
    p = root / "outputs" / date / "weekly-report.md"
    if p.exists():
        return p, date
    reports = sorted((root / "outputs").glob("*/weekly-report.md"))
    return (reports[-1], reports[-1].parent.name) if reports else (None, date)


def missing_paths(root, text, only_containing=None):
    out = []
    for m in PATH_RE.finditer(text):
        p = m.group(1).rstrip(".,;:)")
        if any(c in p for c in "<>*") or "…" in p:
            continue
        if only_containing and only_containing not in p:
            continue
        if not (root / p).exists():
            out.append(p)
    return sorted(set(out))


def check(root=ROOT, date=None):
    date = date or dt.datetime.now(dt.timezone.utc).date().isoformat()
    report, rdate = find_report(root, date)
    if report is None:
        return None, ["no outputs/*/weekly-report.md was written"]
    problems = []
    if rdate != date:
        problems.append(f"no report for {date}; newest is {rdate}")
    text = report.read_text(encoding="utf-8", errors="replace")
    body = strip_banner(text)
    for rx, what in PLACEHOLDERS:
        for m in rx.finditer(body):
            problems.append(f"{what}: '{m.group(0).strip()[:60]}'")
    for p in missing_paths(root, body):
        problems.append(f"the report names a file that does not exist: {p}")
    # entries written today in TODO.md / actions.csv must not point at files that were never saved
    for name in ("TODO.md", "data/actions.csv"):
        f = root / name
        if f.exists():
            for p in missing_paths(root, f.read_text(encoding="utf-8", errors="replace"), only_containing=rdate):
                problems.append(f"{name} names a file that does not exist: {p}")
    return report, sorted(set(problems))


def annotate(report, problems):
    text = report.read_text(encoding="utf-8")
    if BANNER in text:
        return
    lines = text.split("\n")
    note = BANNER + "".join(f"> - {p}\n" for p in problems) + "\n"
    i = next((n for n, l in enumerate(lines) if l.startswith("# ")), -1) + 1
    lines.insert(i, "\n" + note.rstrip("\n"))
    report.write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date", default=None)
    a = ap.parse_args()
    report, problems = check(ROOT, a.date)
    if not problems:
        print(f"Report check passed ({report.relative_to(ROOT)})")
        return 0
    print("REPORT CHECK FAILED:")
    for p in problems:
        print(" -", p)
    if report is not None:
        annotate(report, problems)
    return 1


if __name__ == "__main__":
    sys.exit(main())
