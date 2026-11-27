# Services & On-Page Optimization (cycle 2026-11-25)

Agent: services. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley, SC 29640, (864) 859-3985.
Inputs: `config/business.md`, `outputs/2026-11-25/research.md`, the local site copy `site/updated/index.html` (deployed 2026-11-25 11:36), and primary legal sources fetched 2026-11-25.

**Status: DRAFTS ONLY. Nothing here goes live without human approval.** Every page below needs:
1. **Allstate marketing/compliance approval.** Captive agents usually need carrier approval for website copy that uses the Allstate name or describes Allstate products. Ask your Allstate field office about the process.
2. **A licensing/compliance read of every legal statement.** These are marked **[COMPLIANCE]**.
3. Owner confirmation of every item marked **(CONFIRM)**.

Golf cart and e-bike pages carry an extra flag, **CONFIRM WITH ALLSTATE BEFORE PUBLISHING**. It is not verified that Allstate writes golf cart or e-bike policies through this agency. agents.allstate.com returned 403 to the research agent, and my search on 2026-11-25 found no allstate.com page for either product.

---

## 0. What I checked and what changed since business.md was written

The business.md snapshot is partly out of date. I checked `site/updated/index.html` on 2026-11-25:

| business.md says | Local site copy actually shows |
|---|---|
| "No meta description seen" | A meta description **exists** (line 7). It names auto, home, **life and commercial**, and says "families and businesses". |
| "No street address" | The address **is** in the Contact block and footer (114 NW Main St., Easley, SC 29640). It is not in the hero/intro text. |
| "No insurance lines named" | Six service cards: Auto, Homeowners, **Life, Business & Commercial, Renters, Umbrella & Specialty**. There is **no** card for bundle, golf cart, e-bike or boat. Those appear only in the JSON-LD. |
| "No towns named" | The About credential line names **"Spartanburg, Anderson, Easley, Simpsonville"**. Spartanburg and Simpsonville are not service areas. Greenville, Powdersville, Pickens and Piedmont are missing. |
| JSON-LD | Already corrected (InsuranceAgency, `@id` `https://chadkishagency.com/#agency`, 6 towns, correct geo). **Not redone here.** New pages reference it by `@id`. |

Every "Get … Quote" card link and every footer "Insurance Products" link points to `#quote`. These are the slots for internal links to the new pages.

### 0a. Publishing blockers on the current homepage (fix before or with the new pages)
Under the ground rules, these are accuracy or compliance problems, not style issues:

1. **Captive vs. "multiple carriers".** The Auto card says "We compare rates from multiple carriers". Why Us says "We shop multiple top-rated carriers". The stats bar says "30+ Carrier Partners". About says "We shop dozens of top-rated insurers". business.md lists the agency as a captive Allstate agency (brokered carriers CONFIRM). If the agency is Allstate-only, these claims are inaccurate and must be removed. **(CONFIRM)**
2. **Testimonials.** Four quotes are attributed to "Marcus & Rachel T. (Simpsonville)", "Donna L.", "James F. (Life, Anderson)" and "Patricia T. (Commercial, Spartanburg)". They look like template placeholders: two are from towns outside the service area, and two are for lines that are not confirmed. One also makes a savings claim ("saved us nearly $600 a year"). The owner must confirm these are real, attributable reviews with permission to use them, or remove them. Fabricated testimonials are an FTC problem. Replace them with real reviews quoted with permission, for example from experience.com.
3. **Unsourced trust numbers.**
   - "4.9★ Average Review Score": the only verified figure is experience.com at 4.46 from 151 reviews (business.md, 2026-11-25).
   - "1,200+ Families Protected", "A+ BBB Rating" and "PIA Member Agency / PIASC": none verified.
   - "15+ Years in Business" conflicts with schema foundingDate 2013 and the footer's "since 2013", which is 13 years.
   - Remove or source each one. **(CONFIRM)**
4. **Rate claim.** The Renters card says "Often less than $20/month". That is a price promise and the line itself is unconfirmed. Remove it.
5. **Licence placeholders.** "SC DOI License #XXXXXXXX · GA License #XXXXXXXX · NC License #XXXXXXXX" is live on the page. Fill in the real numbers (useful trust signal) or delete the line. **(CONFIRM)**
6. **Unconfirmed lines shown as offered.** Life, renters, commercial and umbrella are still CONFIRM in business.md, but they appear on the site, in the schema OfferCatalog and in the form dropdown. Keep only lines the agency actually writes.
7. **Dead links.**
   - Facebook, LinkedIn and Google Reviews icons are all `href="#"`. Link Facebook to https://www.facebook.com/chadkishallstate/ and Google Reviews to https://maps.google.com/?cid=16284229401897283561. Drop LinkedIn unless a URL exists.
   - `privacy-policy.html`, `terms-of-use.html` and `accessibility.html` are linked but return **404 on the live site** (curl, 2026-11-25). A privacy policy matters because the form collects personal data.
   - The Contact-block email link points to `/cdn-cgi/l/email-protection#…` (a Cloudflare email-obfuscation leftover). On Netlify that path returns **404** (curl, 2026-11-25), and the visible text may render as "[email protected]". Replace it with a plain `mailto:chad@chadkishagency.com` link, like the one in the footer.
8. **Image alt text.** The About image alt says "Downtown Easley, SC — home of the Chad Kish Agency", but per business.md it shows the life-insurance sign. Fix the alt text to describe the image, or swap in a real office/headshot photo.

---

## 1. Homepage fixes (chadkishagency.com/)

Keep the title close to the Google name and lead with the bundle, which is the primary intent.

- **Title (≤60 chars):** `Home & Auto Insurance in Easley, SC | Chad Kish: Allstate` (57 chars)
- **Meta description (≤155 chars), replaces line 7:**
  `Local Allstate agent in Easley, SC for home, auto and bundles, plus boat coverage. Serving the Upstate. Call (864) 859-3985.` (122 chars). After Allstate confirms golf cart and e-bike, use: `Local Allstate agent in Easley, SC for home, auto and bundles, plus boat, golf cart and e-bike coverage. Serving the Upstate. Call (864) 859-3985.` (146 chars)
- **Meta keywords:** delete the tag. Google ignores it, and it currently lists life and business.
- **og:title / og:description:** match the title and meta above.
- **H1 (replace "Protecting What Matters Most"):** `Home & Auto Insurance in Easley, SC`
  Keep "Protecting What Matters Most" as a smaller tagline above or below the H1 if the brand wants it.
- **Hero paragraph: answer-first, 48 words (replaces "Personalized insurance coverage for families and businesses…"):**

  > Chad Kish: Allstate Insurance is a local insurance agency at 114 NW Main St in Easley, SC. We write home, auto and home-and-auto bundles, plus boat, golf cart and e-bike coverage, for families in Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville. Call (864) 859-3985 for a no-obligation quote.

  (Golf cart and e-bike stay in this sentence only after Allstate confirms them. Until then, use "plus boat coverage".)
- **Trust row under hero:** keep "No obligation" and "Response within 1 business day". Replace "Competitive rates" with "Local office in downtown Easley" (verifiable, no rate implication).
- **Services grid:** rebuild around the confirmed lines. Each card links to its new page, not `#quote`:
  | Card | Link | Card copy (no price/savings claims) |
  |---|---|---|
  | Home & Auto Bundle | `/home-and-auto-insurance-easley-sc/` | One agent for your house and your vehicles. Ask whether you qualify for a multi-policy discount. |
  | Homeowners Insurance | `/home-insurance-easley-sc/` | Coverage for your home, belongings and liability, with a review of Upstate hail and wind risk. |
  | Auto Insurance | `/auto-insurance-easley-sc/` | Liability, uninsured motorist, collision and comprehensive for cars and trucks. |
  | Boat Insurance | `/boat-insurance-lake-hartwell-keowee/` | For boats on Lake Hartwell, Lake Keowee and other Upstate lakes. |
  | Golf Cart Insurance (after Allstate confirms) | `/golf-cart-insurance-sc/` | Coverage for street-legal golf carts registered with SCDMV. |
  | E-Bike Insurance (after Allstate confirms) | `/e-bike-insurance-sc/` | Protection for your electric bike, which a home policy may not cover. |
  Remove Life, Commercial, Renters and Umbrella cards unless the owner confirms the agency writes them.
- **Why Us:** delete the "multiple carriers" and "dozens of insurers" claims (see 0a-1). Suggested replacement for "Competitive Rates": **"Policy reviews, not just sales"**, with the text "Chad reviews your coverage with you at renewal or after a life change, like a new car, a new roof or a new boat." **(CONFIRM this is how the agency works.)**
- **Add a "Where we serve" block** (above Contact). It is visible text for local relevance:
  > **Serving the Upstate from downtown Easley.** Our office is at 114 NW Main St, Easley, SC 29640. We work with families in Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville, and we are licensed in South Carolina, Georgia and North Carolina. Call or stop by: (864) 859-3985.
- **About credential line:** replace "Serving Spartanburg, Anderson, Easley, Simpsonville…" with "Serving Easley, Powdersville, Pickens, Piedmont, Anderson & Greenville".
- **Footer "Insurance Products"** links go to the new page URLs. Add the address and Google Maps link.
- **Quote form dropdown:** add `Home & Auto Bundle` as the first option. Add `Boat`, `Golf cart` and `E-bike` (the last two after Allstate confirms). Remove unconfirmed lines. Make Phone required or strongly encouraged, since calls are the goal. The form must not imply consent to marketing calls/texts. If you ever want texts or automated calls, add separate TCPA-compliant consent language reviewed by compliance.
- **Phone:** already click-to-call (`tel:+18648593985`) in header, hero, About, Contact and footer. Keep the same pattern on every new page, plus a sticky "Call (864) 859-3985" bar on mobile.
- **Name consistency:** the site says "Chad Kish Agency" and Google says "Chad Kish: Allstate Insurance". Use the Google name in the H1 area/intro and the footer legal line, so AI engines connect the site to the GBP. The schema already lists both via `alternateName`.

---

## 2. New service pages (priority order)

Shared rules for every page:
- Visible phone (864) 859-3985 near the top, plus a `tel:` link and a sticky mobile call bar.
- Show the address and hours (Mon–Fri 8:30–5:30, CONFIRM) in the footer.
- Link back to the homepage and the bundle page.
- No rate, savings or "best" claims. Use "may", "depending on eligibility" and "ask us".
- Use one shared file layout: `/<slug>/index.html` (works with Netlify Drop). Add each URL to a new `sitemap.xml`.
- Openings below were counted with `wc -w` (40–60 words each).
- **Schema:** each page gets a `Service` block plus a `FAQPage` block built from that page's FAQ, with `provider` pointing to the existing agency entity:
  - `"provider": {"@id": "https://chadkishagency.com/#agency"}`
  - Don't restate the agency block.
  - Note: since 2023 Google only shows FAQ rich results for a few authoritative government/health sites. FAQPage markup is still worth adding for clarity to AI answer engines, but don't expect a rich snippet.

### 2.1 Home & Auto Bundle (Easley) — PRIORITY 1 (primary keyword, highest call intent)

- **Slug:** `/home-and-auto-insurance-easley-sc/`
- **Title:** `Home and Auto Insurance Bundle in Easley, SC | Chad Kish: Allstate` (66 chars; Google may truncate. Short alternative: `Home & Auto Bundle, Easley SC | Chad Kish: Allstate`)
- **Meta:** `Bundle home and auto insurance with a local Allstate agent in Easley, SC. One agent, one review. Ask about multi-policy discounts. Call (864) 859-3985.` (152 chars)
- **H1:** `Home and Auto Insurance Bundle in Easley, SC`
- **Answer-first opening (53 words):**
  > Chad Kish: Allstate Insurance, at 114 NW Main St in Easley, SC, writes home and auto insurance together, so one local agent handles your house, your vehicles and your renewals. Bundling may qualify you for a multi-policy discount, depending on eligibility. Call (864) 859-3985 for a no-obligation quote on your home and cars.
- **GBP service description (≤300 chars):**
  `Bundle your home and auto insurance with Chad Kish: Allstate Insurance in downtown Easley. One local agent for your house and vehicles, one review at renewal. Ask whether you qualify for a multi-policy discount. Serving Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville.` (285 chars)
- **Sections:**
  1. **What a bundle is.** Separate home and auto policies placed with the same carrier and managed by one agent. It is not one merged policy. Each keeps its own coverages, deductibles and claims process.
  2. **Who it's for.** Upstate homeowners who also own one or more vehicles (the agency's ideal customer), plus people buying a first home in Easley who already have an auto policy.
  3. **Bundle discount.** "Allstate offers a multi-policy discount to eligible customers. Whether you qualify, and how much it changes your premium, depends on your situation, so ask us." **[COMPLIANCE: no percentages or dollar figures. Confirm the discount name and wording with Allstate.]**
  4. **Local risks to review together.** Upstate hail and severe-thunderstorm losses (Greenville had the largest annual homeowners-cost increase of any US metro in Q2 2026, per ICE data reported by ClaimsPages, https://www.claimspages.com/news/greenville-south-carolina-leads-us-in-homeowners-insurance-rate-increases-20261002/, checked 2026-11-25). Also roof age, falling trees on homes and cars, and uninsured drivers. Flood is not covered by a standard home policy.
  5. **Add boats, golf carts and e-bikes.** One agent for the "extras". Link to the boat, golf cart and e-bike pages.
  6. **How to get a quote.** What to have ready: current declarations pages, driver's licence numbers, VINs, home's year built and roof age. Call (864) 859-3985, use the form, or visit 114 NW Main St. Response within 1 business day.
  7. **FAQ** (below).
  8. **CTA block:** "Talk to Chad about bundling: (864) 859-3985".
- **FAQs:**
  1. *Is it cheaper to bundle home and auto insurance?* "It can be. Many carriers, including Allstate, offer a multi-policy discount to eligible customers, but the result depends on your home, vehicles and driving record. We'll quote both ways so you can compare."
  2. *Do I have to switch both policies at the same time?* "No. We can quote your home and auto now and line up start dates with your current renewals."
  3. *If I bundle, is there one deductible?* "Usually not. Your home and auto policies keep separate deductibles. Ask us how a single storm that damages both your house and your car would be handled." **[COMPLIANCE: confirm Allstate wording]**
  4. *Can I add my boat or golf cart to the bundle?* "We can review boat coverage, and golf cart coverage where available, along with your home and auto." **(golf cart pending Allstate confirmation)**
  5. *What areas do you serve?* "Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville, from our office at 114 NW Main St, Easley."
- **Schema:**
```json
{"@context":"https://schema.org","@graph":[
 {"@type":"Service","@id":"https://chadkishagency.com/home-and-auto-insurance-easley-sc/#service",
  "name":"Home and auto insurance bundle","serviceType":"Home and auto insurance bundle",
  "provider":{"@id":"https://chadkishagency.com/#agency"},
  "areaServed":["Easley, SC","Powdersville, SC","Pickens, SC","Piedmont, SC","Anderson, SC","Greenville, SC"],
  "url":"https://chadkishagency.com/home-and-auto-insurance-easley-sc/"},
 {"@type":"FAQPage","mainEntity":[
  {"@type":"Question","name":"Is it cheaper to bundle home and auto insurance?","acceptedAnswer":{"@type":"Answer","text":"<FAQ 1 answer, verbatim from page>"}}
  ]}
]}
```
(Fill `mainEntity` with all 5 FAQs exactly as published. The FAQPage text must match the visible text.)

### 2.2 Golf Cart Insurance (Upstate SC) — PRIORITY 2 — **CONFIRM WITH ALLSTATE BEFORE PUBLISHING**

- **Slug:** `/golf-cart-insurance-sc/`
- **Title:** `Golf Cart Insurance, Upstate SC | Chad Kish: Allstate` (52 chars)
- **Meta:** `Driving a golf cart on SC roads? You need an SCDMV permit and proof of liability insurance. Easley agent for Upstate golf carts. Call (864) 859-3985.` (149 chars)
- **H1:** `Golf Cart Insurance in Easley and the Upstate`
- **Answer-first opening (49 words):** **[COMPLIANCE]**
  > To drive a golf cart on a South Carolina public road, the owner needs an SCDMV permit decal and registration, and the driver must carry proof of liability insurance (S.C. Code § 56-2-90). Chad Kish: Allstate Insurance in Easley helps Upstate golf cart owners find coverage. Call (864) 859-3985.
- **GBP service description (≤300 chars):**
  `Golf cart insurance for Upstate SC owners. South Carolina requires an SCDMV permit decal and proof of liability insurance to drive a golf cart on public roads. Chad Kish: Allstate Insurance in Easley can review coverage for your cart. Call (864) 859-3985.` (255 chars) (pending Allstate confirmation)
- **Legal facts for this page [COMPLIANCE, statute and SCDPS page fetched 2026-11-25]:**
  - **Permit and registration:** to operate a golf cart on a public highway, the owner must get a permit decal and registration certificate from SCDMV, with proof of ownership and liability insurance and a $5 fee. The decal is renewed every five years or on change of address. Source: S.C. Code § 56-2-90(A), https://www.scstatehouse.gov/code/t56c002.php
  - **Driver:** at least 16, with a valid driver's licence. Must carry the registration certificate, proof of insurance (the statute references § 38-77-140) and the licence. Source: § 56-2-90(B), same URL.
  - **Default operating rules:** absent a local ordinance, daylight only, on secondary roads posted 35 mph or less, within 4 miles of the registration address (or a gated-community entrance). Source: § 56-2-90(D); also https://scdps.sc.gov/golf-cart
  - **Local rules:** since May 22, 2025, a municipality or county may set hours, methods and locations by ordinance, including night operation with working headlights and taillights. Operation stays limited to roads posted 35 mph or less. Source: § 56-2-90(C); SCDPS page above.
  - **Child passengers:** passengers under 12 must wear a seat belt on public roads (§ 56-2-90(E)).
  - **Law history:** the old permit statute § 56-2-105 was **repealed** by 2025 Act No. 64 (H.3292), effective May 22, 2025. § 56-2-90 was amended again by 2026 Act No. 164 (S.222), effective May 18, 2026 (history notes at the URL above). **Do not cite § 56-2-105** (research.md's sources pre-date this).
  - **Application form:** SCDMV form GC-2 includes an insurance certification: https://dmv.sc.gov/sites/scdmv/files/media/Forms/GC-2.pdf (seen in a search summary 2026-11-25; PDF not fetched)
  - **Not verified:**
    - Whether Easley, Pickens, Powdersville, Piedmont, Anderson, Greenville, or Pickens/Anderson/Greenville counties have adopted golf cart ordinances. Check each city/county code (Municode) or call the city clerk before saying anything town-specific.
    - The exact insurance minimum § 38-77-140 imposes for golf carts. Do not state dollar limits until compliance confirms.
  - **Homeowners gap:** Progressive says most homeowners policies will not cover a golf cart registered for road use (https://www.progressive.com/answers/what-does-golf-cart-insurance-cover/, via research.md, 2026-11-25). Phrase it as "a homeowners policy may not cover your cart once it's on the road; check your policy".
- **Sections:**
  1. Is golf cart insurance required in SC? (the facts above, in plain words, with source links)
  2. What golf cart coverage can include: liability, collision, comprehensive (theft, storm, fire), uninsured motorist, medical payments. **Present as "may include, subject to policy terms"; confirm with the Allstate product.**
  3. Who it's for: owners driving carts in neighbourhoods, to the pool or clubhouse, at events, or on community streets in the Upstate. Also lifted/street-legal carts and LSVs. Note: under § 56-2-120(A), retrofitted golf carts don't qualify as low-speed vehicles in SC.
  4. Local considerations: check your town/county ordinance. Know the 4-mile limit and the 35 mph roads. Leave night driving for areas where a local ordinance allows it.
  5. Bundle: add the cart alongside home and auto. Ask about multi-policy eligibility.
  6. How to get a quote: have the make, model, year, serial number, how and where it's used, and the SCDMV decal/registration if you have one. Call (864) 859-3985.
  7. FAQ.
- **FAQs [COMPLIANCE]:**
  1. *Do you need insurance to drive a golf cart on the road in SC?* "Yes. South Carolina requires a permit decal and registration from SCDMV, and the driver must carry proof of liability insurance when driving on a public road (S.C. Code § 56-2-90)."
  2. *Does my homeowners insurance cover my golf cart?* "Maybe on your own property, but often not on public roads. Check your policy or call us to review it."
  3. *How far can I drive a golf cart from home in SC?* "Unless a local ordinance says otherwise, within 4 miles of the address on your registration, during daylight, on roads posted 35 mph or less."
  4. *Can I drive my golf cart at night in South Carolina?* "Only where your city or county has passed an ordinance allowing it, and with working headlights and taillights. Otherwise golf carts are limited to daylight hours."
  5. *How old do you have to be to drive a golf cart on SC roads?* "At least 16, with a valid driver's licence."
  6. *How often do I renew my golf cart decal?* "Every five years, or when your address changes, whichever comes first (S.C. Code § 56-2-90)."
- **Schema:** Service (`serviceType` "Golf cart insurance", provider `@id` as above, areaServed the 6 towns) plus FAQPage with the 6 Q&As. Same structure as 2.1.
- **CTA:** "Questions about insuring your golf cart? Call (864) 859-3985."

### 2.3 Boat Insurance (Lake Hartwell & Lake Keowee) — PRIORITY 3

- **Slug:** `/boat-insurance-lake-hartwell-keowee/`
- **Title:** `Boat Insurance, Lake Hartwell & Keowee | Chad Kish: Allstate` (59 chars)
- **Meta:** `Boat insurance for Lake Hartwell and Lake Keowee owners from a local Allstate agent in Easley, SC. Call (864) 859-3985.` (138 chars)
- **H1:** `Boat Insurance for Lake Hartwell and Lake Keowee`
- **Answer-first opening (50 words):** **[COMPLIANCE]**
  > South Carolina does not require proof of insurance to register a boat, but a marina slip agreement or boat loan may require coverage, and an uninsured accident can be costly. Chad Kish: Allstate Insurance in Easley helps Lake Hartwell and Lake Keowee boat owners review boat coverage. Call (864) 859-3985.
- **GBP service description (≤300 chars):**
  `Boat insurance for Upstate lake owners on Lake Hartwell, Lake Keowee and nearby waters. Chad Kish: Allstate Insurance in Easley can review liability and physical damage coverage, and marina or loan requirements, for your boat. Call (864) 859-3985.` (247 chars)
- **Legal facts [COMPLIANCE, checked 2026-11-25]:**
  - **Registration:** SCDNR says state registration law does not require you to show proof of insurance to register a boat in SC (SCDNR Titling & Registration FAQ, https://dnr.sc.gov/boating/Titling_and_Registration/Frequently_Asked_Questions.html).
  - **Pending legislation:** three 2025–2026 bills would add insurance requirements. **None was enacted** as of 2026-11-25. S.26 status comes from its bill page (fetched); H.3846 and H.3771 status come from a search summary (pages not fetched):
    - **S.26** "Watercraft Liability Insurance": $50,000 minimum for watercraft over 70 hp, PWCs and specialty propcraft. Passed Senate 2nd reading 2/3/2026, recommitted to Fish, Game & Forestry 5/7/2026. https://www.scstatehouse.gov/sess126_2025-2026/bills/26.htm
    - **H.3846** "Marine Liability Insurance": boats anchored 30+ days. In House committee. https://www.scstatehouse.gov/sess126_2025-2026/bills/3846.htm
    - **H.3771** "Marine Recovery Insurance": boats anchored 14+ days. Passed House 115–0 on 4/15/2026, referred to Senate committee 4/16/2026. https://www.scstatehouse.gov/sess126_2025-2026/bills/3771.htm
    - **Final status after the 2026 session: Not verified.** Recheck at scstatehouse.gov before publishing. If any becomes law, rewrite the opening.
  - **Do not say "boat insurance is not required in SC" as a blanket statement.** The verified fact is about registration. A primary source on operating requirements was not found. Use the wording in the opening.
  - **Marinas and loans:** marina slip agreements may require liability coverage (Progressive, https://progressive.com/answers/south-carolina-boat-insurance, via research.md). Lenders commonly require physical-damage coverage; phrase this as "may".
- **Sections:**
  1. Is boat insurance required in SC? (facts above)
  2. What boat coverage can include: liability, physical damage, uninsured boater, medical payments, towing/on-water assistance, trailer, personal effects. **"May include, subject to policy terms". Confirm against the Allstate boat product.**
  3. Does homeowners cover my boat? Often only small boats with limited liability. Review with us. **[COMPLIANCE wording]**
  4. **Lake Hartwell owners (Anderson side).** This is the unique local section that replaces a standalone Anderson town page. Owner to supply real, specific content:
     - which marinas/ramps clients use
     - common boat types (pontoons, wakeboats, PWCs)
     - storm season and docks
     - Hartwell is a U.S. Army Corps of Engineers lake (verify any USACE dock-permit facts before stating them)
     - **(CONFIRM all local details)**
  5. **Lake Keowee owners (Pickens/Oconee side).** Owner to supply the same kind of specifics: lake-home docks, boathouses, and how dock structures are typically handled between home and boat policies. **[COMPLIANCE]**
  6. Bundle your boat with home and auto: one agent, and ask about multi-policy eligibility.
  7. How to get a quote: hull ID (HIN), year/make/length, engine hp, where it's stored, SC registration, prior boating experience or safety course. Call (864) 859-3985.
  8. FAQ.
- **FAQs [COMPLIANCE]:**
  1. *Is boat insurance required in South Carolina?* "South Carolina doesn't require proof of insurance to register a boat (SCDNR). Your marina or lender may require it, and bills to require watercraft liability insurance were considered in the 2025–2026 legislative session, so check current law or ask us." **(Update once final bill status is verified.)**
  2. *Does my homeowners policy cover my boat on Lake Keowee?* "Homeowners policies often give limited or no coverage for boats, especially larger or faster boats. Let us look at your policy."
  3. *Does boat insurance cover my trailer?* "Some boat policies can include trailer coverage. Ask us what your policy includes."
  4. *Do I need boat insurance for a marina slip on Lake Hartwell?* "Many marinas require liability coverage in their slip agreements. Check your agreement and we can match coverage to it."
  5. *Can I insure a jet ski / PWC?* "Yes, personal watercraft can usually be insured. Call us for a quote." **(CONFIRM Allstate writes PWC through this agency)**
- **Schema:** Service (`serviceType` "Boat insurance", `areaServed` add `{"@type":"Place","name":"Lake Hartwell"}` and `{"@type":"Place","name":"Lake Keowee"}` alongside the towns) plus FAQPage.
- **CTA:** "On the water this season? Call Chad: (864) 859-3985."

### 2.4 E-Bike Insurance (SC) — PRIORITY 4 — **CONFIRM WITH ALLSTATE BEFORE PUBLISHING**

**Correction to the brief:** the task referred to "SC e-bike classes". **South Carolina law does not use the Class 1/2/3 e-bike system.** S.C. Code § 56-1-10(29) defines a single category, "electric-assist bicycles". Upway's page claiming SC recognizes classes appears unsupported; Velosurance and Ariel Rider also say SC has no classes. The page must not describe SC classes. It may mention that "class" labels on bikes come from manufacturers and other states.

- **Slug:** `/e-bike-insurance-sc/`
- **Title:** `E-Bike Insurance in SC | Chad Kish: Allstate, Easley` (51 chars)
- **Meta:** `Is your e-bike covered? SC treats qualifying e-bikes like bicycles, and home policies may not cover them. Easley agent for riders. Call (864) 859-3985.` (151 chars)
- **H1:** `E-Bike Insurance in South Carolina`
- **Answer-first opening (57 words):** **[COMPLIANCE]**
  > In South Carolina, an e-bike with working pedals, a motor of 750 watts or less and a motor-powered top speed under 20 mph can qualify as an electric-assist bicycle, not a moped (S.C. Code § 56-1-10). Your home or renters policy may not fully cover it. Chad Kish: Allstate Insurance in Easley can help. Call (864) 859-3985.
- **GBP service description (≤300 chars):**
  `E-bike insurance for Upstate SC riders. A home or renters policy may not fully cover an electric bike for theft, damage or liability. Chad Kish: Allstate Insurance in Easley can review your options. Call (864) 859-3985.` (219 chars) (pending Allstate confirmation)
- **Legal facts [COMPLIANCE, checked 2026-11-25]:**
  - **Definition:** under § 56-1-10(29), "electric-assist bicycles" have two or three wheels, fully operable pedals, an electric motor of no more than 750 watts (1 hp), and a top motor-powered speed under 20 mph (170-lb rider, paved level surface). They meet 16 C.F.R. Part 1512, and the motor disengages when the brakes are applied or the rider stops pedaling. "Electric-assist bicycles and bicycles with helper motors are not mopeds." Source: https://www.scstatehouse.gov/code/t56c001.php
  - **Mopeds:** § 56-1-10(26) defines a "moped" to include electric cycles with an input over 750 watts and no more than 1500 watts (same URL).
  - **Rules of the road:** § 56-5-3520 subjects riders of bicycles with helper motors to the rules for bicyclists (search summary 2026-11-25; statute text not fetched, **verify**).
  - **Compliance questions:**
    - The definition requires the motor to stop when the rider stops pedaling. Whether a throttle-equipped e-bike meets it is a question for compliance. Do **not** say "all e-bikes are bicycles".
    - Do **not** state moped registration, licence or insurance rules for 750–1500 W bikes. They were not sourced this cycle.
    - "No insurance mandate" for compliant e-bikes comes from secondary sources (Velosurance, https://velosurance.com/faq/south-carolina/). Phrase it as "SC law treats compliant e-bikes as bicycles; we're not aware of a state insurance requirement for them, so confirm with compliance".
  - **Coverage gap:** research.md cites a law-firm source saying most auto policies exclude e-bikes (https://bannisterandwyatt.com/south-carolina-e-bike-laws-750-watt-rule/). Phrase it as "may not".
- **Sections:**
  1. Is my e-bike a bicycle or a moped in SC? (definition above, plain words, plus a "check your bike's wattage and top assisted speed" tip)
  2. Is e-bike insurance required in SC? (see the compliance wording above)
  3. Does my home, renters or auto policy cover my e-bike? It may have limits for theft away from home, and may exclude motorized bikes. Review it with us.
  4. What e-bike coverage can include: theft, damage, liability to others, medical payments. **Subject to whatever product Allstate offers; CONFIRM.**
  5. Who it's for: Upstate commuters, Swamp Rabbit Trail and Doodle Trail riders (Doodle Trail runs Easley–Pickens; **verify current e-bike rules on each trail before mentioning**), and families with teen riders.
  6. Bundle with home and auto.
  7. How to get a quote: make, model, motor wattage, purchase price, serial number, where it's stored. Call (864) 859-3985.
  8. FAQ.
- **FAQs [COMPLIANCE]:**
  1. *Do you need insurance for an e-bike in South Carolina?* "South Carolina treats an e-bike that meets the state's electric-assist bicycle definition as a bicycle, not a moped. We're not aware of a state insurance requirement for those bikes, but your existing policies may not cover theft, damage or injuries."
  2. *What makes an e-bike a moped in SC?* "A motor over 750 watts (up to 1500 watts) falls under the state's moped definition. Bikes that exceed the electric-assist limits may face different rules, so check before you ride."
  3. *Does South Carolina use e-bike classes (Class 1, 2, 3)?* "No. South Carolina law defines one category, electric-assist bicycles, rather than the three-class system used in some states."
  4. *Will my homeowners insurance cover my e-bike if it's stolen?* "It may cover some theft, but many policies limit or exclude motorized bikes. Call us and we'll review your policy."
  5. *Am I covered if my e-bike injures someone?* "Not necessarily. Liability for motorized bikes can be excluded from home and auto policies. Ask us how to close that gap."
- **Schema:** Service (`serviceType` "Electric bike insurance", `areaServed` `{"@type":"State","name":"South Carolina"}` plus the 6 towns) plus FAQPage.
- **CTA:** "Ride with confidence. Call (864) 859-3985."

### 2.5 Home Insurance — PRIORITY 5

- **Slug:** `/home-insurance-easley-sc/`
- **Title:** `Homeowners Insurance in Easley, SC | Chad Kish: Allstate`
- **Meta:** `Homeowners insurance from a local Allstate agent in Easley, SC. Review hail, wind and roof coverage for your Upstate home. Call (864) 859-3985.` (143 chars)
- **H1:** `Homeowners Insurance in Easley, SC`
- **Answer-first opening (51 words):** **[COMPLIANCE]**
  > Chad Kish: Allstate Insurance writes homeowners insurance from its office at 114 NW Main St in Easley, SC, for homes across Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville. A standard policy generally covers your home, belongings and personal liability; flood requires a separate policy. Call (864) 859-3985 for a no-obligation quote.
- **GBP service description (≤300 chars):**
  `Homeowners insurance for Upstate SC homes from a local Allstate agent in downtown Easley. We review dwelling, belongings, liability, and hail and wind deductibles with you, and quote flood separately. Serving Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville.` (274 chars)
- **Sections:**
  1. What homeowners insurance covers: dwelling, other structures, personal property, loss of use, personal liability, medical payments. Generic definitions; confirm against Allstate policy forms. **[COMPLIANCE]**
  2. What it usually doesn't cover: flood (NFIP or private flood), earthquake, wear and maintenance. Link to FloodSmart (https://www.floodsmart.gov) for flood info.
  3. **Upstate risks:**
     - Hail and severe-thunderstorm losses driving premium increases (ClaimsPages/ICE, Q2 2026 Greenville, link above).
     - Supercell storms with wind, hail and occasional tornadoes inland (Progressive, https://www.progressive.com/answers/south-carolina-home-insurance/).
     - Falling trees.
     - Roof age and replacement cost.
     - Explain wind/hail deductibles in plain words. Do not say any specific deductible applies; ask the agent.
  4. Who it's for: Easley-area homeowners, first-time buyers (lenders require it), new-construction buyers.
  5. Bundle: link to `/home-and-auto-insurance-easley-sc/`.
  6. How to get a quote: address, year built, square footage, roof age/material, updates (HVAC, plumbing, electrical), current declarations page. Call (864) 859-3985.
  7. FAQ.
- **FAQs:**
  1. *Does homeowners insurance cover hail damage in South Carolina?* "Most homeowners policies cover hail damage, but your deductible and any roof-related terms matter. We'll walk through yours."
  2. *Is flood covered by homeowners insurance?* "No. Flood requires a separate policy through the National Flood Insurance Program or a private flood insurer." **[COMPLIANCE]**
  3. *Why are home insurance rates rising in the Upstate?* "Reported reasons include hail and severe-storm losses and higher construction and roof costs (ICE data via ClaimsPages, 2026). We can review your coverage to make sure it still fits." (No promise of lower rates.)
  4. *Does my roof's age affect my home insurance?* "It can affect eligibility, how a roof claim is settled, and price. Tell us your roof's age when you request a quote." **[COMPLIANCE: confirm Allstate wording]**
  5. *How much homeowners insurance do I need?* "Enough to rebuild your home at today's costs, not just its market value. We'll help you estimate it."
- **Schema:** Service (`serviceType` "Homeowners insurance") plus FAQPage.
- **CTA:** "Protect your Upstate home. Call (864) 859-3985."

### 2.6 Auto Insurance — PRIORITY 6

- **Slug:** `/auto-insurance-easley-sc/`
- **Title:** `Auto Insurance in Easley, SC | Chad Kish: Allstate Agent`
- **Meta:** `Car insurance from a local Allstate agent in Easley, SC. SC requires 25/50/25 liability plus uninsured motorist coverage. Get a quote: (864) 859-3985.` (150 chars)
- **H1:** `Auto Insurance in Easley, SC`
- **Answer-first opening (50 words):** **[COMPLIANCE]**
  > South Carolina drivers must carry at least 25/50/25 liability coverage plus matching uninsured motorist coverage (SC Department of Insurance). Chad Kish: Allstate Insurance in Easley, SC, writes auto policies for Upstate drivers and can review whether the state minimum fits your situation. Call (864) 859-3985 for a no-obligation auto quote.
- **GBP service description (≤300 chars):**
  `Auto insurance for Upstate SC drivers from a local Allstate agent in downtown Easley. We explain South Carolina's required liability and uninsured motorist coverage and options like collision and comprehensive. Serving Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville.` (284 chars)
- **Legal facts [COMPLIANCE, checked 2026-11-25]:**
  - SC requires liability of $25,000 per person / $50,000 per accident bodily injury and $25,000 property damage, plus uninsured motorist coverage at the same limits.
  - Insurers must offer underinsured motorist coverage, but buying it is optional.
  - Source: SC DOI, https://www.doi.sc.gov/690/Automobile-Insurance (page fetched 2026-11-25; it states these minimums and that UIM must be offered but may be declined).
- **Sections:**
  1. SC minimum requirements (above)
  2. Coverage options: collision, comprehensive (hail, falling trees, deer), underinsured motorist, medical payments, rental, roadside. "Available options vary; ask us."
  3. Upstate driving risks: deer collisions, hail, I-85/US-123 commuting (no statistics unless sourced).
  4. Who it's for: Easley-area families, teen drivers, multi-vehicle households, people with a home (bundle).
  5. Bundle: link to the bundle page.
  6. How to get a quote: licences, VINs, current declarations page, driving history. Call (864) 859-3985.
  7. FAQ.
- **FAQs [COMPLIANCE]:**
  1. *What is the minimum car insurance in South Carolina?* "25/50/25 liability plus uninsured motorist coverage at the same limits, per the SC Department of Insurance."
  2. *Is underinsured motorist coverage required in SC?* "No. Insurers must offer it, but you can decline it. We'll explain how it works so you can decide."
  3. *Does comprehensive cover hail and falling trees?* "Comprehensive generally covers hail, falling objects and hitting a deer, subject to your deductible."
  4. *Can I add my teen driver?* "Yes. Call us before your teen starts driving so we can review the policy." (No price claims.)
  5. *Does my auto policy cover my golf cart or e-bike?* "Usually not. Those generally need their own coverage. See our golf cart and e-bike pages." (Link only after Allstate confirms those pages.)
- **Schema:** Service (`serviceType` "Auto insurance") plus FAQPage.
- **CTA:** "Get an Easley auto quote: (864) 859-3985."

---

## 3. Town pages: recommendation

Research.md suggested pages for all six towns. **I recommend against building six town pages now.** Without unique local content they would be near-duplicate doorway pages, which the ground rules forbid and Google penalises.

The test for each town: can the owner supply facts that no other page on the site would contain? Examples: real client stories from that town (with permission), named neighbourhoods/subdivisions the agency actually writes in, local risks specific to that area, or a real local tie (sponsorships, events).

| Town | Recommendation | Why |
|---|---|---|
| **Easley** | **No separate page.** The homepage and the bundle page are the Easley pages. | The office is in Easley; a separate page would compete with the homepage. |
| **Anderson** | **No town page.** Fold it into the **Lake Hartwell** section of the boat page. | Lake Hartwell is the unique Anderson angle. A generic "Anderson home insurance" page can't beat ~10 local State Farm agents (research.md). |
| **Pickens** | **No town page for now.** Fold it into the **Lake Keowee** section and the golf cart page (once local ordinance status is verified). | Unique hooks (Keowee, Doodle Trail) live better on service pages. |
| **Powdersville** | **Candidate page, only if the owner supplies unique content.** | Fast-growing area between Easley and Greenville with three nearby competitors (Harvin, Crosby, Poinsett General). Worth a page only with real local substance: subdivisions served, new-construction home insurance angle, local client stories. **(CONFIRM)** |
| **Piedmont** | **Candidate page, same condition.** | Spans Anderson and Greenville counties. It's a real angle if the owner can explain it (e.g., which county rules apply to golf carts). **Not verified.** |
| **Greenville** | **No town page.** Name it in the homepage "Where we serve" block and in `areaServed`. | About 17 State Farm agents and the downtown market; an Easley office can't credibly claim a Greenville page without unique content. |

Do now: add the homepage "Where we serve" block (section 1) and the lake sections (2.3). Revisit Powdersville/Piedmont pages next cycle if the owner supplies at least 3 unique local facts per town. Never create pages for towns not served (e.g., the Spartanburg/Simpsonville references on the current site).

---

## 4. Implementation checklist (human)
1. Owner resolves the CONFIRM items: lines written, brokered carriers, testimonials, stats, licence numbers, years in business, hours.
2. Remove the section 0a blockers from the homepage.
3. Ask Allstate whether golf cart, e-bike and PWC policies are available through this agency, and get marketing approval for all page copy.
4. Compliance reviews every **[COMPLIANCE]** item. Recheck the final status of S.26/H.3846/H.3771 and any local golf cart ordinances.
5. Build pages in priority order as `/<slug>/index.html`, each with click-to-call and a sticky mobile call bar. Add `sitemap.xml` and `robots.txt` (currently 404).
6. Add Service + FAQPage JSON-LD per page. Validate in the Rich Results Test / Schema Markup Validator.
7. Copy the GBP service descriptions into the Google Business Profile services list (human edit, after approval).

## Sources (checked 2026-11-25; items marked "search summary" were not fetched directly)
- Local site copy: `site/updated/index.html`
- S.C. Code Title 56 Ch. 2 (§ 56-2-90, § 56-2-105 repeal, § 56-2-120): https://www.scstatehouse.gov/code/t56c002.php
- SCDPS golf cart law: https://scdps.sc.gov/golf-cart
- SCDMV form GC-2: https://dmv.sc.gov/sites/scdmv/files/media/Forms/GC-2.pdf
- S.C. Code Title 56 Ch. 1 (§ 56-1-10(26), (29)): https://www.scstatehouse.gov/code/t56c001.php
- Velosurance SC FAQ: https://velosurance.com/faq/south-carolina/ ; Upway (claims classes, appears wrong): https://upway.co/blogs/news/south-carolina-e-bike-laws-and-regulations-2026 ; Ariel Rider: https://arielrider.com/pages/ebike-laws/south-carolina
- SCDNR titling/registration FAQ: https://dnr.sc.gov/boating/Titling_and_Registration/Frequently_Asked_Questions.html
- S.26: https://www.scstatehouse.gov/sess126_2025-2026/bills/26.htm ; H.3846: https://www.scstatehouse.gov/sess126_2025-2026/bills/3846.htm ; H.3771: https://www.scstatehouse.gov/sess126_2025-2026/bills/3771.htm
- SC DOI auto insurance: https://www.doi.sc.gov/690/Automobile-Insurance
- Progressive golf cart / SC boat / SC home: https://www.progressive.com/answers/what-does-golf-cart-insurance-cover/ , https://progressive.com/answers/south-carolina-boat-insurance , https://www.progressive.com/answers/south-carolina-home-insurance/
- ClaimsPages (ICE data): https://www.claimspages.com/news/greenville-south-carolina-leads-us-in-homeowners-insurance-rate-increases-20261002/
- Competitor gaps: `outputs/2026-11-25/research.md` section 2
