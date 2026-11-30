#!/usr/bin/env python3
"""
Freshness guard for the weekly Claude cycle. Prints one line saying whether the AI-visibility and
Search Console data are current, and (in GitHub Actions) exposes it as the step output `message`.
The cycle must not present stale, failed or missing measurements as current results.

Usage: python scripts/data_freshness.py         (always exits 0; the message carries the verdict)
Env:   MAX_DATA_AGE_DAYS (default 3)
"""
import csv, datetime as dt, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def newest_rows(path, date_col):
    if not path.exists():
        return None, []
    with path.open(newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r.get(date_col)]
    if not rows:
        return None, []
    last = max(r[date_col] for r in rows)
    return last, [r for r in rows if r[date_col] == last]


def build_message(root=ROOT, today=None, max_age=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    max_age = max_age if max_age is not None else int(os.getenv("MAX_DATA_AGE_DAYS", "3"))
    parts = []

    last, rows = newest_rows(root / "data/ai_visibility_summary.csv", "date")
    if not last:
        parts.append("AI-visibility data: MISSING (do not report AI visibility)")
    else:
        age = (today - dt.date.fromisoformat(last)).days
        # the newest run's "all" rows (rows without a segment column are old-format summary rows)
        latest = [r for r in rows if r.get("segment", "all") == "all"]
        bad = [r["engine"] for r in latest if r.get("halted") or str(r.get("answers", "")) in ("", "0")]
        if age > max_age:
            parts.append(f"AI-visibility data: STALE (newest is {last}, {age} days old). Do NOT present it as "
                         "current; say it is stale and show the date")
        elif bad:
            parts.append(f"AI-visibility data: INCOMPLETE for {', '.join(sorted(set(bad)))} on {last} "
                         "(halted or no answers). Treat those engines as unavailable, never as 0% visibility")
        else:
            parts.append(f"AI-visibility data: fresh ({last})")

    last, _ = newest_rows(root / "data/gsc-weekly.csv", "run_date")
    if not last:
        parts.append("Search Console data: not connected (do not report Search Console numbers)")
    else:
        age = (today - dt.date.fromisoformat(last)).days
        parts.append(f"Search Console data: {'STALE, ' if age > max_age else 'fresh, '}pulled {last}"
                     if age > max_age else f"Search Console data: fresh ({last})")
    return " | ".join(parts)


if __name__ == "__main__":
    msg = build_message()
    print(msg)
    out = os.getenv("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"message={msg}\n")
