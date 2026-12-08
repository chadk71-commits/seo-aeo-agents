# Weekly report: Monday 2026-12-08

Chad Kish: Allstate Insurance, 114 NW Main St, Easley SC. Nothing was published or changed on Google, the website or any listing.

## Your top 5 actions this week
1. **Approve this week's Google posts (10 min).** They're in `site/drafts/2026-12-08/gbp-posts.md`:
   - **#3, Easley holiday safety.** Post it today or tomorrow. The parade sentence was removed because the 2026 Easley parade date still isn't published.
   - **#4, e-bike gifts.** Post it Thu Dec 10.
   - **#5, frozen pipes.** Post it Tue Dec 15. Its tips are checked against Clemson Extension.
   - **#6, holiday travel.** Post it Thu Dec 17, but first check the SC Public Safety tips by hand (steps are in the file).

   Reply "OK posts 3–6" or tell me which ones to change. Posting regularly is one of the few profile signals you control. The 11/25 audit found 1 recent post and then a 3-year gap.
2. **Look over the new Auto insurance page draft (10 min).** It's in `site/drafts/2026-12-08/auto-insurance.html`. It covers South Carolina's required minimum coverage (25/50/25 plus uninsured motorist), sourced to the [SC Department of Insurance](https://www.doi.sc.gov/690/Automobile-Insurance) (checked 2026-12-08). It also lists the towns you serve and 5 FAQs, with no price or savings claims. Two things to confirm:
   - Do you offer roadside assistance and rental reimbursement as extras? If not, I'll delete that line.
   - It links to the Claims help page, so the two should go live together. The Claims draft (`site/drafts/2026-12-01/claims-help.html`) is still waiting for your OK.
3. **Fix Nextdoor (5–10 min).** It's the 3rd week in a row that it shows another agent's phone, (412) 607-8425 ([nextdoor.com/pages/chad-kish-allstate-easley-sc](https://nextdoor.com/pages/chad-kish-allstate-easley-sc/), checked 2026-12-08). Claim the page, or use "report incorrect info".
4. **Send the Allstate email (15 min)** from `outputs/2026-11-25/allstate-request.md`. This week's data makes one request more important: ask Allstate to link chadkishagency.com from your Allstate agent page. AI engines cited agents.allstate.com 30 times this week and your own site 0 times. The Allstate page is where they look.
5. **Restart asking for reviews (1 hr setup)** using `outputs/2026-11-25/review.md`. Ask every customer, with no incentives and without picking who gets asked. Your newest Google review was about 9 weeks old on 11/25, so it's closer to 11 weeks now.

Also still open: the Yellow Pages fixes (both listings still wrong, see below) and adding the site to Bing Webmaster Tools.

## What the numbers say
### AI answers (fresh, run 20261208T0024Z, 2026-12-08)
Source: `data/ai_visibility_summary.csv`. That's 15 non-brand questions × 3 tries = 45 answers per engine, with 95% ranges. "Last week" is run 20261130T0051Z.

| Non-brand questions | ChatGPT (gpt-6-luna) | Claude (claude-sonnet-5-5) |
|---|---|---|
| Names your agency | **6.7%** (2–18%); last week 8.9% (4–21%) | **24.4%** (14–39%); last week 15.6% (8–29%) |
| Cites chadkishagency.com as a source | **0%** (0–8%); last week 0% | **0%** (0–8%); last week 0% |
| Gives the closed 4891 Hwy 153 address | **0%** (0–8%); last week 0% | **0%** (0–8%); last week 0% |

- **Change since last week: none is real.** Claude went up and ChatGPT went down, but each engine's range overlaps with last week's, so both moves could be chance.
- **Brand questions** (they name the agency, so they always look good): ChatGPT named you 8 of 9 times (88.9%, range 56–98%), and Claude 9 of 9 (100%, 70–100%). Neither gave the 4891 address as yours (0 of 9, range 0–30%). Last week Claude did that 1 time in 9. Claude mentioned 4891 as the *old/closed* office in 3 of 9 brand answers.
- **Where you show up** (from `data/ai_answers.csv`, same run): only on the bundle questions (Claude 6 of 6), "Allstate vs State Farm in Easley" (both engines, 6 of 6) and "just moved to Easley" (Claude 2 of 3). You were named in **0 of 18** answers on the three niche questions (golf cart, e-bike, boat) and **0 of 24** on the four other-town questions (Powdersville, Pickens, Piedmont, Anderson). The competitors named most often were Daniel Crosby and Meg Boyles (State Farm), Stephen Rice (Allstate), Farm Bureau and Byars.
- **Sources the engines cited:** agents.allstate.com (30 links), agents.libertymutual.com (15) and agency.nationwide.com (7). chadkishagency.com was cited **0 times**. Your niche pages are live but aren't being found yet. Bing Webmaster Tools and a link from your Allstate page are the quickest ways to help.

### Google profile (from the last saved month; this run has no Google sign-in)
Source: `data/gbp-monthly.csv`. **October 2026:** 141 calls, 223 interactions, 53 direction requests, 29 website clicks. **November 2026** (partial, last saved): 144 calls. Reviews were 177 at 4.5★ on 2026-11-25, **Not verified** since then.

### Search Console
Not connected (per today's freshness check), so there are no Search Console numbers.

## Listings and website check (2026-12-08)
| What | Result |
|---|---|
| chadkishagency.com and its 5 other sitemap pages | All return 200. www redirects (301) to the bare domain. |
| robots.txt / sitemap.xml | Allows all crawlers. Sitemap lists 6 URLs (lastmod 2026-11-25). |
| Google verification tag | Present on the live homepage. |
| Nextdoor | **Wrong:** phone (412) 607-8425. Address 114 NW Main St is correct. |
| Yellow Pages #546842635 | **Wrong:** 4891 Highway 153, Easley 29642, (864) 671-1117 ([link](https://www.yellowpages.com/easley-sc/mip/allstate-insurance-agent-chad-kish-546842635), checked 2026-12-08). |
| Yellow Pages #543543629 | **Wrong:** 123 NE Main St, Easley 29640, with the right phone, (864) 859-3985 ([link](https://www.yellowpages.com/easley-sc/mip/allstate-insurance-agent-chad-kish-543543629), checked 2026-12-08). |
| BBB | **Not verified.** The search page needs a browser. Search "Chad Kish Allstate" on bbb.org and check the address and phone. |
| Yelp, Allstate agent page | **Not verified.** Both return 403 to automated checks. Check them by hand: [Yelp](https://www.yelp.com/biz/allstate-insurance-agent-chad-kish-easley-2), [Allstate page](https://agents.allstate.com/chad-kish-easley-sc.html). |
| Google Maps website field | **Not verified** (needs a Google sign-in). |
| Website checks (chadkishagency-website Actions) | Not visible from this run, so skipped. |

## Specialist steps this run
- **Research, categories, reviews, AEO, AI Mode, fan-out:** not rerun. They were done on 11/25, and this week's AI data didn't show a new gap that would need them (findings above).
- **Posts calendar:** posts 3–6 were drafted with sources rechecked. Event-date check: the City of Easley page still shows only the [2024 parade](https://cityofeasley.com/events/easley-christmas-parade-of-lights). The frozen-pipe tips are from [Clemson HGIC](https://hgic.clemson.edu/factsheet/preventing-pipe-freezing-by-flowing-water-in-south-carolina-homes/). The SCDPS winter page returned 404, so that's **Not verified**.
- **Services / on-page:** the Auto insurance page is drafted. The Home insurance page is next.
- **Deep Search:** skipped (no research-style gap).
- **Analytics:** nothing added to `memory/winning_patterns.md`, because no change was real this week.

## Needs your approval
- [ ] Google posts 3–6 (`site/drafts/2026-12-08/gbp-posts.md`)
- [ ] Auto insurance page draft (`site/drafts/2026-12-08/auto-insurance.html`)
- [ ] Claims help page draft (`site/drafts/2026-12-01/claims-help.html`)

Files updated: `TODO.md`, `data/actions.csv`, `data/scorecard.csv` (AI rows now 2026-12-08), `saas/docs/pilot-log.md`. New: `outputs/2026-12-08/weekly-report.md`, `site/drafts/2026-12-08/gbp-posts.md`, `site/drafts/2026-12-08/auto-insurance.html`.
