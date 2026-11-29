#!/usr/bin/env python3
"""
Pull Google Search Console data with a service account (no sign-in needed).

Setup (one time, see SETUP.md): create a Google Cloud service account, enable the
"Google Search Console API", download its JSON key, and add the service account's email
as a user (Restricted is enough) on the Search Console property.

Env:
  GSC_SERVICE_ACCOUNT_JSON  the full JSON key text (store it as a GitHub Secret)
  GSC_SITE                  default "https://chadkishagency.com/"
Outputs:
  data/gsc-weekly.csv              one row per run: clicks, impressions, CTR, avg position (last 28 days)
  data/gsc/queries-<date>.csv      top queries x pages for the last 28 days

The Generative AI performance report is not pulled here: whether the API exposes it was
not verified. Check it by hand in Search Console until that is confirmed.
"""
import csv, datetime as dt, json, os, sys
from pathlib import Path

from google.oauth2 import service_account
from googleapiclient.discovery import build

ROOT = Path(__file__).resolve().parent.parent
SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]


def main():
    key = os.getenv("GSC_SERVICE_ACCOUNT_JSON")
    if not key:
        sys.exit("GSC_SERVICE_ACCOUNT_JSON is not set.")
    site = os.getenv("GSC_SITE", "https://chadkishagency.com/")
    creds = service_account.Credentials.from_service_account_info(json.loads(key), scopes=SCOPES)
    svc = build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    end = dt.date.today() - dt.timedelta(days=3)  # GSC data lags ~2-3 days
    start = end - dt.timedelta(days=27)
    base = {"startDate": start.isoformat(), "endDate": end.isoformat()}

    tot = svc.searchanalytics().query(siteUrl=site, body=base).execute().get("rows", [{}])
    t = tot[0] if tot else {}
    row = {"run_date": dt.date.today().isoformat(), "start": base["startDate"], "end": base["endDate"],
           "clicks": t.get("clicks", 0), "impressions": t.get("impressions", 0),
           "ctr_pct": round(100 * t.get("ctr", 0), 2), "avg_position": round(t.get("position", 0), 1)}
    out = ROOT / "data/gsc-weekly.csv"
    new = not out.exists()
    with out.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row)); new and w.writeheader(); w.writerow(row)

    body = dict(base, dimensions=["query", "page"], rowLimit=1000)
    rows = svc.searchanalytics().query(siteUrl=site, body=body).execute().get("rows", [])
    qdir = ROOT / "data/gsc"; qdir.mkdir(parents=True, exist_ok=True)
    with (qdir / f"queries-{row['run_date']}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["query", "page", "clicks", "impressions", "ctr_pct", "position"])
        for r in rows:
            w.writerow(r["keys"] + [r["clicks"], r["impressions"], round(100 * r["ctr"], 2), round(r["position"], 1)])
    print(f"GSC {base['startDate']}..{base['endDate']}: {row['clicks']} clicks, {row['impressions']} impressions, "
          f"{len(rows)} query/page rows")


if __name__ == "__main__":
    main()
