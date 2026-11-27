# Google AI Mode Optimization (cycle 2026-11-25)

Agent: ai-mode. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley, SC 29640, (864) 859-3985.
Builds on `aeo.md`, `services.md` and `gbp-category.md` (same date). It does not repeat their findings. References are written as "aeo §2" and so on.

**Status: RECOMMENDATIONS ONLY.** Nothing goes live without owner approval and Allstate/compliance review. Golf cart and e-bike items stay gated on Allstate confirmation (services.md §2.2, §2.4).

**Prerequisite.** None of the AI Mode work below pays off until aeo §2 is done: move the ~921 KB base64 hero image out of the HTML. Today the Services heading sits at byte ~1,069,079 and the About section at byte ~1,099,022, so a fetcher that truncates sees only the hero. AI Mode builds each answer from many retrieved passages. A page whose passages can't be retrieved adds nothing to the cluster. Treat aeo §2 as step 0.

**Not verified (general):** how AI Mode picks its sources. Treat any published "overlap with top 10" or "sources per answer" figures as rough industry estimates. None were used here.

---

## Prioritized list

| # | Priority | Action | Why it's AI Mode-specific |
|---|---|---|---|
| 1 | P0 | Build the cluster as **hub + spokes with cross-links between sibling spokes** (map below), not as standalone pages | AI Mode splits one question into sub-questions and answers each one. A cluster that answers the sub-questions gives it several passages to cite from one domain |
| 2 | P0 | Make the GBP Services and Products lists mirror the cluster's names and link each to its page (gbp-category §3d) | For local queries AI Mode shows Google's own Maps/Business Profile data. Matching names tie the listing entity to the site entity |
| 3 | P1 | Add two brand-owned follow-up pages: **About Chad Kish / the office** and **Claims help** | These answer the questions people ask after "who's a good agent?" ("Is he really Allstate?", "Where is the office?", "What happens when I file a claim?"). Today third-party sites answer them, with wrong addresses (aeo §9) |
| 4 | P1 | Add a **"Next questions" block** to each spoke: 3–4 links phrased as the buyer's next question | It gives AI Mode, and the reader, a brand-owned answer for each follow-up |
| 5 | P1 | Start a **weekly AI Mode vs AI Overview log** (procedure + template below) | Search Console can't separate the two surfaces (see Measurement) |
| 6 | P2 | Keep the GBP "live" signals current: hours, holiday hours, photos, review replies (gbp-category §4 #1, #12) | AI Mode local answers can reflect open/closed status and recent activity. **Not verified** how much weight each signal carries |

---

## 1. Topic neighborhoods (cluster map)

Hub = the homepage after aeo §2 and services.md §1. Slugs are from services.md §2. **Bold** = the anchor text to use for in-content links.

| Cluster | Page (hub/spoke) | Sub-questions it must answer (H2/H3) | Links out to (siblings) |
|---|---|---|---|
| **Bundle (core)** | `/home-and-auto-insurance-easley-sc/` | Is it cheaper to bundle? One deductible or two? Must both switch at once? What to bring | **homeowners insurance in Easley**, **Easley auto insurance**, **add your boat** |
| Home | `/home-insurance-easley-sc/` | Hail/wind in the Upstate; roof age; flood excluded; how much coverage | **bundle with your car**, **boat on a lake-home dock**, **e-bike stored in your garage*** |
| Auto | `/auto-insurance-easley-sc/` | SC 25/50/25 + UM; is UIM required; teen drivers; does auto cover a golf cart/e-bike* | **bundle with your home**, **golf cart coverage***, **e-bike coverage*** |
| Golf cart* | `/golf-cart-insurance-sc/` | § 56-2-90 permit/insurance; 4-mile/35 mph; night driving; does homeowners cover it | **does your home policy cover it** (home page), **add it to your bundle** |
| Boat | `/boat-insurance-lake-hartwell-keowee/` | Required in SC? Marina/lender rules; PWC; trailer; Hartwell vs Keowee sections | **lake-home homeowners coverage**, **bundle** |
| E-bike* | `/e-bike-insurance-sc/` | Bicycle vs moped under § 56-1-10; is insurance required; does home/renters/auto cover it | **homeowners**, **auto**, **bundle** |
| Brand (new) | `/about-chad-kish/` and `/claims-help/` (§2) | Who, where, licences, Allstate relationship, what happens after a claim | Linked from every page footer and the hub |

*After Allstate confirms the product (services.md).

Rules:
- Every spoke links to the hub and the bundle page, plus at least two siblings, **inside the body text** (not only the footer).
- Each sub-question gets its own H2/H3 with a 40–60 word self-contained answer (format rules in aeo §4). One page per cluster; don't spin off thin pages per sub-question.
- Put the same 6 towns and the Easley address on every spoke (services.md shared rules), so each passage stands on its own when lifted.
- Add every page to `sitemap.xml` with `<lastmod>` (aeo §5).

## 2. Brand-owned follow-up pages (new; not in services.md)

**A. `/about-chad-kish/`** (entity page). Title: `About Chad Kish | Allstate Agent in Easley, SC`. Contents:
- Chad's photo.
- A plain statement: "Chad Kish is a licensed insurance agent and local Allstate agency owner at 114 NW Main St, Easley, SC 29640."
- Licence numbers (CONFIRM; aeo §3) and the states licensed (SC, GA, NC).
- Founding year: one value only (13 vs 15+ conflict, aeo §3; CONFIRM).
- Hours (CONFIRM).
- A short "The Highway 153 office has closed; we are only at 114 NW Main St" line.
- Links to the GBP, the Allstate agent page and experience.com.
- A `Person` schema node (aeo §6).
- Why: it answers "Is Chad Kish legit / where is he?", the follow-up AI Mode got wrong in aeo §9 #2 and #8.

**B. `/claims-help/`** (post-purchase follow-up). Covers how to report a claim with Allstate (link to Allstate's official claims page; owner supplies the URL), what the local office can help with, what to have ready, and the office phone. **[COMPLIANCE]**: Allstate likely controls claims wording, so get it approved and promise nothing about claim outcomes or speed. Why: "Who do I call after hail damage?" is a natural AI Mode follow-up to home/auto queries, and no local competitor page answering it was observed (**Not verified**; check during the first weekly run).

**"Next questions" block** (on every spoke, above the CTA). Example for the boat page:
> **Next questions:** Does my homeowners policy cover my dock? → home page · Can I bundle my boat with home and auto? → bundle page · Who is Chad Kish? → about page

## 3. GBP completeness for local AI Mode answers

The gbp-category §4 checklist is the work. These are the AI Mode-relevant points on top of it:
- **Same names everywhere.** GBP service names = H1 topics = schema `serviceType` (e.g. "Home and auto bundle", "Boat insurance"). Product card buttons go to the spoke URLs once live. Until then, use the UTM'd `#services` link (gbp-category §3d).
- **Description answers the entity questions** (Allstate agent, office address, towns, lines). Use the gbp-category §3c draft. Google's "Ask" feature on Maps draws on the profile (gbp-category §3, Q&A row).
- **Reviews:** ask every customer for an honest Google review, through the same neutral ask for all. **Never script wording, gate, or incentivise.** Reply to every review. Review text that naturally mentions a line or town is something customers choose to write, not something to request.
- **Freshness:** confirmed hours plus holiday hours (Thanksgiving is 2026-11-26), and 1–2 real photos a month.
- **Clean duplicates:** the wrong Hwy 153 and 1738 E Main St data (aeo §7 tier A) can be pulled into Google's local answers. Finish tier A before judging AI Mode results.

## 4. Measurement: AI Mode tracked separately from AI Overviews

**Why manual:** Search Console counts AI Mode inside the "Web" totals and can't filter it out (https://www.seroundtable.com/google-search-console-counting-ai-mode-39599.html ; https://searchengineland.com/google-ai-mode-traffic-data-search-console-457076, checked 2026-11-25). The newer Generative AI performance report shows **impressions only**, and it groups AI Overviews and AI Mode together ("generative AI features on Search, such as AI Overviews and AI Mode"). Google says it reached all sites as of 2026-08-31 (https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports, checked 2026-11-25). Record its weekly impressions as a combined line. Use the manual check below to split the two surfaces.

**Weekly prompt subset** (from the aeo §8 set, wording unchanged): #1, #2, #3, #4, #6, #11, #12, #15. The full 20 stay monthly (aeo §10 #6).

**Procedure (about 30 min, same day each week, e.g. Monday morning):**
1. Use a Chrome incognito window, signed out, on a device physically in Easley, or note the location shown at the bottom of the results page. Use the same device each week.
2. **AI Overview:** search the prompt on google.com. Record whether an AI Overview appears and what it says.
3. **AI Mode:** open the AI Mode tab for the same query (the tab sits above the results; its URL has shown `udm=50`, **Not verified as stable**). Record the answer.
4. In AI Mode only, ask **one fixed follow-up**: "Which of these agents is in downtown Easley and what's their phone number?" Record the answer. (AI Mode is conversational; AI Overviews are not.)
5. Expand the source list in each answer. Record the sources. Screenshot both answers to `outputs/<date>/ai-mode-shots/` named `<prompt#>-<AIO|AIM>.png`.
6. Append the rows to `outputs/ai-mode-log.md`, one running file.

**Log template** (one row per prompt per surface):

| Date | Prompt # | Surface (AIO/AIM/AIM-followup) | Shown? (Y/N) | Chad named? | chadkishagency.com cited? (URL) | GBP/Maps card shown? | Address given | Phone given | Sources (count) | Top 3 sources | Competitors named | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | 2 | AIM | | | | | | | | | | |

**What to watch** (monthly summary in the analytics output):
- Count of AIM rows with Chad named and the **correct** address. That's the target for prompts #2 and #6.
- First AIM citation of any spoke URL after it goes live.
- Weeks where AIO and AIM disagree, which shows that AI Mode is pulling different sources.
- Citations change often, so judge on 4-week rolling counts, not single runs.

## Human to-do
1. Web: aeo §2 first. Then build the spokes with the cross-links in §1 and the "Next questions" blocks.
2. Owner: supply the about-page facts (licences, year, hours, photo) and Allstate's claims URL. Send both pages to compliance.
3. Owner: GBP names and links per §3, after the gbp-category steps.
4. Analyst: first weekly log run on Mon 2026-11-30, in `outputs/ai-mode-log.md`.
