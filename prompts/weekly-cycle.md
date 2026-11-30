# Weekly SEO/AEO cycle (runs every Monday via .github/workflows/weekly-cycle.yml)

> **Before first use:** paste anything extra from your old desktop task
> (`~/.claude/scheduled-tasks/seo-aeo-weekly-cycle/SKILL.md`) into this file. Then change the desktop task to run
> monthly and update ONLY the Google profile numbers and the dashboard (so the weekly cycle doesn't run twice).

**Google profile numbers:** this cycle runs on GitHub with no Google sign-in. Do NOT edit `data/gbp-monthly.csv`
and never guess profile numbers. Report them from the last saved month and label them with that month's date.
The owner's monthly computer task updates that file.

Read CLAUDE.md and config/business.md first. Follow every rule in CLAUDE.md (no invented facts, a source for
every number, "Not verified" labels, insurance compliance, nothing published).

1. **Use the measured data first.** Read the newest rows of:
   - `data/ai_visibility_summary.csv` and `data/ai_answers.csv` (AI-answer checks, several runs per question,
     made by the data-pull workflow earlier this morning). Use the rows with `segment` = `unbranded` as the
     visibility numbers; report `brand` rows separately (brand questions name the agency, so they always look good).
     Rows with no `segment` are older, all-questions rows. Report mention rate, site-cited rate (`own_site_cited`:
     the engine listed chadkishagency.com as a source; `own_site_text` is only the domain typed in the answer text)
     and wrong-address rate (the closed office's street number, 4891, given as the agency's address;
     `old_address_flagged` is the answer calling it old/closed), per engine, with the 95% ranges, and the change
     since last week. Treat a change as real only if the ranges don't overlap. Don't rerun your own 8-question
     search for these numbers.
   - **Freshness:** the workflow passes a "Data freshness check" line at the top of this run. If it says STALE,
     INCOMPLETE or MISSING for a source, report that source as unavailable with its date. Never present stale,
     failed or missing measurements as current, and never turn missing data into 0%.
   - `data/gsc-weekly.csv` and the newest `data/gsc/queries-*.csv` (Search Console): clicks, impressions,
     top queries and pages, change vs last week.
   - Any website check failures noted in the chadkishagency-website repo's Actions (if visible), otherwise skip.
2. Check listings and the live website as before (`chadkishagency.com`, robots.txt, sitemap, Nextdoor, Yelp, BBB),
   marking anything you can't fetch as **Not verified** with how to check it by hand.
3. Run the orchestrator's specialist steps that are due this week (see CLAUDE.md execution order); draft
   posts and the next page into `site/drafts/`.
4. Update `TODO.md`, `data/actions.csv`, `data/scorecard.csv` (replace the old `ai_cited` "of 8" row with the
   new site-cited % from step 1, noting the method changed on 2026-11-29), and add a weekly entry to
   `saas/docs/pilot-log.md`.
5. Add to `memory/winning_patterns.md` only lessons backed by a measured change.
6. Write `outputs/<YYYY-MM-DD>/weekly-report.md`: top 5 actions for the owner first, in plain language.

7. **Before you finish, check your own work.** Run `ls` on every file you mention in the report, `TODO.md` or
   `data/actions.csv`. If a draft or output file does not exist, either create it or say plainly that it was NOT
   created; never list it as "in progress" or "waiting on you". Make sure no placeholder text is left in the report
   (for example a line that only says `SOMETHING_SECTION`). An automatic check fails the run if you leave either.

Never deploy the website, edit the Google Business Profile, post, or reply to reviews.
