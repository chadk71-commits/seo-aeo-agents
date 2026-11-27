# PRD: LocalCite MVP, Insurance Edition (draft, 2026-11-25)

## Problem
Local agencies get most calls from Google (Chad Kish agency: 141–204 GBP calls/month, Jun–Oct 2026, `data/gbp-monthly.csv`). AI answers increasingly pick which business gets named, and they repeat stale third-party data. In cycle 1, the agency's site appeared in 0 of 8 buyer-question checks, and 2 of 8 answers gave a wrong address (`data/scorecard.csv`). Agents lack the time and the know-how to find and fix this weekly.

## MVP scope = what was done by hand for agency #1
The software version of this project's agency system (everything outside `saas/`). If a feature wasn't needed for agency #1, it's not in the MVP.

| # | Feature | Hand-run equivalent | MVP behavior |
|---|---|---|---|
| 1 | **Business profile (single source of truth)** | `config/business.md` | Structured form: legal name, NAP, hours, phones, service area, lines written, licenses (state + number), carrier(s), captive/independent, approved claims. Agents may not state anything outside it; missing fields show as "unknown." |
| 2 | **Weekly AI-answer checks** | `aeo.md` §8 (20-question prompt set), `ai-mode.md` | Run the tenant's prompt set (default 20, templated by city and lines) through API-available engines; record mentioned / cited / wrong NAP / competitors named. Google AI Overviews / AI Mode: **manual check list** in MVP (see architecture). |
| 3 | **Weekly listing checks** | NAP audit (Nextdoor, Yelp, BBB, duplicate GBP) | Compare known listings to the profile; flag mismatches. Owner pastes URLs; fetch where allowed, else checklist. |
| 4 | **Prioritized action list** | `seo_aeo_cycle.md` top-10 | Top 10 actions ranked by expected call impact vs. effort, each with owner, exact change, and how it's measured. |
| 5 | **Drafts** | content-strategy, services, review agents | Google posts (weekly), service-page copy, review replies. Each draft runs through compliance checks (below). Copy/export only. |
| 6 | **Approval gate** | "Needs human approval" checklist | Every public-facing item: Draft → Compliance check → Licensed approver approves → "Ready to publish" (human publishes by hand). Logged. |
| 7 | **Results dashboard** | `data/scorecard.csv`, system-summary.html | Calls (GBP Performance, entered monthly or via API once approved), Google reviews and days since newest, AI mentions/citations over time, wrong-NAP count, actions done. Baseline vs. now. |

**Post-MVP:** auto-publishing to GBP (needs GBP API approval) and websites (Netlify/WordPress); call tracking; competitor Map Pack grid; multi-location; white-label; other verticals.

**Non-goals:** generating reviews, outreach or texting from the platform; rate quotes; any claim of guaranteed rankings or AI placement.

## Users
- **Agency owner** (licensed): sets up the profile, approves, sees the dashboard.
- **Staff**: drafts and marks tasks done; can't approve public content unless licensed and allowed.
- **Founder/admin**: runs onboarding, reviews output quality during the pilot.

## Insurance Edition: compliance rules (enforced in prompts, checked by a rule pass, then by a human)
1. **No rate, savings or outcome promises.** Block phrases like "save $X," "lowest rates," "guaranteed," "you'll pay less," or "under $20/month." Agency #1 already had both on live surfaces: the old GBP description said "My goal is for everyone to pay less" (`gbp-optimization.md`) and the homepage had "<$20/month" and "$600 saved" (cycle action #3). Allowed: "review the discounts you may qualify for."
2. **Captive vs. independent framing.** Profile field drives copy. Captive: name the one carrier ("your local Allstate agent"), never "multiple carriers," "we shop around" or "compare companies." Independent: may say they compare carriers, but only name carriers listed in the profile. Flag carrier trademarks and logos for carrier-brand review. Agency #1's site wrongly said "multiple carriers."
3. **Licensed-approver sign-off.** Only a user marked licensed (state + license number on file) can approve public content. Approval records who, when, the exact text, and a checkbox: "I confirm this meets my carrier's marketing rules." Captive agents: add a "carrier pre-approval needed?" flag. Agency #1 still has open questions for Allstate about pre-approval (cycle action #7).
4. **TCPA-safe review requests.** MVP drafts the wording only; the platform sends nothing. Templates assume the agency has consent for texts and include identification and opt-out ("Reply STOP"). Ask every customer, not only happy ones (Google treats review gating and incentives as violations: [Google fake-engagement / restrictions](https://support.google.com/business/answer/14114287)). In Aug 2025 the FCC reinstated the prior "prior express written consent" definition after the 11th Circuit vacated the one-to-one rule ([Federal Register 2025-16641](https://www.govinfo.gov/content/pkg/FR-2025-08-29/html/2025-16641.htm)). Each agency's counsel or carrier decides what consent it needs; show that disclaimer in the product.
5. **Licenses and claims shown only from the profile.** No made-up ratings, counts or testimonials. Every number in output links to a source or reads "Not verified" (current ground rules in `.claude/agents/*.md`).

## Success metrics (pilot)
- Agency #1 at 90 days vs. 2026-11-25 baseline: wrong-NAP AI answers 2/8 → 0; AI citations of own site above 0/8; Google reviews/month above the cycle-1 rate; GBP calls trend (seasonality noted).
- Product: drafts approved without edits ≥ 50%; zero compliance incidents; owner time ≤ 30 min/week.

## 5 decisions before coding
1. Confirm MVP = these 7 features only, and auto-publishing waits.
2. Is the Google AIO/AI Mode check manual in MVP (recommended), paid via a SERP vendor, or left out?
3. Who can approve: owner only, or any licensed staff?
4. Launch with captive (Allstate-style) rules only, or captive and independent?
5. Pricing hypothesis to test with the first 3–5 friendly agencies (flat monthly vs. setup fee + monthly).
