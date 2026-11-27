# Deep Search Readiness (cycle 2026-11-25)

Agent: deep-search. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley, SC 29640, (864) 859-3985.
Inputs: `config/business.md`, `fan-out.md`, `services.md`, `aeo.md` §7. **RECOMMENDATIONS ONLY.** Every item needs owner approval and Allstate compliance review before it goes live. **[COMPLIANCE]** marks licensing/carrier review; **Not verified** means a human has to check it.

**Scope.** Every facet below is something fan-out.md and services.md do **not** already cover. I don't repeat the basics already planned there: the 25/50/25 auto minimum, § 56-2-90 golf-cart rules, SCDNR registration, the S.26/H.3846/H.3771 bills, SC e-bike definitions, the ICE/ClaimsPages rate story, or the bundle FAQs.

**Status today.** None of these facets has an extractable passage on the live page. The visible text never says "Allstate", "golf cart" or "e-bike". So "Have it?" in the tables means "is it in a planned page?", and the answer is no for every row.

**Caveat on sources.** Deep-research tools run dozens of searches, and the sources they cite vary a lot from one run to the next. Write each passage so it stands alone and links the primary source. Don't optimise for one citation set.

All sources were checked 2026-11-25. "Fetched" means I read the page. "Search summary" means I only saw a search result, so open the page before you cite it.

---

## Q1. "Why is home insurance going up in the Upstate, and what do hail and wind mean for my Pickens County home?"

| Facet a full report needs | Where it goes | Source (checked 2026-11-25) |
|---|---|---|
| **Local storm history, not just national hail data.** Helene (Sept 25–27, 2024) is the event Upstate readers remember. Anderson Regional Airport recorded a peak gust of 72 mph, and the Jocassee gauge logged 18.21 in. of rain over two days (that station stopped reporting partway, so the total is incomplete). Use it to explain tree-fall and wind claims inland. | `/home-insurance-easley-sc/` §3 "Upstate risks" (new paragraph) | NWS GSP Helene report: https://www.weather.gov/media/gsp/TropicalEventSummary/PSHGSP_2024AL09_Helene_Summary.pdf (search summary); SC State Climatology Office weekly summary: https://dnr.sc.gov/climate/sco/ClimateData/weekly/wk092924.php (search summary). Confirm the figures in the PDF before publishing |
| **County-level hail and wind events** the reader can check for Pickens, Anderson and Greenville counties | Same section: one sentence plus a link ("look up storms in your county") | NOAA NCEI Storm Events Database: https://www.ncei.noaa.gov/stormevents/ (page title loaded; search features not inspected). Triple-I hail facts https://www.iii.org/fact-statistic/facts-statistics-hail (fetched): 2025 data, **no SC figures**, so use it only for national context |
| **Your insurer must tell you about wind-mitigation discounts and any separate wind/hail deductible.** § 38-75-755 has insurers notify residential policyholders of the "availability and the range" of windstorm-mitigation discounts, and disclose "whether a separate deductible is required for hurricane, wind, or named storm damage". No coastal limit appears in the text. | Home page, new FAQ: "Does my policy have a separate wind/hail deductible?" Answer: "SC requires your insurer to disclose it; we'll show you where it is on your declarations page." **[COMPLIANCE]** | S.C. Code § 38-75-755: https://www.scstatehouse.gov/code/t38c075.php (fetched; I read the first 100k of 127k characters) |
| **The SC Safe Home grant is coastal-only.** Upstate homeowners are not eligible. AI answers often suggest it as a fix anyway, so say it plainly. | Home page FAQ "What can I do if my premium went up?" (fan-out §3A). Add one line: "SC Safe Home grants are limited to coastal counties; ask about mitigation credits instead." | SC DOI Safe Home: https://doi.sc.gov/605/SC-Safe-Home/Grant (fetched: "Reside in a designated South Carolina coastal county"; not accepting applications now) |
| **State tools a reader can use themselves:** the SC DOI price comparison tool (sample rates shown with and without wind/hail; insurer estimates, not quotes), mitigation-credit info, the fortification income-tax credit, and filing a complaint | Home page "Helpful SC resources" box, links only | SC DOI homeowners: https://doi.sc.gov/592/Homeowners-Insurance (fetched); price tool: https://online.doi.sc.gov/Eng/Public/HelpInsure/HelpInsure.aspx (search summary). Tax-credit details: **Not verified** |
| **Does my credit affect my home rate in SC?** | Leave it out for now | **Not verified.** The current status of SC credit-score rules (2025 Bill 215; § 38-73-740) is unclear. Recheck at scstatehouse.gov |

**Third-party mentions that would help:**
- A Greenville Journal or Easley Progress piece that cites Chad on "what Helene taught Upstate homeowners about wind and tree claims" (aeo.md Tier B). **[COMPLIANCE: Allstate media approval]**
- A Clemson Extension / HGIC storm-prep resource link, as a resource listing only, never a paid one.

## Q2. "How do I insure a boat (and dock) on Lake Hartwell or Lake Keowee?"

| Facet | Where it goes | Source |
|---|---|---|
| **Boater education, which comes up with underwriting and teen operators.** Boaters born after July 1, 2007 must pass an approved course before operating a boat, PWC or specialty propcraft with 10 hp or more (effective 08/18/2023). Renters can use a 30-day rental safety certificate instead. | Boat page FAQ "Do I need a boater education card on Lake Hartwell?" (fan-out §3A left this **Not verified**; this sources it) | SCDNR: https://dnr.sc.gov/education/boated.html (fetched). The page **says nothing about Georgia reciprocity**. Hartwell's GA side: **Not verified**; call SCDNR 1-800-277-4301 or check Georgia DNR |
| **Who controls docks: USACE on Hartwell, Duke Energy on Keowee.** Hartwell docks need a USACE Shoreline Use Permit (Hartwell Project Office, 888-893-0678). Keowee docks need a Duke Energy lake-use permit under the Keowee-Toxaway Shoreline Management Plan. | Boat page §4 (Hartwell) and §5 (Keowee), one factual sentence each, plus "ask us how your dock is covered" **[COMPLIANCE]** | USACE: archived Hartwell shoreline pages and a 2017 USACE slide deck (search summary; **current** Savannah District page not found, so fetch it by hand). Duke: https://duke-energy.com/community/lakes/services/kt-shoreline-management-plan and https://duke-energy.com/community/lakes/services/permits-shoreline-activities (search summary) |
| **Do dock permits require liability insurance?** | Leave it out until verified | **Not verified** for both lakes. Read the Hartwell Shoreline Management Plan and the Duke lake-use application before saying anything |
| **Teen and young-adult operators on the family policy** (ties the education rule to the quote checklist) | Boat §7 "How to get a quote": add "operators' birth dates and boater-education cards" | Same SCDNR page |

**Third-party mentions:**
- Lake Hartwell Guide (aeo.md Tier B): a season-opener piece on "boater education + insurance checklist".
- Listings or resource mentions from Hartwell/Keowee marinas the owner actually works with **(CONFIRM)**.
- Lake Keowee community or HOA newsletters (owner to name them; **Not verified**).

## Q3. "What insurance does SC require for a golf cart vs. a street-legal LSV after the 2025/2026 law changes?" (CONFIRM WITH ALLSTATE)

| Facet | Where it goes | Source |
|---|---|---|
| **The golf cart vs LSV insurance split.** An LSV must be registered and licensed like a passenger vehicle and "is subject to the same insurance requirements applicable to other motor vehicles". Retrofitted carts don't qualify as LSVs. | Golf-cart page §3: expand it into a 2-row comparison table (permit decal vs plate; proof of liability vs full auto requirements) **[COMPLIANCE]** | S.C. Code § 56-2-120(C): https://www.scstatehouse.gov/code/t56c002.php (fetched) |
| **What "liability insurance in conformance with § 38-77-140" means.** That section sets 25/50/25. But § 38-77-30(5.5) excludes golf carts from "individual private passenger automobile", so how the minimum applies to a cart is a legal question. | Keep it out of copy (services.md already flags this). Send both sections to compliance | § 56-2-90(B)(2), same URL; § 38-77-140(A) and § 38-77-30: https://www.scstatehouse.gov/code/t38c077.php (fetched) |
| **Local ordinances in Easley, Pickens and Anderson counties** | Golf-cart §4 | Still **Not verified**. Check Municode or call the clerks (unchanged from services.md) |

**Third-party mentions:**
- An Easley Progress / Your Pickens County explainer quoting Chad on "golf cart or LSV: what the 2025 law means for you" (aeo.md Tier B), once Allstate confirms the product.
- A city or county page that links to an approved explainer: unlikely, so don't count on it.

## Q4. "Should I bundle home and auto in South Carolina, and how do I compare fairly?"

| Facet | Where it goes | Source |
|---|---|---|
| **How to compare fairly:** quote the same coverages bundled and unbundled, then compare total premium and both deductibles. The bundle discount varies by carrier and location. | Bundle §3: one "how to compare" sentence. It already fits "we'll quote both ways" **[COMPLIANCE: no figures]** | Experian: https://www.experian.com/blogs/ask-experian/should-you-bundle-your-home-and-auto-insurance (search summary) |
| **The counterpoint a balanced report will include:** a consumer group warns that a bundle can hide a weak home price. Answer it honestly ("we show the home and auto premiums separately") rather than ignore it. | Bundle FAQ "Does bundling mean I can't shop around later?" (fan-out §3A) | United Policyholders: https://uphelp.org/to-bundle-or-not-to-bundle-insurance-a-few-things-to-consider/ (search summary) |
| **Neutral state benchmark:** the SC DOI price comparison tool (sample rates; auto samples exclude collision and comprehensive) | Bundle §6, one link | https://online.doi.sc.gov/Eng/Public/HelpInsure/HelpInsure.aspx (search summary) |
| **Checking that the agent is licensed** | Already planned (aeo.md §3/§6). No new copy, just point the licence line at the SC DOI lookup | (aeo.md) |
| **NAIC consumer guide** to home insurance, as a neutral explainer link | Home and bundle pages, a "Learn more" link | NAIC: https://content.naic.org/sites/default/files/publication-hoi-pp-consumer-homeowners.pdf (search summary; contents not reviewed) |

**Third-party mentions:**
- Keep the experience.com profile accurate (already in aeo.md Tier A). Deep-research reports on "which local agent" lean on review platforms.
- Easley Chamber directory listing (Tier B).
- A realtor or homebuilder "new-homeowner checklist" that names the agency as a local resource. No referral payments without a compliance review.

---

## Build order and human checks
1. Add the Q1 rows to the home page draft: § 38-75-755, the Safe Home "coastal only" line, and Helene **after** checking the NWS PDF. These are the most citable new facts, and every one comes from a primary source.
2. Add the Q2 boater-education FAQ (SCDNR, fetched) and the one-line dock-authority sentences. Then fetch the current USACE Hartwell shoreline page and the Duke KT SMP application by hand.
3. Add the Q3 LSV comparison after Allstate confirms golf cart coverage. Compliance decides how § 38-77-140 applies to golf carts.
4. Still **Not verified**: SC credit-score rules; GA-side boater rules on Hartwell; dock-permit insurance terms; local golf cart ordinances; SC fortification tax-credit details.
