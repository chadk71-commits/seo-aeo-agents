# Weekly report: Tuesday 2026-12-01 (catch-up run)

Chad Kish: Allstate Insurance, 114 NW Main St, Easley SC. This is a second run in the same week as Monday's 11/30 report. It fills the gap from that run (the Claims page was reported but never saved) and rechecks your listings. Nothing was published or changed on Google or the website.

## Your top 5 actions this week
1. **Look over the new Claims help page draft (10 min).** It's in `site/drafts/2026-12-01/claims-help.html`. It covers what to do after a car accident or home damage, how to report a claim, what to have ready, and 5 FAQs, and it ends with your office number, (864) 859-3985. It doesn't list an Allstate claims phone number, because I couldn't open allstate.com today to confirm one. Instead it sends people to the number on their ID card, the Allstate app, or your office. Reply "OK claims page" or send edits. Allstate may want to review the wording first.
2. **Fix Nextdoor (5–10 min).** It was rechecked today and still shows another agent's phone, (412) 607-8425, and their email ([nextdoor.com/pages/chad-kish-allstate-easley-sc](https://nextdoor.com/pages/chad-kish-allstate-easley-sc/), checked 2026-12-01). Claim the page or use "report incorrect info".
3. **Add your website to Bing Webmaster Tools (15 min).** Your site was still cited as a source in 0% of non-brand AI answers (see below). Bing can import it straight from Search Console.
4. **Send the Allstate email (15 min)** from `outputs/2026-11-25/allstate-request.md`. Also ask them to link chadkishagency.com from your Allstate agent page.
5. **Restart asking for reviews (1 hr setup)** using `outputs/2026-11-25/review.md`. Ask every customer, with no incentives and without picking who gets asked.

Also open: the Yellow Pages fixes (below). Posts #1 and #2 stay cancelled, as you asked. Post #3 (Easley) is still a draft in `site/drafts/2026-11-30/gbp-posts.md` for Dec 8, and its parade date is still **Not verified**.

## What the numbers say
### AI answers (fresh, 2026-11-30; no new answers since Monday's report)
Source: `data/ai_visibility_summary.csv`. The newest run, `20261130T2358Z`, made only 2 API calls per engine (`data/ai_usage.csv`). It re-scored the same 11/30 answers, so its numbers match `20261130T0051Z`. That's 15 non-brand questions × 3 tries = 45 answers per engine, with 95% ranges.

| Non-brand questions | ChatGPT (gpt-6-luna) | Claude (claude-sonnet-5-5) |
|---|---|---|
| Names your agency | **8.9%** (4–21%) | **15.6%** (8–29%) |
| Cites chadkishagency.com as a source | **0%** (0–8%) | **0%** (0–8%) |
| Gives the closed 4891 Hwy 153 address | **0%** (0–8%) | **0%** (0–8%) |

- **Change since last week:** none can be measured. This is still the first week of the new method (2026-11-29), and no new answers have been collected yet. Next Monday's pull will be the first real comparison.
- **Brand questions:** both engines named you 9 of 9 times (100%, range 70–100%). Claude gave the old 4891 address as yours 1 time in 9 (11%, range 2–44%).

### Google profile (from the last saved month; this run has no Google sign-in)
Source: `data/gbp-monthly.csv`. **October 2026:** 141 calls, 223 interactions, 53 direction requests, 29 website clicks. **November 2026** (partial, last saved): 144 calls. Reviews were 177 at 4.5★ on 2026-11-25. That's **Not verified** since then.

### Search Console
Not connected (per today's freshness check), so there are no Search Console numbers.

## Listings and website check (2026-12-01)
| What | Result |
|---|---|
| chadkishagency.com + 4 service pages + privacy policy | All 200. www redirects (301) to the bare domain. |
| robots.txt / sitemap.xml | Allows all crawlers. Sitemap lists 6 URLs. |
| Google verification tag | Present on the live homepage. |
| Nextdoor | **Wrong:** phone (412) 607-8425 and another agent's email. Address 114 NW Main St is correct. |
| Yellow Pages #546842635 | **Wrong:** 4891 Highway 153, Easley 29642, (864) 671-1117 ([link](https://www.yellowpages.com/easley-sc/mip/allstate-insurance-agent-chad-kish-546842635), checked 2026-12-01). |
| Yellow Pages #543543629 | **Not verified** today. On 11/30 it showed 123 NE Main St. Check it by hand: [link](https://www.yellowpages.com/easley-sc/mip/allstate-insurance-agent-chad-kish-543543629). |
| BBB | **Not verified.** The profile URL returned 404 to the page reader today. Search "Chad Kish Allstate" on bbb.org and check the address and phone. |
| Yelp, Allstate agent page, Google Maps website | **Not verified** (they block automated checks or need a sign-in). Check them by hand: [Yelp](https://www.yelp.com/biz/allstate-insurance-agent-chad-kish-easley-2), [Allstate page](https://agents.allstate.com/chad-kish-easley-sc.html), and Google Maps. |
| Website checks (chadkishagency-website Actions) | Not visible from this run, so skipped. |

## Specialist steps this run
- **Research, categories, reviews, posts calendar, AEO, AI Mode, fan-out:** not rerun. They were run or checked on 11/25 and 11/30, and there's no new data.
- **Services / on-page:** Claims help page drafted: `site/drafts/2026-12-01/claims-help.html`. It has FAQ schema, makes no coverage or savings promises, and says Allstate decides claims.
- **Deep Search:** skipped (no research-style gap).
- **Analytics:** nothing added to `memory/winning_patterns.md`, because there's no measured change yet.

## Needs your approval
- [ ] Claims help page draft (`site/drafts/2026-12-01/claims-help.html`)
- [ ] Post #3 (Easley) by Dec 7, only once the parade date is confirmed

Files updated: `TODO.md`, `data/actions.csv`, `data/scorecard.csv` (source note only; values unchanged), `saas/docs/pilot-log.md`. New: `outputs/2026-12-01/weekly-report.md`, `site/drafts/2026-12-01/claims-help.html`.
