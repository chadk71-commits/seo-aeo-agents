# AEO / GEO Citation Readiness (cycle 2026-11-25)

Agent: aeo. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley, SC 29640, (864) 859-3985.
Inputs: `config/business.md`, `outputs/2026-11-25/research.md`, `services.md` (the page drafts; this file builds on them and does not rewrite them), `content-strategy.md`, the local copy `site/updated/index.html` (checked with grep and byte offsets), and live checks run 2026-11-25.

**Status: RECOMMENDATIONS AND DRAFTS ONLY.** Nothing goes live without owner approval and Allstate marketing/compliance review. Items marked **[COMPLIANCE]** need a licensing review. Items marked **(CONFIRM)** need the owner.

---

## 0. Summary of findings

1. **AI fetchers see an almost empty homepage. This is the biggest AEO problem, and it is new this cycle.** The live page is 1,413,473 bytes. About 925 KB of that is a base64 JPEG embedded between the hero and the Services section. The tail holds another inline image of about 170 KB.
   - Byte offsets in `site/updated/index.html`: hero H1 at about byte 139,000. Services heading at byte 1,069,079. Testimonials at 1,083,272. About at 1,099,022. Contact and address at about 1,274,000–1,277,000.
   - A WebFetch of https://chadkishagency.com/ on 2026-11-25 returned only the title and "Skip to main content". A second fetch at offset 100,000 reached the hero text (headline, phone, "Licensed in SC, GA & NC", "15+ Years") and then cut off inside image data.
   - So the services, About, address and contact text never reached that fetcher. Every AI engine's page-size and extraction limits are **Not verified**, but tools that truncate long pages (as WebFetch did) will behave the same way.
   - The JSON-LD sits at byte 2,295, ahead of all the images.
2. **Access is open.** robots.txt, sitemap.xml, llms.txt and llms-full.txt all return 404 (curl, 2026-11-25). Nothing is blocked.
   - Requests with spoofed user agents (OAI-SearchBot, PerplexityBot, Claude-SearchBot, ClaudeBot, GPTBot, Googlebot) all got 200 from Netlify. That shows no user-agent filtering. It does **not** prove each engine's real crawler (which is verified by IP) gets through. To check by hand:
   - Google Search Console URL Inspection covers Googlebot; Bing Webmaster Tools covers Bingbot.
   - Neither covers the AI bots. For those, ask ChatGPT (search on) and Perplexity to open https://chadkishagency.com/ and list the services and address they see.
   - `www` 301-redirects to the non-www site, which is correct.
3. **chadkishagency.com appeared in none of the 8 buyer queries run today** (section 9). When the agency did appear, it came only through experience.com and BBB, and the AI-style summaries gave **wrong addresses**: 4891 Hwy 153 (closed) in one answer and 1738 E Main St (a State Farm agent's address, per research.md) in another, plus the old (864) 671-1117 number. AI engines are repeating the dirty third-party data.
4. **Trust and verifiability problems on the homepage** (confirmed in the local HTML, 2026-11-25):
   - "multiple carriers" appears twice (bytes 1,070,767 and 1,080,091), plus "30+ Carrier Partners" and "dozens of top-rated insurers" (services.md 0a).
   - "4.9★" at byte 1,082,757 and "1,200+" at byte 1,082,372, both unsourced.
   - A "$600" savings testimonial at byte 1,084,416, alongside testimonials that look like placeholders.
   - "#XXXXXXXX" licence numbers at byte 1,271,630.
   - privacy-policy.html, terms-of-use.html and accessibility.html all return 404.
   - AI engines cross-check claims against other sources. A "4.9★" on the site next to 4.46 on experience.com, or "multiple carriers" from an Allstate captive agent, gives an engine a reason to distrust or skip the page.
5. **No visible last-updated date and no FAQ block** anywhere on the site. The schema has no `dateModified` and no FAQPage.

---

## 1. Prioritized change list

Ranked by effect on whether AI engines can retrieve, trust and cite the agency, and by effort. P0 = do this week.

| # | Priority | Change | Why (AEO) | Effort | Owner |
|---|---|---|---|---|---|
| 1 | **P0** | Move all base64 images out of `index.html` into image files (section 2) | Most page text is unreadable to truncating fetchers | 30–60 min, web | Web person |
| 2 | **P0** | Remove or correct false and unverifiable claims: carriers, stats, testimonials, licence placeholders (section 3) | Contradicts other sources; it is a trust and legal risk | 1 hr + owner answers | Owner + web |
| 3 | **P0** | Fix third-party NAP that AI answers are repeating: Nextdoor, BBB, Yelp, Yellow Pages, D&B (section 7, tier A) | Today's AI-style answers gave the closed Hwy 153 address and a wrong 1738 E Main St address | 2–4 hrs, owner | Owner |
| 4 | **P1** | Publish a real privacy policy, or remove the 404 footer links. Same for terms and accessibility | Broken legal links are a quality signal; the form collects personal data | 1 hr + compliance | Owner + compliance |
| 5 | **P1** | Rewrite the hero as a 40–60 word answer-first entity statement (use services.md §1 hero copy) and add the "Where we serve" block | Gives engines one self-contained, quotable sentence: who, what, where, phone | 15 min | Web |
| 6 | **P1** | Add a homepage FAQ block with question headings + FAQPage schema (section 4) | Extractable Q&A; the agency currently has no Q&A an engine can lift | 1 hr | Web + agent approval |
| 7 | **P1** | Add robots.txt and sitemap.xml (section 5). llms.txt is optional | Faster discovery of the new pages. robots.txt is a clean "allowed" signal | 15 min | Web |
| 8 | **P1** | Build the services.md pages in its order (bundle, golf cart*, boat, e-bike*, home, auto), each answer-first with FAQ and sourced facts | No competitor has golf cart/e-bike pages (research.md). These are the most citable gaps | Per page 1–2 hrs | Web + compliance |
| 9 | **P2** | Add an evidence layer: a licensed-agent byline, a "reviewed by" line with date, named-source statistics (section 6) | Engines prefer content with named sources, dates and credentials | 30 min per page | Owner + web |
| 10 | **P2** | Visible "Last reviewed" date + schema `dateModified` on every page. Refresh legal and rate-trend facts every year | Freshness signal | 10 min per page | Web |
| 11 | **P2** | Extend `sameAs` once listings are clean: experience.com, BBB, Yelp (only after its address is fixed) | Entity reconciliation across sources | 5 min | Web |
| 12 | **P2** | Earn third-party mentions (section 7, tiers B–C) | AI answers today cite directories, not agency sites | Ongoing | Owner |
| 13 | **P3** | Run the 20-question tracking set monthly (section 8) | Measurement | 1 hr/month | Analyst |

*Golf cart and e-bike pages only after Allstate confirms the agency writes them (services.md).

---

## 2. Fix #1: get the page text in front of AI fetchers (P0)

**What to do (web person):**
1. `site/updated/index.html` has four base64 raster images (measured 2026-11-25 by comparing base64 lengths with the files in the folder):
   - Bytes 11,841 and 1,278,490: about 121.5 KB each. These match `logo.jpg` (121,500 base64 chars), so the logo is embedded twice. Replace both with `<img src="logo.jpg" ...>`.
   - Byte 1,099,566: about 170 KB. This matches `office-sign.jpg` (170,072 chars). Replace it with `<img src="office-sign.jpg" ...>` and fix the alt text.
   - Byte 143,480: about **921 KB**, the hero background. There is no file for it yet. Decode it, compress it, save it as `/img/hero.jpg` (or .webp), and reference it by URL with `fetchpriority="high"`. Use `loading="lazy"` on the other images.
   - Two small inline SVG patterns (bytes 7,918 and 1,091,038) can stay.
2. Compress the images (WebP or JPEG at about 80% quality, 1600 px wide or less for the hero). Small inline SVG patterns (around 1 KB) can stay.
3. Target: `index.html` under 100 KB, with the services, About and contact text inside the first ~50 KB of HTML.
4. **Verify:** `curl -s https://chadkishagency.com/ | wc -c` should be under 100,000. Run a WebFetch or any "summarize this URL" tool again; it should list the services and the address.

This also speeds up page load on phones, which helps the call goal.

---

## 3. Fix #2: trust and verifiability cleanup (P0), with replacement copy

services.md §0a lists the blockers. Here is the AEO-ranked order and replacement copy. **[COMPLIANCE]** on all of it.

| Current text (live) | Problem for AI engines | Replace with |
|---|---|---|
| "We compare rates from multiple carriers" / "We shop multiple top-rated carriers" / "30+ Carrier Partners" / "dozens of top-rated insurers" | False for a captive Allstate agent (CONFIRM brokered carriers). Engines see "Allstate agent" on BBB, experience.com and the schema, so the claims contradict each other | "As a local Allstate agent, Chad Kish reviews Allstate coverage options with you and explains the discounts you may be eligible for." (If the agency also brokers other carriers, the owner names them and the copy says so.) |
| "4.9★ Average Review Score" | Only verified rating: 4.46 from 151 reviews on experience.com (https://www.experience.com/reviews/chad-7312150, checked 2026-11-25). Google rating: **Not verified** | Either delete it, or use a sourced line: "4.46 average from 151 reviews on Experience.com (as of November 2026)", linked to the source. Once the Google rating is checked by hand, it can replace this with its date. Refresh it every cycle |
| "1,200+ Families Protected" | Unsourced count | Delete it, or replace with a verifiable fact: "Office at 114 NW Main St, downtown Easley" |
| "15+ Years in Business" vs. schema `foundingDate` 2013 / footer "since 2013" | Internal contradiction. BBB says "12 years in business" (search summary, 2026-11-25) | One number everywhere, e.g. "Serving the Upstate since 2013" **(CONFIRM year)**. Match the schema `foundingDate` |
| "A+ BBB Rating", "PIA Member" | A+ appears in BBB's directory listing (search summary; profile page 403). PIA membership is unverified | Keep "A+ BBB rating" only with a link to the BBB profile once the owner confirms it is current and the BBB address is fixed. Delete PIA unless the owner can prove membership |
| Testimonials ("saved us nearly $600 a year"; Simpsonville/Spartanburg/Life/Commercial quotes) | Look like placeholders. Savings claim. Towns and lines the agency doesn't serve | Remove all four. Replace with 2–3 real reviews from experience.com or Google, **quoted with the customer's permission**, first name + town, no savings figures. Example layout: *"[real quote]" — [First name], Easley · via Experience.com, [month year]*. Never write or edit review text |
| "Often less than $20/month" (renters) | Price promise | Delete |
| "SC DOI License #XXXXXXXX · GA … · NC …" | Placeholder shown publicly; engines and people can't verify it | Real numbers (CONFIRM), e.g. "Chad Kish, licensed insurance agent: SC #[number], GA #[number], NC #[number]". The SC licence can then be checked on the SC DOI licensee lookup. Or delete the line until the numbers are in hand |
| Footer links privacy-policy.html, terms-of-use.html, accessibility.html (404) | Broken legal pages | Publish a privacy policy (the form collects names, emails and phone numbers) reviewed by compliance. Ask Allstate whether it supplies agent privacy text. Remove the terms/accessibility links until those pages exist |

---

## 4. Answer-first + extractable formats (P1)

**Hero:** use the 48-word answer-first paragraph already drafted in services.md §1, word for word. Don't write a second version.

**Homepage FAQ block** (new; place it above Contact). Question headings (H3), answers of 40–60 words, no rate or savings promises. Add matching FAQPage JSON-LD that uses the visible text exactly. Draft, **[COMPLIANCE]**:

> ### Is Chad Kish an Allstate agent?
> Yes. Chad Kish: Allstate Insurance is a local Allstate agency at 114 NW Main St in Easley, SC. We write Allstate home, auto and home-and-auto bundles, plus boat coverage, for families across Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville. Call (864) 859-3985.
>
> ### Where is the Chad Kish Allstate office?
> Our only office is at 114 NW Main St, Easley, SC 29640, in downtown Easley. The former Highway 153 office is closed. Call (864) 859-3985 before you visit, or request a quote online and we'll respond within one business day.
> *(CONFIRM 114 NW Main St is the only open office. This answer is deliberate: it corrects the wrong addresses AI answers are repeating.)*
>
> ### Can I bundle home and auto insurance with Chad Kish?
> Yes. We can write your home and your vehicles with Allstate and manage both from one local office. Bundling may qualify you for a multi-policy discount, depending on eligibility. Call (864) 859-3985 and we'll quote your home and auto together.
>
> ### What areas does Chad Kish Allstate serve?
> We work with families in Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville, from our office at 114 NW Main St, Easley. We're licensed in South Carolina, Georgia and North Carolina. Call (864) 859-3985 for a no-obligation quote.
>
> ### What is the minimum car insurance in South Carolina?
> South Carolina requires at least 25/50/25 liability coverage ($25,000 per person and $50,000 per accident for bodily injury, $25,000 for property damage), plus uninsured motorist coverage at the same limits, according to the SC Department of Insurance (doi.sc.gov, checked 2026-11-25).

The bundle and auto-minimum answers above restate services.md §2.1 FAQ 1 and §2.6 FAQ 1. Once those pages are live, keep the wording identical, or trim the homepage block to the two entity questions (Allstate agent, office location) and link out. Golf cart, boat and e-bike FAQs live on their own pages (services.md §2.2–2.4). Don't duplicate them on the homepage. Link to them instead.

**Format rules for all new pages** (in addition to services.md's shared rules):
- H2/H3 written as the buyer's question ("Is golf cart insurance required in SC?").
- Paragraphs of 3 sentences or fewer. One idea per paragraph.
- Use a list or table wherever a page compares options. Suggested table for the bundle page:

| | Separate home and auto | Home + auto bundle with one agent |
|---|---|---|
| Agents/carriers to call | Possibly two | One local office |
| Policies | Two | Still two (each keeps its own deductible) |
| Multi-policy discount | No | May qualify, depending on eligibility |
| Renewal review | Separate | Reviewed together |

---

## 5. Access files (P1)

All three files are missing (404). Add them to the Netlify Drop folder root.

**robots.txt** (draft):
```
User-agent: *
Allow: /

Sitemap: https://chadkishagency.com/sitemap.xml
```
No per-bot rules are needed. Everything, including OAI-SearchBot, PerplexityBot, Claude-SearchBot and Googlebot, is allowed by default. Blocking training crawlers (GPTBot, ClaudeBot, Google-Extended) is an owner choice. Whether that affects citations was not verified this cycle, so the simplest course is to allow everything. Never block the *search* bots listed above.

**sitemap.xml:** list the homepage now. Add each services.md page with a `<lastmod>` date when it goes live.

**llms.txt (optional, low priority):** whether any major answer engine uses it was not verified this cycle. Treat it as low impact. It costs 5 minutes. If added, keep it factual:
```
# Chad Kish: Allstate Insurance
> Local Allstate insurance agency at 114 NW Main St, Easley, SC 29640. Phone (864) 859-3985. Home, auto, home-and-auto bundles and boat insurance for Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville, SC.

## Pages
- [Home](https://chadkishagency.com/): agency overview, service area, contact
```
(Add page links as they launch. Golf cart and e-bike go in only after Allstate confirms.)

---

## 6. Evidence, entity clarity, freshness (P2)

**Evidence layer, on each page:**
- A byline under the H1: "Written and reviewed by Chad Kish, licensed insurance agent (SC #[CONFIRM]), Allstate agent in Easley. Last reviewed: [Month DD, YYYY]."
- Named-source facts with links and dates. Use only sources already verified this cycle:
  - SC DOI auto minimums: https://www.doi.sc.gov/690/Automobile-Insurance
  - S.C. Code § 56-2-90 (golf carts): https://www.scstatehouse.gov/code/t56c002.php
  - SCDNR boat registration FAQ: https://dnr.sc.gov/boating/Titling_and_Registration/Frequently_Asked_Questions.html
  - S.C. Code § 56-1-10 (e-bikes): https://www.scstatehouse.gov/code/t56c001.php
  - ICE data via ClaimsPages on Greenville's Q2 2026 homeowners-cost increase: https://www.claimspages.com/news/greenville-south-carolina-leads-us-in-homeowners-insurance-rate-increases-20261002/
  - Add III or NAIC statistics only after a specific figure, URL and date have been fetched. None were pulled this cycle.
- One short first-person quote from Chad per page, in his own words and approved by him. Example prompt to get it: "What's the one thing Easley homeowners miss when they bundle?" Do not invent the quote.

**Entity clarity:**
- The name on the site should lead with "Chad Kish: Allstate Insurance" (the Google name), with "Chad Kish Agency" as the alternate. The schema already has `alternateName`.
- NAP must be identical on the site, GBP, Allstate page, Facebook, BBB, Yelp and Nextdoor: **114 NW Main St, Easley, SC 29640 · (864) 859-3985**. The GBP primary is still (864) 222-3769 (business.md). Switching it is a gbp-agent item, and it matters here too.
- Schema additions (to the existing `#agency` block): `dateModified`; `sameAs` adding https://www.experience.com/reviews/chad-7312150 and the BBB profile URL once its address is fixed; a `Person` node for Chad (`jobTitle` "Insurance Agent", `worksFor` `#agency`, `hasCredential` with real licence numbers once supplied). The `sameAs` link to agents.allstate.com/chad-kish-easley-sc.html is already in the schema, but the URL returned 403 to curl on 2026-11-25. **Not verified** that it is the right agent page. The owner should open it in a browser and confirm.

**Freshness:** a visible "Last reviewed" date on every page. Review legal facts (golf cart statute, the boat bills S.26/H.3846/H.3771, auto minimums) and the review-count line every January, or sooner when a law changes.

---

## 7. Third-party mention targets

AI answers to today's queries drew on statefarm.com agent pages, progressiveagent.com, BBB category pages, experience.com, agency.nationwide.com, insuredbetter.com and 1800insurance.com (section 9). Those are the kinds of sources this agency needs to be on, and accurate on.

### Tier A — fix first (these are already cited, with wrong data)
| Target | URL | Action | Status |
|---|---|---|---|
| Nextdoor business page | https://nextdoor.com/pages/chad-kish-allstate-easley-sc/ | Claim it. Replace the other agent's phone (412) 607-8425 and email with (864) 859-3985 | Verified wrong (business.md) |
| BBB profile | https://prod.bbb.org/us/sc/easley/profile/insurance-agent/chad-kish-allstate-insurance-0654-1000026901 | Update the address to 114 NW Main St and the phone to 859-3985. Today's search summaries gave it as Hwy 153 / 671-1117 and as 1738 E Main St | Page 403. **Not verified**; check by hand |
| Yelp | https://www.yelp.com/biz/allstate-insurance-agent-chad-kish-easley-2 | Claim it via Yelp for Business and update the address | Shows Hwy 153 (search snippet) |
| Yellow Pages / Superpages | https://www.yellowpages.com/easley-sc/mip/allstate-insurance-agent-chad-kish-546842635 | Update the address and phone | Hwy 153 / 671-1117 (snippet) |
| Dun & Bradstreet | https://www.dnb.com/business-directory/company-profiles/allstate-insurance-agent:-chad-kish.01576bfc831fd6c903b0e232e8ca00e4 | Update through D&B's free update process | Hwy 153 (snippet) |
| Second Facebook page | https://www.facebook.com/profile.php?id=100089606085761 | Merge it or update it to the current NAP | Hwy 153 per search summary |
| Allstate agent locator page | https://agents.allstate.com/chad-kish-easley-sc.html | Ask the Allstate field office to confirm the page's address, phone, lines and photo, and that it links to chadkishagency.com if Allstate allows that | 403 to curl. **Not verified** |
| experience.com | https://www.experience.com/reviews/chad-7312150 | Make sure the profile shows 114 NW Main St and a link to the site. It already ranks for "Allstate agent Easley SC" | Rating verified (4.46/151) |

### Tier B — local authority mentions
| Target | URL | How to earn the mention (no paid reviews, no incentives) |
|---|---|---|
| Greater Easley Chamber of Commerce | https://www.easleychamber.org/ (directory: https://web.easleychamber.org/Insurance) | Join, or confirm existing membership, and get a directory listing with the correct NAP and a website link. Competitors Meg Boyles and Acentria Insurance are listed (search summary). Whether Chad is listed: **Not verified** (the directory didn't load for the fetcher), so check by hand. The chamber also runs a Powdersville Business Council and a news feed (https://web.easleychamber.org/news?RSS=True) that member news can go into |
| Pickens County Chamber of Commerce | https://pickenschamber.com/ | Membership listing; covers the Pickens/Keowee side |
| Anderson-area chamber | — | Not found this cycle. Search by hand |
| The Easley Progress / Sentinel-Progress | https://www.theeasleyprogress.com/ | Pitch useful local stories, not ads: the 2025 golf cart law change (§ 56-2-90, once Allstate confirms the product), winter frozen-pipe tips (Clemson HGIC), boat-season prep. Note that the Crosby Agency cites an Easley Progress readers' vote (research.md), so this paper already confers local credibility |
| Patch, Easley | https://patch.com/south-carolina/easley | Community events and announcements |
| Your Pickens County | https://www.yourpickenscounty.com/ | Local business and event mentions |
| Greenville Journal | https://greenvillejournal.com/ | Expert-source pitches on the Upstate home-insurance cost story (ClaimsPages/ICE data). **[COMPLIANCE]**: Allstate likely controls media statements, so ask first |
| Upcountry SC | https://upcountrysc.com/ | Business listing (tourism region directory where the Pickens chamber is listed) |
| Lake Hartwell Guide | https://lakehartwellguide.com/ | A boat-season or winterizing tip, once boat coverage is confirmed |

### Tier C — directories and platforms that feed AI search
| Target | URL | Note |
|---|---|---|
| Bing Places | https://www.bingplaces.com/ (200, 2026-11-25) | Bing's local data is widely reported to feed Copilot and ChatGPT search (not verified this cycle). Import from GBP once the GBP phone is fixed |
| Apple Business Connect | https://businessconnect.apple.com/ (200, 2026-11-25) | Apple Maps / Siri listings |
| Listings already correct (keep consistent) | https://ezlocal.com/sc/easley/insurance-agency/092904956 , https://www.findglocal.com/US/Easley/218704394950574/Chad-Kish:-Allstate-Insurance , https://easley-sc.south-carolina-bd.com/allstate-insurance-agent-chad-kish.html/ | Correct per research.md snippets |
| Reddit (local Upstate subreddits) | — | No relevant thread surfaced in today's search, and no subreddit was verified. Search by hand monthly. If Chad answers a question, he discloses he is an Allstate agent, gives a genuinely helpful answer, and does not post links unless asked. Never use sockpuppets |
| Realtor / homebuilder / marina partners | — | The owner lists real partners (Easley realtors, Powdersville builders, Hartwell/Keowee marinas). Ask for a "local resources" mention or a co-written new-homeowner checklist. No referral payments without compliance review (SC rules on rebating/inducements **[COMPLIANCE]**) |

---

## 8. Fixed buyer prompt set (track monthly)

Run each one in ChatGPT (search on), Perplexity, Google (AI Overview / AI Mode), Gemini and Claude. Log for each run: date, engine, whether **Chad Kish is mentioned** (Y/N), whether **chadkishagency.com is cited** (Y/N), which address and phone the answer gave, and the top 3 sources cited. Use a logged-out or incognito browser located in or set to Easley, SC. **Do not change the wording between months.** Prompts 1–8 were run today (section 9).

| # | Prompt | Intent |
|---|---|---|
| 1 | best home and auto insurance agent Easley SC | Core bundle |
| 2 | Allstate agent Easley SC | Brand |
| 3 | golf cart insurance Easley SC | Niche |
| 4 | boat insurance Lake Keowee agent Pickens Easley | Niche/lake |
| 5 | home insurance agent Powdersville SC bundle home and auto | Town + bundle |
| 6 | Chad Kish Allstate Easley reviews | Brand reputation |
| 7 | e-bike insurance South Carolina agent Upstate | Niche |
| 8 | Allstate find an agent Easley SC agents.allstate.com | Brand/locator (exact string run today; keep it) |
| 9 | who is the best insurance agent in Easley South Carolina | Core |
| 10 | local insurance agent near Easley SC that answers the phone | Differentiator |
| 11 | how do I bundle home and car insurance in South Carolina | Informational bundle |
| 12 | do I need insurance for a golf cart in South Carolina | Informational niche |
| 13 | is boat insurance required on Lake Hartwell | Informational niche |
| 14 | does homeowners insurance cover an e-bike in SC | Informational niche |
| 15 | homeowners insurance agent Pickens SC | Town |
| 16 | car insurance agent Anderson SC Allstate | Town + brand |
| 17 | home and auto insurance Piedmont SC local agent | Town |
| 18 | why is home insurance going up in Greenville SC | Informational, local |
| 19 | what is the minimum car insurance in South Carolina | Informational |
| 20 | Allstate vs State Farm agent Easley SC | Comparison |

Success targets for the next 3 months:
- Chad is mentioned with the **correct address** on #2, #6 and #8.
- chadkishagency.com is cited for at least one niche prompt (#3, #4, #7, #12–#14) after those pages go live.

---

## 9. Baseline run, 2026-11-25 (web-results proxy)

**Method and limits:** run through the WebSearch tool (US results). This is a **web-results proxy, not Google AI Overviews, AI Mode, ChatGPT or Perplexity.** The tool returns a result list plus a model-written summary, which is roughly how AI search answers are assembled. "Mentioned in summary" refers to that summary. Results are one run each and can vary.

| # | Prompt | Sites in results | Chad Kish mentioned? | chadkishagency.com? | Notes |
|---|---|---|---|---|---|
| 1 | best home and auto insurance agent Easley SC | statefarm.com (Stan Crosby, Alex Warren, Meg Boyles, Daniel Crosby, Phillip Price, Johnny Harvin, Easley hub), progressiveagent.com (Byars, Poinsett General), bbb.org (3 category pages), agency.nationwide.com (Justin Grant, Rushton), insuredbetter.com (Powdersville Ins) | **No** | No | The summary named the State Farm agents, Byars and Rushton. Crosby's "Easley Progress readers" vote was quoted |
| 2 | Allstate agent Easley SC | experience.com (Chad), bbb.org (Chad profile + categories) | **Yes** | No | **The summary gave 4891 Hwy 153 (closed)** and noted the phone conflict: experience.com 859-3985 vs BBB 671-1117. Also named Stephen Rice and Ray Williams |
| 3 | golf cart insurance Easley SC | progressiveagent.com (Poinsett General, Byars), geico.com, statefarm.com (simple-insights), progressive.com, clemson.edu, firesafe.sc.gov, bbb.org, trustcosc, thehartford.com, insurance.com, kin.com, baldwin.com, higginbotham.com, aii.com, blog.amig.com | No | No | Only the two independents were named as local golf cart sellers. **No local agent page exists for this query: an opening** |
| 4 | boat insurance Lake Keowee agent Pickens Easley | progressiveagent.com (General Insurance Services, Poinsett, Byars), statefarm.com (Turgeon, Boyles, Harvin), bbb.org, 1800insurance.com (Seneca guide), insurancewebsitebuilder.com agency sites, ctlowndes.com | No | No | The summary said "none of the results is specific to Lake Keowee". **Opening for the boat page** |
| 5 | home insurance agent Powdersville SC bundle home and auto | statefarm.com (Harvin, Robson, Warren, Thornal, Ford, Powdersville hub), bbb.org, insuredbetter.com, insurance.com, moneygeek.com, goosehead.com | No ("several Allstate agents… in directories", none named) | No | The summary quoted bundle-discount and price figures from insurance.com/moneygeek. Don't echo them **[COMPLIANCE]** |
| 6 | Chad Kish Allstate Easley reviews | experience.com, prod.bbb.org, app.idealtraits.com (job posts ×4), monster.com, consumeraffairs.com, trustpilot.com (Allstate corporate) | Yes | No | The summary cited 4.46/151 (experience.com) and BBB "A+, not accredited, 12 years". It surfaced a 2018 ConsumerAffairs review about an unnamed "Chad" (not confirmed to be him). Job posts outrank the agency's own site |
| 7 | e-bike insurance South Carolina agent Upstate | velosurance.com, bannisterandwyatt.com, progressiveagent.com (Upstate Insurance Consultants, Upstate's Choice), statefarm.com (Borklund, Robson, Harvin, Ables, Satterfield), dairylandinsurance.com, progressive.com, nationwide.com, an insurancewebsitebuilder blog, sites.google.com, a netlify.app site | No | No | The summary found **no Upstate agent that explicitly sells e-bike coverage. Opening** |
| 8 | Allstate find an agent Easley SC agents.allstate.com | experience.com, bbb.org (several category pages, Chad profile) | Yes | No | **The summary placed Chad at 1738 E Main St** (a State Farm address per research.md), citing BBB |

**What the baseline shows:**
- The agency's own site was cited in **0 of 8** queries. Third-party profiles carry the brand, and two of the three answers that mentioned Chad gave a wrong address.
- Fixes #1 (page weight), #2 (claims) and #3 (NAP cleanup) come first for that reason.
- Golf cart, boat (Keowee) and e-bike queries returned no local agent with a dedicated page. That supports services.md's page priorities once Allstate confirms the products.

Sources for section 9: the search result URLs listed in the table, retrieved 2026-11-25 via WebSearch.

---

## 10. Human to-do (in order)
1. Web person: move the base64 images out (section 2) and confirm the page is under 100 KB. Redeploy the whole `site/updated` folder via Netlify Drop (project elegant-cat-c63545).
2. Owner: answer the CONFIRM items in section 3 (carriers, years, licence numbers, PIA, real testimonials with permission). Send the replacement copy to Allstate compliance.
3. Owner: tier A listing fixes (Nextdoor first, then BBB, Yelp, Yellow Pages, D&B, the second Facebook page). Ask the Allstate field office to check the agents.allstate.com page.
4. Compliance: privacy policy. Until it's published, remove the dead footer links.
5. Web: add robots.txt and sitemap.xml (section 5), the homepage FAQ block + FAQPage schema (section 4), `dateModified`, and the byline.
6. Analyst: run the 20 prompts in the real engines in the first week of each month and log them to `outputs/<date>/aeo-tracking.md`. Compare against section 9.
