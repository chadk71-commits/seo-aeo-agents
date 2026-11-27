# Query Fan-Out Map (cycle 2026-11-25)

Agent: fan-out. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley, SC 29640, (864) 859-3985.
Inputs: `config/business.md`, `outputs/2026-11-25/research.md`, `aeo.md` (20-prompt set, §8), `services.md` (planned pages), and the live page.

**Status: RECOMMENDATIONS ONLY.** Nothing goes live without owner approval and Allstate marketing/compliance review. **[COMPLIANCE]** means it needs a licensing review. **(CONFIRM)** means the owner has to answer.

---

## 0. Method, limits and grading rules

**What was checked**
- I curled the live page, https://chadkishagency.com/, on 2026-11-25. It is 1,413,473 bytes.
- I compared it with `site/updated/index.html`. The visible text is the same. The only difference is the `<form>` tag, which Netlify rewrites when it processes forms.
- I stripped the base64 images, extracted the body text and grepped it. The section anchors on the page are `#home` (hero), `#services`, `#why-us`, `#testimonials`, `#quote`, `#about` and `#contact`. There is no `#faq`. The footer has no id.

**The sub-question lists are inferred, not observed.** This toolset cannot see Google AI Mode, AI Overviews or "People also ask", so these are **Not verified**.
- I built each list from the fan-out types in the agent brief: equivalents, specifics, comparisons, follow-ups, proof and freshness.
- I shaped them using the topics that real results surfaced in aeo.md §9 and research.md §3.
- **Hand check:** run each query in Chrome incognito with the location set to Easley, SC. Record:
  - the "People also ask" questions (expand 4–6 of them),
  - the AI Overview or AI Mode follow-up chips and the sources it cites,
  - Google's "Things to know" if it appears.
- Then add any sub-question this file is missing.

**Grading rules, applied to every row**
- **Grading is on visible body text only.** JSON-LD does not count as Owned. Text that exists only in schema is marked **Missing (schema-only)**.
  - The word "Allstate" does not appear anywhere in the visible body. Neither do "golf", "e-bike" or "deductible". All of them appear only in the JSON-LD.
- **Owned** means a self-contained, accurate answer exists in visible text.
- **Partial** means it is mentioned only thinly, or the text is inaccurate or unsourced. Inaccurate items are tagged "inaccurate, see services.md 0a".
- **Missing** means there is nothing in the visible text.
- **Caveat:** AI fetchers that truncate long pages never see anything after the hero. The 921 KB hero image sits between the hero and `#services` (aeo.md §0, §2). So even an "Owned" item below `#home` is effectively invisible to those fetchers until the images are moved out of the HTML.

**What is actually Owned on the live page today:**
- phone, address and hours (`#contact`, footer)
- "Response within 1 business day" (`#home`, `#quote`)
- "No obligation" (`#home`)
- a bare "Licensed in SC, GA & NC" (`#home`, `#about`)
- "You work directly with Chad – not a call center" (`#why-us`)

Almost everything else is Partial or Missing.

**What "Planned" means.** "Planned: <slug> §x / FAQ n" points to a specific section or FAQ in services.md. "Planned: homepage §1" is a homepage fix in services.md §1. "aeo.md §4 FAQ n" is one of the five homepage FAQs aeo.md already drafted; these are not proposed again here. **NEW** means nothing in services.md or aeo.md covers it.

---

## 1. Target queries (picked from aeo.md §8, used word for word)

| # (aeo.md) | Query | Why picked |
|---|---|---|
| 1 | best home and auto insurance agent Easley SC | Core bundle query; primary keyword and ideal customer |
| 2 | Allstate agent Easley SC | Brand query. AI answers here gave the wrong address (aeo.md §9) |
| 11 | how do I bundle home and car insurance in South Carolina | Informational bundle question; feeds the bundle page |
| 12 | do I need insurance for a golf cart in South Carolina | Niche with no local competitor page (research.md §3) |
| 13 | is boat insurance required on Lake Hartwell | Niche/lake with no local agency page (research.md §3) |
| 14 | does homeowners insurance cover an e-bike in SC | Niche with no Upstate agency page (research.md §3) |
| 18 | why is home insurance going up in Greenville SC | Local freshness hook (ClaimsPages/ICE, Q2 2026) |
| 19 | what is the minimum car insurance in South Carolina | High-volume informational question that feeds the auto page |
| 20 | Allstate vs State Farm agent Easley SC | Comparison; State Farm dominates every town (research.md §1). Covered in §2.8 |

---

## 2. Fan-out by query

### 2.1 "best home and auto insurance agent Easley SC" (#1)

| Type | Likely sub-question | Live page status (anchor) | Coverage |
|---|---|---|---|
| Equivalent | Which local insurance agents in Easley write both home and auto? | **Partial** (`#services`): separate Auto and Homeowners cards. No bundle card, and no "Easley" in the hero. Easley appears only in `#about` (inside the wrong town list) and in the `#contact` address | Planned: homepage §1 (H1, hero, bundle card) |
| Equivalent | Insurance agency near me in Easley / downtown Easley | **Partial** (`#contact`): the address is there, but there is no "Where we serve" text | Planned: homepage §1 "Where we serve" block |
| Specific | What towns near Easley does the agent serve? | **Partial, inaccurate** (`#about`): "Serving Spartanburg, Anderson, Easley, Simpsonville". See services.md 0a | Planned: homepage §1 (About line + "Where we serve"); aeo.md §4 FAQ 4 |
| Specific | Is the agent licensed in SC? Can I check the licence? | **Partial** (`#home`, `#about`): "Licensed in SC, GA & NC", but the licence numbers are `#XXXXXXXX` | Planned: aeo.md §3 and §6 (real numbers + SC DOI lookup) (CONFIRM numbers) |
| Specific | What are the office hours? Can I walk in? | **Owned** (`#contact`): Mon–Fri 8:30–5:30, Sat–Sun by appointment | Keep it. Hours are still (CONFIRM) in services.md §2 |
| Comparison | Local agent vs buying online direct: what's the difference? | **Partial** (`#why-us`): "not a call center", but no comparison | **NEW**, homepage "How we work" section (§3B) |
| Comparison | Captive (Allstate) agent vs independent agent: which should I use? | **Missing**. Worse, the page claims "multiple carriers" / "30+ Carrier Partners" (inaccurate, see services.md 0a) | **NEW** (§3B) **[COMPLIANCE]** |
| Follow-up | Do they help with claims? | **Partial** (`#why-us`, "Fast Claims Support"): generic copy, and the only claim story is a placeholder testimonial | **NEW**, "Filing a claim" section (§3B) |
| Follow-up | Does bundling get a discount? | **Partial, inaccurate** (`#testimonials`): "$600 a year" savings claim | Planned: bundle §3 + FAQ 1 |
| Follow-up | Can they also insure my boat, golf cart or e-bike? | **Partial** (`#services`): "boats" in the Umbrella card only. Golf cart and e-bike: **Missing (schema-only)** | Planned: homepage §1 services grid; bundle §5, FAQ 4 |
| Proof | What do reviews say? What is the rating? | **Partial, inaccurate** (`#why-us` "4.9★"; `#testimonials` placeholder quotes). Verified figure: 4.46 / 151 on experience.com (https://www.experience.com/reviews/chad-7312150, checked 2026-11-25) | Planned: aeo.md §3 (sourced rating, real reviews with permission) |
| Proof | How long has the agency been in business? | **Partial, contradictory**: "15+ Years" (`#home`, `#why-us`, `#about`) vs "since 2013" (footer) | Planned: aeo.md §3 (one number) (CONFIRM year) |
| Proof | Is it BBB-rated? | **Partial, unverified**: "A+ BBB Rating" (`#home` trust bar, `#about`) | Planned: aeo.md §3 (link it once confirmed) |
| Freshness | Who are the top-rated agents in Easley in 2026? | **Missing**: no date anywhere on the page | Planned: aeo.md §6 ("Last reviewed" + `dateModified`) |

### 2.2 "Allstate agent Easley SC" (#2)

| Type | Likely sub-question | Live page status (anchor) | Coverage |
|---|---|---|---|
| Equivalent | Is Chad Kish an Allstate agent? / Is "Chad Kish Agency" the same as "Chad Kish: Allstate Insurance"? | **Missing (schema-only)**: "Allstate" appears nowhere in the visible body | aeo.md §4 FAQ 1; Planned: homepage §1 (name consistency) |
| Specific | Where is the Allstate office in Easley? Address? | **Owned, but not tied to the brand** (`#contact`): 114 NW Main St. The page never says it is an Allstate office | aeo.md §4 FAQ 2 |
| Specific | Is the Hwy 153 office still open? | **Missing**. AI answers repeat the closed address (aeo.md §9) | aeo.md §4 FAQ 2 |
| Specific | What phone number reaches the Easley Allstate agent? | **Owned** (header, `#home`, `#contact`): (864) 859-3985 | Keep it. Fix the third-party listings (aeo.md §7 tier A) |
| Comparison | Which Allstate agents are in Easley? How is this office different? | **Missing**. Research found Stephen Rice and Ray Williams (research.md §2) | **NEW**, "How we work" (§3B). Use only verifiable facts about this office; don't compare named agents **[COMPLIANCE]** |
| Follow-up | Can my local agent help with an existing Allstate policy: changes, ID cards, billing? | **Missing** | **NEW**, "Already an Allstate customer?" FAQ (§3A) **(CONFIRM what the office handles; Not verified)** |
| Follow-up | How do I file an Allstate claim, and does the agent help? | **Partial** (`#why-us`): generic, no Allstate link | **NEW**, "Filing a claim" (§3B). Link the Allstate claims page; that URL was **Not verified** this cycle |
| Follow-up | Does the agent speak Spanish? | **Missing**. Two competitors offer Spanish or other languages (research.md §2) | **NEW** only if true **(CONFIRM)**. Otherwise don't add it |
| Proof | Chad Kish Allstate reviews | **Partial, inaccurate** (`#why-us`, `#testimonials`) | Planned: aeo.md §3 |
| Proof | Is the agent page on allstate.com official? | **Missing**: no visible link to agents.allstate.com (it is only in schema `sameAs`) | **NEW**, a footer/About link to the Allstate agent page once the owner confirms the URL (aeo.md §6 says it is Not verified) |
| Freshness | Is this information current? | **Missing** | Planned: aeo.md §6 |

### 2.3 "how do I bundle home and car insurance in South Carolina" (#11)

| Type | Likely sub-question | Live page status (anchor) | Coverage |
|---|---|---|---|
| Equivalent | What does bundling home and auto mean? | **Missing** | Planned: bundle §1 |
| Specific | Is it cheaper to bundle? How much is the discount? | **Partial, inaccurate** (`#testimonials`, "$600") | Planned: bundle §3, FAQ 1 **[COMPLIANCE: no figures]** |
| Specific | If I bundle, is there one deductible? | **Missing** | Planned: bundle FAQ 3 |
| Specific | What do I need to get a bundle quote? | **Missing**. The `#quote` form exists but lists no documents | Planned: bundle §6 |
| Comparison | Bundling with one carrier vs separate carriers: pros and cons? | **Missing** | Planned: aeo.md §4 comparison table (bundle page) |
| Comparison | Does bundling stop me from shopping around? | **Missing** | **NEW**, bundle FAQ (§3A) **[COMPLIANCE]** |
| Follow-up | Do I have to switch both at the same time? | **Missing** | Planned: bundle FAQ 2 |
| Follow-up | How do I cancel my old policy without a coverage gap? | **Missing** | **NEW**, bundle FAQ (§3A). Advise "don't cancel until the new policy is in force; ask us". No statements about refunds or fees **[COMPLIANCE]** |
| Follow-up | Is the bundle discount kept if I file a claim or drop one policy? | **Missing** | **NEW**, bundle FAQ (§3A) **[COMPLIANCE: Allstate wording; Not verified]** |
| Follow-up | What if one storm damages both my house and my car? | **Missing** | Planned: bundle FAQ 3 |
| Follow-up | Can I add a boat, golf cart or e-bike? | **Partial** (`#services`, boat only) | Planned: bundle §5, FAQ 4 |
| Proof | Who's an SC agent that bundles? | **Partial** (`#quote` dropdown has "Bundle (Multiple Types)") | Planned: homepage §1 (bundle card + first dropdown option) |
| Freshness | Bundling discounts in 2026 | **Missing** | Planned: aeo.md §6 (dated). Never quote percentages |

### 2.4 "do I need insurance for a golf cart in South Carolina" (#12): CONFIRM WITH ALLSTATE BEFORE PUBLISHING

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Equivalent | Is golf cart insurance required in SC? | **Missing (schema-only)** | Planned: golf-cart §1, FAQ 1 |
| Specific | What permit or decal do I need from SCDMV? | **Missing** | Planned: golf-cart legal facts, FAQ 6 |
| Specific | How far, when and on which roads can I drive? | **Missing** | Planned: golf-cart FAQ 3, 4 |
| Specific | Minimum age to drive on SC roads? | **Missing** | Planned: golf-cart FAQ 5 |
| Specific | What liability minimum applies to golf carts? | **Missing** | Planned: golf-cart legal facts, flagged **Not verified** (§ 38-77-140 limits). Leave it out until compliance confirms |
| Comparison | Golf cart vs LSV: what's the difference for insurance? | **Missing** | Planned: golf-cart §3 (§ 56-2-120(A) note) |
| Comparison | Does my homeowners policy or my auto policy cover my cart? | **Missing** | Planned: golf-cart FAQ 2; auto FAQ 5 |
| Follow-up | What does golf cart insurance cover? | **Missing** | Planned: golf-cart §2 |
| Follow-up | Do I need insurance if I only drive on private property or in a gated community / HOA? | **Missing** | **NEW**, golf-cart FAQ (§3A). Statute: gated-community entrance rule in § 56-2-90(D). Whether HOAs require insurance is **Not verified**, so say "check your HOA rules" |
| Follow-up | Are passengers and kids covered / any child seat-belt rule? | **Missing** | Partly planned: golf-cart legal facts (§ 56-2-90(E)). **NEW**, FAQ wording (§3A) |
| Follow-up | Does it cover theft of a cart stored in a garage or shed? | **Missing** | Planned: golf-cart §2 (comprehensive), "may include" |
| Follow-up | How much does golf cart insurance cost? | **Missing** | **NEW**, FAQ answered without numbers: "depends on the cart, its use and your record; call for a quote" **[COMPLIANCE]** |
| Proof | Can a local Easley agent write it? | **Missing** | Planned: golf-cart opening (CONFIRM with Allstate) |
| Freshness | What changed in SC golf cart law in 2025/2026? | **Missing** | Planned: golf-cart "Law history" (2025 Act 64; 2026 Act 164) |
| Local | Does Easley/Pickens allow night driving by ordinance? | **Missing** | Planned: golf-cart §4, ordinance status **Not verified** |

### 2.5 "is boat insurance required on Lake Hartwell" (#13)

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Equivalent | Is boat insurance required in SC? | **Missing** (`#services` mentions "boats" in the Umbrella card only) | Planned: boat §1, FAQ 1 |
| Specific | Do Hartwell marinas require insurance for a slip? | **Missing** | Planned: boat FAQ 4 |
| Specific | Will my lender require coverage? | **Missing** | Planned: boat legal facts ("may") |
| Specific | Is a pending law changing this (S.26, H.3846, H.3771)? | **Missing** | Planned: boat legal facts. Final status **Not verified**; recheck scstatehouse.gov |
| Comparison | Does my homeowners policy cover my boat? | **Missing** | Planned: boat §3, FAQ 2 |
| Comparison | Is Lake Hartwell (Corps of Engineers) different from Lake Keowee? | **Missing** | Planned: boat §4–5 (owner-supplied local facts; USACE facts to verify) |
| Follow-up | Is my dock or boathouse covered by home or boat insurance? | **Missing** | Planned: boat §5 **[COMPLIANCE]** |
| Follow-up | Are a jet ski / PWC and my trailer covered? | **Missing** | Planned: boat FAQ 3, 5 (PWC CONFIRM) |
| Follow-up | Am I covered during winter storage or off-season layup? | **Missing** | **NEW**, boat FAQ (§3A) **[COMPLIANCE: Allstate policy terms; Not verified]** |
| Follow-up | Do I need a boater education card to operate on Hartwell? | **Missing** | **NEW**, boat FAQ (§3A), only after sourcing SCDNR boater-education rules. **Not verified** this cycle; fetch dnr.sc.gov before writing. (Hartwell borders GA, so GA rules may also apply on the GA side; **Not verified**) |
| Follow-up | Does a boating safety course lower my premium? | **Missing** | **NEW**, boat FAQ (§3A), only if Allstate confirms such a discount **[COMPLIANCE; Not verified]** |
| Proof | Is there a local agent for Hartwell boat owners? | **Missing** | Planned: boat opening + §4 |
| Freshness | 2026 SC boat insurance rules | **Missing** | Planned: boat legal facts + "Last reviewed" date (aeo.md §6) |

### 2.6 "does homeowners insurance cover an e-bike in SC" (#14): CONFIRM WITH ALLSTATE BEFORE PUBLISHING

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Equivalent | Is my e-bike covered by home or renters insurance? | **Missing (schema-only)** | Planned: e-bike §3, FAQ 4 |
| Specific | Is an e-bike a bicycle or a moped in SC? | **Missing** | Planned: e-bike §1, FAQ 2 |
| Specific | Does SC use Class 1/2/3? | **Missing** | Planned: e-bike FAQ 3 |
| Specific | Is e-bike insurance required in SC? | **Missing** | Planned: e-bike §2, FAQ 1 |
| Comparison | Home policy vs a standalone e-bike policy | **Missing** | Planned: e-bike §3–4 |
| Comparison | Does my auto policy cover an e-bike? | **Missing** | Planned: auto FAQ 5 |
| Follow-up | Am I covered if my e-bike injures someone? | **Missing** | Planned: e-bike FAQ 5 |
| Follow-up | Is theft away from home covered? | **Missing** | Planned: e-bike FAQ 4 |
| Follow-up | If an e-bike battery fire damages my house, does home insurance cover it? | **Missing** | **NEW**, e-bike FAQ (§3A) **[COMPLIANCE: Allstate wording; Not verified]** |
| Follow-up | Can I ride an e-bike on the Doodle Trail or Swamp Rabbit Trail? | **Missing** | Planned: e-bike §5 (rules **Not verified**; check each trail operator first) |
| Follow-up | Are there helmet or age rules for e-bike riders in SC? | **Missing** | **NEW**, e-bike FAQ (§3A), only after sourcing § 56-5-3520 and related sections. **Not verified** |
| Proof | Is there an Upstate agent who insures e-bikes? | **Missing** | Planned: e-bike opening (CONFIRM with Allstate) |
| Freshness | 2026 SC e-bike law | **Missing** | Planned: e-bike legal facts + "Last reviewed" |

### 2.7 "why is home insurance going up in Greenville SC" (#18)

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Equivalent | Why did my homeowners premium go up in the Upstate? | **Missing** | Planned: home FAQ 3 (ClaimsPages/ICE, Q2 2026) |
| Specific | Is it only Greenville, or Easley/Pickens/Anderson too? | **Missing** | **NEW**, home FAQ (§3A). Only cite area-level data that names the area. The ICE data is Greenville metro (https://www.claimspages.com/news/greenville-south-carolina-leads-us-in-homeowners-insurance-rate-increases-20261002/, checked 2026-11-25). Whether the metro definition includes Pickens County is **Not verified** |
| Specific | How do hail and wind deductibles work? | **Missing** | Planned: home §3 |
| Specific | Does roof age affect my premium? | **Missing** | Planned: home FAQ 4 |
| Comparison | Should I shop around, or review with my current agent? | **Missing** | **NEW**, home FAQ (§3A) "What can I do if my premium went up?" Coverage review, deductible choices, bundle eligibility, roof updates, all phrased as "may" **[COMPLIANCE: no savings promises]** |
| Follow-up | Will filing a claim raise my rate? | **Missing** | **NEW**, home FAQ (§3A) **[COMPLIANCE: Allstate wording; Not verified]** |
| Follow-up | Am I under-insured if rebuilding costs went up? | **Partial** (`#services`, Homeowners card: "We'll make sure you're not under-insured") | Planned: home FAQ 5 |
| Follow-up | Is flood covered? | **Missing** | Planned: home §2, FAQ 2 |
| Proof | What's the data source? | **Missing** | Planned: home §3 citation (ClaimsPages/ICE) |
| Freshness | 2026 Upstate rate trend | **Missing** | Planned: home FAQ 3 + annual refresh (aeo.md §6) |

### 2.8 "what is the minimum car insurance in South Carolina" (#19) and "Allstate vs State Farm agent Easley SC" (#20)

**#19**

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Equivalent | SC 25/50/25 explained | **Missing** | Planned: auto §1, FAQ 1; aeo.md §4 FAQ 5 |
| Specific | Is uninsured motorist required? Is underinsured motorist required? | **Missing** | Planned: auto legal facts, FAQ 2 |
| Specific | What is the penalty for driving uninsured in SC? | **Missing** | **NEW**, auto FAQ (§3A). Source it from SC DMV/DOI first; **Not verified** this cycle |
| Specific | Is SC an at-fault state? | **Missing** | **NEW**, auto FAQ (§3A). **Not verified**; source from SC DOI before publishing **[COMPLIANCE]** |
| Comparison | Is the state minimum enough? | **Missing** | Planned: auto opening ("review whether the minimum fits") |
| Follow-up | Do I need an SR-22, and can the agent file one? | **Missing** | **NEW**, only if the agency handles SR-22s **(CONFIRM; Not verified)** |
| Follow-up | Does comprehensive cover hail, trees and deer? | **Missing** | Planned: auto FAQ 3 |
| Follow-up | Adding a teen driver | **Missing** | Planned: auto FAQ 4 |
| Proof | Official source | **Missing** | Planned: SC DOI link (https://www.doi.sc.gov/690/Automobile-Insurance, checked 2026-11-25) |
| Freshness | Have SC minimums changed in 2026? | **Missing** | Planned: "Last reviewed" + January check (aeo.md §6) |

**#20**

| Type | Likely sub-question | Live page status | Coverage |
|---|---|---|---|
| Comparison | Allstate agent vs State Farm agent: what's the difference? | **Missing** | **NEW**, "How we work" (§3B), factual and about this office only. Not a competitor comparison page **[COMPLIANCE: no disparagement; carrier approval]** |
| Comparison | Captive vs independent agent | **Missing**, and contradicted by the "multiple carriers" claims (inaccurate, see services.md 0a) | **NEW** (§3B) **[COMPLIANCE]** |
| Proof | Reviews of Easley Allstate vs State Farm agents | **Partial, inaccurate** (`#why-us` 4.9★) | Planned: aeo.md §3 (sourced rating). Competitor counts are self-reported (research.md §2) and must **not** be published as comparisons |
| Follow-up | Which is cheaper? | **Missing** | Do **not** answer with figures. The "How we work" text can say "we'll quote your home and auto with Allstate so you can compare" **[COMPLIANCE]** |

---

## 3. Consolidated new entries (not already in services.md or aeo.md §4)

These give question wording and placement only. Every factual answer needs a source URL and date before it is written. Items marked **Not verified** need sourcing first. Golf cart and e-bike items still need **CONFIRM WITH ALLSTATE**. No town pages (services.md §3), and no content for unconfirmed lines (life, renters, umbrella, commercial).

### 3A. New FAQ entries on pages already planned

| Destination (services.md) | New FAQ question | Notes |
|---|---|---|
| `/home-and-auto-insurance-easley-sc/` | How do I switch my home and auto to you without a gap in coverage? | "Keep your current policy until the new one starts." No refund or fee statements **[COMPLIANCE]** |
| same | Does bundling mean I can't shop around later? | **[COMPLIANCE]** |
| same | Do I keep the multi-policy discount if I drop one policy or file a claim? | Allstate wording **Not verified** **[COMPLIANCE]** |
| `/golf-cart-insurance-sc/` | Do I need golf cart insurance if I only drive in my neighbourhood, a gated community or on private property? | Cite § 56-2-90(D). HOA rules **Not verified**, so say "check your HOA" |
| same | Do kids riding in my golf cart need seat belts? | § 56-2-90(E) is already in the planned legal facts; this adds it as a visible FAQ |
| same | How much does golf cart insurance cost? | Answer with no numbers **[COMPLIANCE]** |
| `/boat-insurance-lake-hartwell-keowee/` | Is my boat covered while it's in winter storage? | Allstate terms **Not verified** **[COMPLIANCE]** |
| same | Do I need a boater education card on Lake Hartwell? | Source from SCDNR first (GA side may differ), **Not verified** |
| same | Does a boating safety course lower my premium? | Only if Allstate confirms **[COMPLIANCE]** |
| `/e-bike-insurance-sc/` | If my e-bike battery causes a fire, does my home insurance cover it? | **[COMPLIANCE]**, **Not verified** |
| same | Are there helmet or age rules for e-bike riders in SC? | Source § 56-5-3520 and related sections first, **Not verified** |
| `/home-insurance-easley-sc/` | Are home insurance costs rising in Easley and Pickens too, or just Greenville? | Use only data that names the area; metro scope **Not verified** |
| same | What can I do if my home insurance premium went up? | Coverage review, deductibles, bundle eligibility, roof, all as "may" **[COMPLIANCE]** |
| same | Will filing a claim raise my home insurance rate? | **[COMPLIANCE]**, **Not verified** |
| `/auto-insurance-easley-sc/` | What happens if I drive without insurance in SC? | Source SCDMV/DOI first, **Not verified** |
| same | Is South Carolina an at-fault state? | Source SC DOI first, **Not verified** **[COMPLIANCE]** |
| same | Can you file an SR-22 for me? | Only if true **(CONFIRM)** |

### 3B. New homepage sections (not in services.md §1 or aeo.md §4)

1. **"How we work: a local Allstate agency"**, placed after `#why-us`. It answers sub-questions in #1, #2 and #20:
   - what a captive agent is,
   - that Chad quotes Allstate products, or names the other carriers if the owner confirms brokering,
   - local office vs call center or buying online.
   - It replaces the "multiple carriers / 30+ Carrier Partners" text.
   - **[COMPLIANCE]**: no comparisons with named agents or carriers, and no price claims.
2. **"Filing a claim"**, a short block in or after `#why-us`, replacing the generic "Fast Claims Support":
   - what to do first,
   - that you can call the office at (864) 859-3985,
   - a link to Allstate's official claims page. That URL is **Not verified**; get it from the Allstate field office.
   - **(CONFIRM)** what the office actually does at claim time.
3. **FAQ: "Already an Allstate customer? Can your office help with my existing policy?"** Add it to the homepage FAQ block from aeo.md §4. **(CONFIRM)** which services the office handles: changes, ID cards, billing.
4. **Visible link to the Allstate agent page**, in the footer or `#about`. Add it only after the owner confirms https://agents.allstate.com/chad-kish-easley-sc.html is the right page (aeo.md §6: Not verified).
5. **Languages spoken**: one line in `#contact`, **only if** the office serves Spanish or other languages **(CONFIRM)**. Otherwise skip it.

### 3C. Already covered elsewhere (don't re-propose)
These live in aeo.md §3, §4 and §6 and services.md §1:
- Allstate-agent identity, office location / closed Hwy 153, service area, and bundling yes/no (aeo.md §4 FAQs 1–4)
- SC auto minimum (aeo.md §4 FAQ 5)
- sourced rating and real reviews; licence numbers; one founding year
- "Last reviewed" dates
- the "Where we serve" block and the bundle card

---

## 4. Scorecard

The nine target queries produced 103 sub-questions in total, 0–2 Owned per query. Counts are by row in §2.

| Query | Sub-questions | Owned | Partial | Missing | Planned | NEW |
|---|---|---|---|---|---|---|
| #1 best home & auto agent Easley | 14 | 1 | 11 | 2 | 11 | 3 |
| #2 Allstate agent Easley | 11 | 2 | 2 | 7 | 6 | 5 |
| #11 how to bundle in SC | 13 | 0 | 3 | 10 | 10 | 3 |
| #12 golf cart required SC | 15 | 0 | 0 | 15 | 12 | 3 |
| #13 boat insurance Hartwell | 13 | 0 | 0 | 13 | 10 | 3 |
| #14 e-bike / homeowners SC | 13 | 0 | 0 | 13 | 11 | 2 |
| #18 Greenville rates rising | 10 | 0 | 1 | 9 | 7 | 3 |
| #19 SC auto minimum | 10 | 0 | 0 | 10 | 7 | 3 |
| #20 Allstate vs State Farm | 4 | 0 | 1 | 3 | 1 | 2 (+1 "do not answer with figures") |

**Takeaway**
- The current page owns only contact basics: phone, address, hours, the one-day response, and "Licensed in SC, GA & NC".
- Most gaps close if services.md and aeo.md are built as drafted, starting with getting the images out of the HTML (aeo.md §2) so fetchers can see past the hero.
- The real new gaps are:
  - captive-agent / claims explainers on the homepage,
  - existing-customer help,
  - a handful of follow-up FAQs, each of which needs sourcing or Allstate wording first.

## Sources (checked 2026-11-25)
- Live page: https://chadkishagency.com/ (curl, 1,413,473 bytes; body text compared with `site/updated/index.html`)
- https://www.experience.com/reviews/chad-7312150 (via business.md / aeo.md)
- https://www.claimspages.com/news/greenville-south-carolina-leads-us-in-homeowners-insurance-rate-increases-20261002/ (via services.md)
- https://www.doi.sc.gov/690/Automobile-Insurance (via services.md)
- https://www.scstatehouse.gov/code/t56c002.php (§ 56-2-90, via services.md)
- Competitor and niche findings: `outputs/2026-11-25/research.md` §1–3
