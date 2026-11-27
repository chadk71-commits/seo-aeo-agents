# Kish SEO/AEO Agents: Spec

## What it does
A team of 11 AI agents researches the local insurance market, audits the agency's Google Business Profile, website and AI-answer visibility, and drafts ranked fixes. It runs weekly, tracks results on a dashboard, and never publishes anything without the owner's approval.

## Who it's for
Chad Kish and staff at Chad Kish: Allstate Insurance in Easley, SC. Today the agency loses local searches to State Farm agents and carrier directory pages, AI answer tools rarely cite its website and sometimes give the old address, and there is no simple way to see whether marketing changes bring in more calls.

## v1 features
- 11 Claude Code agents with shared ground rules (sources required, compliance, approval gate)
- Full cycle that writes dated reports and a top-10 action list to `outputs/<date>/`
- Weekly scheduled run: rechecks open problems, tests 8 buyer questions in search and AI tools, drafts 2 Google posts and the next page, updates `TODO.md`
- Dashboard (Claude artifact) with Google profile calls by month, scorecard, and an action plan with Done buttons
- Rebuilt website in `site/v4/` with correct schema and service pages for bundle, boat, golf cart and e-bike
- LocalCite product plan in `saas/docs/`

## What "done" means
- [x] A full cycle runs and saves sourced reports to `outputs/<date>/`
- [x] The website has correct InsuranceAgency/FAQ/Service schema and passes Google's Rich Results Test
- [x] The dashboard shows the Jun–Nov baseline and the open action plan
- [x] The weekly run is scheduled
- [ ] The weekly run completes on its own and updates `TODO.md` and the dashboard (first run Monday Nov 30, 2026)
- [ ] AI answer checks show the correct address in 8 of 8 tests (baseline: 2 of 8 wrong)
- [ ] The website is cited in at least 1 of 8 AI answer checks (baseline: 0)
- [ ] TODO: set a calls target for the 90-day review (baseline: 172 profile calls a month, Jun–Oct average)

## Not in v1
- Backlink and referring-domain tracking (Search Console Links report, Ahrefs)
- Website deploys to Netlify from its own GitHub repo (chadkishagency-website), not this one
- Running the Python/CrewAI version
- Automated tests
- LocalCite as a product for other agencies (blocked on Appearify pilot terms and Allstate's outside-business approval)
