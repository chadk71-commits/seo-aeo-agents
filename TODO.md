# To-do — Chad Kish: Allstate Insurance + LocalCite

This list is mirrored in the dashboard's **Action plan** (data/actions.csv, ranked across both tracks). When you change one, update the other; the Monday run keeps them in sync.

Two tracks in one project: **A. Agency** (your live SEO/AEO work) and **B. LocalCite** (the SaaS idea, in `saas/`). Track A comes first: its results are Track B's proof.

---

# A. Agency

## This week (you)
- [ ] **Email Allstate** (draft: outputs/2026-11-25/allstate-request.md): fill in contact name, send from your email
  - Close duplicate Google listing at 4891 SC-153 Ste B (keep 671-1117 working)
  - Who manages/syncs the main Google profile (phone and website reverted before)
  - Marketing pre-approval rules; privacy policy review; multi-policy discount wording on /home-and-auto-bundle
- [x] ~~Approve post #1 (Pickens parade) and post #2 (Anderson)~~ CANCELLED by owner 2026-11-30; nothing was posted. Posts #3–6 are drafts in site/drafts/2026-12-08/gbp-posts.md
- [ ] **Approve Google posts #3–6** (`site/drafts/2026-12-08/gbp-posts.md`, created 2026-12-08): Easley holiday safety (Dec 8–9; parade date still not published, so it's left out), e-bike gifts (Dec 10), frozen pipes (Dec 15), holiday travel (Dec 17; check the SCDPS tips by hand first)
- [ ] **Restart asking for reviews** (process + templates: outputs/2026-11-25/review.md). Newest review is ~9 weeks old.
- [ ] **Fix Nextdoor**: still showed another agent's phone (412) 607-8425 on 11/30, 12/1 and 12/8. Claim the page or use Nextdoor's "report incorrect info"; your edit didn't stick
- [ ] Send a test quote through chadkishagency.com to confirm the form still emails you
- [ ] Start asking new callers "How did you hear about us?"
- [ ] **Add the site to Bing Webmaster Tools** (sign in, import from Search Console, submit sitemap). On 11/30 neither AI engine cited chadkishagency.com in any answer, and the site didn't appear in a web search index (site: search, 11/30)
- [ ] Ask Allstate to link chadkishagency.com from your agent page; add it to Facebook and Yelp

## Listings cleanup (you)
- [ ] Update old Hwy 153 address on Yelp, BBB, Yellow Pages, Superpages, D&B, dandb, Yahoo Local (list in outputs/2026-11-25/research.md)
  - Yellow Pages has **two** listings: #546842635 (4891 Highway 153, 671-1117) and #543543629 (shows **123 NE Main St**, a wrong street, with 859-3985; seen 11/30 and 12/8). Both still wrong on 12/8
- [ ] Merge or remove duplicate Facebook page (facebook.com/profile.php?id=100089606085761)
- [ ] Recheck Google Maps shows chadkishagency.com as the website (edit was under review 11/25)
- [ ] Add 3–5 real photos to Google profile (team, front desk, storefront)
- [ ] Decide on replying to unreplied 1–2★ reviews (drafts: outputs/2026-11-25/gbp-optimization.md, section C)

## Website (Claude builds, you approve; plan: outputs/2026-11-25/design-plan.md)
- [ ] About Chad Kish / Team page: needs a photo of you + team and a short bio
- [ ] **Approve the Claims help page draft**: `site/drafts/2026-12-01/claims-help.html` (created 2026-12-01). 
- [ ] **Approve the Auto insurance page draft**: `site/drafts/2026-12-08/auto-insurance.html` (created 2026-12-08; SC minimum limits sourced to doi.sc.gov). It links to /claims-help, so publish it with the Claims page. Then Claude drafts the Home page
- [ ] Optional: simple analytics (Plausible/Fathom or GA4); Search Console is done
- [ ] Add real local boat details (marinas/ramps you work with) to /boat-insurance
- [ ] Recheck SC boat-insurance bills (S.26, H.3846, H.3771) before boating season
- [ ] Optional: local golf cart ordinances (Easley, Pickens, Anderson, Greenville) for /golf-cart-insurance

## Results tracking
- Dashboard: https://claude.ai/artifact/FUDvstBvmPF1GsnrPrMi7d (private; data in data/gbp-monthly.csv, data/scorecard.csv; the Monday run updates it)
- [ ] Monthly: add calls to 859-3985 and 671-1117 from your phone system, and new households / bundles / specialty policies from your agency system

---

# B. LocalCite (SaaS idea, docs in saas/docs/)

## Blockers: decide before any building
- [ ] **Appearify:** read your pilot terms/NDA; continue, end, or get written clearance (saas/docs/risks-and-open-questions.md, section A)
- [ ] **Allstate:** check your agency agreement on outside businesses; ask for written approval; decide which entity would own LocalCite (section B)

## Decisions (after the blockers clear)
- [ ] Fix the 90-day go/no-go test using this agency's dashboard (risks doc, section C)
- [ ] Name: LocalCite recommended (fallback AgentCited); run a trademark check first (saas/docs/positioning.md)
- [ ] MVP = the 7 features in saas/docs/prd.md only; auto-publishing waits
- [ ] Google AI Overviews / AI Mode checks: manual in MVP (recommended), vendor, or skip
- [ ] Stack: Next.js + Supabase vs. reuse the Python/CrewAI code in src/ (saas/docs/architecture.md)
- [ ] Which AI engines to monitor (recommended: OpenAI, Gemini, Claude; Perplexity once its API is confirmed)
- [ ] Google Business Profile API: apply now or later, and in whose name
- [ ] Cost ceiling per client (estimate ~$20–25/month in AI costs; check current pricing)
- [ ] Pick 3–5 friendly pilot agencies; free or at cost; pricing to test
- [ ] Time and budget until the go/no-go date

## Automatic
- The Monday run adds a weekly entry to saas/docs/pilot-log.md: numbers, steps done by hand (= features to automate), what broke, time spent.
- The dashboard page is stored in the dashboard itself (redesign published 2026-11-25); its data is in data/.

---

## Automatic (both tracks)
- Weekly run every Monday ~8 AM (scheduled task "seo-aeo-weekly-cycle"): checks listings, site, Google profile, AI answers; drafts posts and the next page; updates this list, the dashboard and the pilot log; writes outputs/<date>/weekly-report.md. Never publishes.

## Done 2026-11-25
- [x] LocalCite planning docs written (positioning, PRD, architecture, risks) and merged into this project under saas/
- [x] Results baseline pulled (Google profile Jun–Nov: 1,004 calls, avg 172/month Jun–Oct) and dashboard built
- [x] Google profile: 12 services with descriptions and "Insurance agency" category confirmed live
- [x] Google Search Console set up and verified, sitemap submitted (6 pages), homepage re-crawl requested
- [x] Design Phase 1 live: new H1/intro, 6-question FAQ + schema, Coverage menu, linked footers, mobile call bar, compiled CSS, hero 691 KB to 127 KB. Live site source is site/v4.
- [x] Published /golf-cart-insurance and /e-bike-insurance (SC Code § 56-2-90 and § 56-1-10 verified)
- [x] Published /home-and-auto-bundle and /boat-insurance; sitemap.xml and robots.txt
- [x] Website schema fixed (towns, map pin, hours, logo); claims cleaned up; privacy policy live; "since 2013" everywhere
- [x] Google profile: website → chadkishagency.com, quote booking link, new description
