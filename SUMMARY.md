# Project Summary — Chad Kish: Allstate Insurance + LocalCite
*As of November 25, 2026*

One project, two tracks:
- **A. Agency:** an SEO/AEO agent system that gets Chad Kish: Allstate Insurance (114 NW Main St, Easley, SC) found on Google and cited by AI answer engines, so more homeowners with vehicles call.
- **B. LocalCite:** a plan to turn that system into software for other local agencies. Planning only; nothing is built.

Open items for both tracks are in **TODO.md**.

---

## A. Agency

### How it works
- **11 agents** in `.claude/agents/`: an overseer plus research, Google profile, reviews, posts, service pages, AEO, AI Mode, fan-out, Deep Search and analytics. They share ground rules: no made-up facts, sources for every number, compliance (no rate/savings promises, captive-Allstate framing, TCPA-safe review requests), and nothing public without your OK.
- **Source of truth:** `config/business.md` holds the verified name, address, phones, hours, towns, lines, Google profile details and known problems.
- **Weekly run:** every Monday ~8 AM. It checks listings, the website, the Google profile and 8 AI-answer questions; drafts posts and the next page; updates TODO.md, the dashboard and the pilot log; and writes `outputs/<date>/weekly-report.md`. It never publishes.

### What's live today
| Area | Before | Now |
|---|---|---|
| Website | One 1.4 MB page with false claims (multiple carriers, 4.9★, BBB A+, placeholder licenses) | 6 pages: homepage, Home & Auto Bundle, Boat, Golf Cart, E-Bike, Privacy. Correct schema, FAQ, Coverage menu, mobile call bar, compiled CSS, small images. Source: `site/v4/` |
| Google profile | 2-sentence description with a savings claim; 4 bare services | New description, 12 services with descriptions, "Insurance agency" category, chadkishagency.com website, quote booking link |
| Search Console | Not set up | Verified, sitemap submitted (6 pages) |
| Measurement | None | Results dashboard: https://claude.ai/artifact/FUDvstBvmPF1GsnrPrMi7d |

### Baseline (Google profile, Jun–Nov 2026)
- **1,004 calls** from the Google profile; **172 a month on average June–October.** That's the number to beat.
- 4.5★ from 177 Google reviews; newest about 9 weeks old.
- AI-answer checks: 0 of 8 showed the site; 2 of 8 showed a wrong address.
- Data: `data/gbp-monthly.csv`, `data/scorecard.csv`, `data/actions.csv`

### Biggest open problems
1. A duplicate Google listing for the closed Hwy 153 office still shows as open (needs Allstate).
2. Review requests have stopped.
3. The old Hwy 153 address is still on several directories; Nextdoor showed another agent's details.

### Where things are
| Folder / file | What |
|---|---|
| `config/business.md` | Verified agency facts (read first) |
| `.claude/agents/` | The 11 agents |
| `outputs/2026-11-25/` | Cycle 1 reports: research, Google profile audit and optimization, reviews, post calendar, service pages, AEO, AI Mode, fan-out, Deep Search, 30-day plan, design plan, Allstate email draft, system summary |
| `site/v4/` | Old copy of the website (Nov 26, 2026), not live. Live source is the `chadkishagency-website` repo (keep the Google verification tag) |
| `site/drafts/` | Page drafts waiting for approval |
| `data/` | Dashboard data |
| `src/` | Optional Python/CrewAI version (not installed) |

---

## B. LocalCite (SaaS idea)

### The idea
Software that does for local agencies what this project did by hand: a business profile, weekly AI-answer and listing checks, a ranked action list, ready-to-approve drafts, a human approval step, and a results dashboard. Insurance agencies first ("Insurance Edition").

### What's in `saas/docs/`
| Doc | Key points |
|---|---|
| `positioning.md` | Recommended name: **LocalCite** (fallback AgentCited); trademark check still needed |
| `prd.md` | MVP = 7 features from agency #1 only; auto-publishing waits; Insurance Edition compliance rules |
| `architecture.md` | Solo-founder stack options, multi-tenant data model, which AI engines have APIs (Google AI Overviews/AI Mode don't; scraping breaks Google's terms), Google Business Profile API access, roughly $20–25 per client a month in AI costs (estimate; check current pricing) |
| `risks-and-open-questions.md` | Two blockers: Appearify pilot terms and the Allstate agency agreement. A 90-day validation plan using this agency |
| `pilot-log.md` | Weekly evidence from agency #1: numbers, steps done by hand (= features to automate), what broke, time spent. The Monday run adds to it |

The dashboard page itself is stored in the dashboard (no local copy); its data files are in `data/`.

### Recommended path
1. Clear the two blockers (Appearify terms, Allstate approval).
2. Run the agency system for 90 days and judge it by the dashboard.
3. Only then decide on building, pilot agencies and pricing.
