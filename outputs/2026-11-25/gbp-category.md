# GBP Category & Profile Audit (cycle 2026-11-25)

Agent: gbp-category. Inputs: `config/business.md`, `outputs/2026-11-25/research.md`. All web checks done 2026-11-25.
Listing: **Chad Kish: Allstate Insurance**, 114 NW Main St, Easley SC 29640. GBP: https://maps.google.com/?cid=16284229401897283561

## Read first: what could and could not be checked
- **The live GBP could not be read.** google.com/maps?cid=16284229401897283561 returned no listing content to WebFetch (checked 2026-11-25). So the current categories, hours, services, attributes, photos, review count, website link and description are all **Not verified**. Each item below says how to check it by hand.
- **Competitor GBP categories are also Not verified.** The research agent could not see the Map Pack, and Maps pages can't be fetched (research.md section 5b).
- **Google's rules** come from Google's own help page: https://support.google.com/business/answer/3038177 (fetched 2026-11-25). Where this report quotes Google, the quote comes from that page.
- **Category names:** Third-party sources confirm "Insurance agency", "Insurance broker", "Auto insurance agency", "Health insurance agency" and "Life insurance agency" exist as GBP categories (https://www.gmbeverywhere.com/categories/insurance-agency-google-business-profile ; https://www.agencybloc.com/marketing/websites/best-practices-google-business-profile-formerly-google-my-business/). **"Home insurance agency" was not confirmed by any source I could reach.** Type it into the category picker before relying on it. Google does not publish a full category list, and the list changes (https://www.brightlocal.com/learn/google-business-profile/categories/).
- **Lines written:** `business.md` lists home, auto, bundle, e-bike, golf cart and boat. The owner has since confirmed renters, life and commercial too (via the orchestrator, this cycle). **Update `business.md` to remove the CONFIRM on renters/life/commercial.** Umbrella and condo are still unconfirmed and are left out below.

---

## 1. Categories

### 1a. Competitor categories (all Not verified)

| Competitor | Primary category | Secondary categories |
|---|---|---|
| Johnny Harvin, State Farm (Powdersville) | Not verified | Not verified |
| Sara Turgeon, State Farm (Pickens) | Not verified | Not verified |
| Daniel Crosby, State Farm (Easley) | Not verified | Not verified |
| Meg Boyles, State Farm (Easley) | Not verified | Not verified |
| R. Carl Byars Agency (Easley) | Not verified | Not verified |
| Poinsett General (Easley/Powdersville) | Not verified | Not verified |
| Goosehead, Piedmont | Not verified | Not verified |
| Stephen Rice / Ray Williams, Allstate (Easley) | Not verified | Not verified |

**Manual check (about 15 minutes):**
1. In an incognito Chrome window, search Google for `home insurance Easley SC`, `auto insurance Easley SC` and `insurance agency near me` (with your location in Easley). Write down the 3 Map Pack businesses for each search.
2. Click each one. The **primary category** shows in grey under the business name. Write it in the table above.
3. Secondary categories don't show on Maps. Either (a) install the free **GMB Everywhere** or **Pleper** Chrome extension, which lists all categories on the Maps panel (third-party tool: your call whether to install), or (b) open the Maps listing, press Ctrl+U, and Ctrl+F for `gcid:`. The category IDs appear there.
4. Do the same for **your own listing** and the two other Easley Allstate agents. That tells us whether Allstate standardizes categories for its agents.

### 1b. Recommendation

| Slot | Category | Why |
|---|---|---|
| **Primary** | **Insurance agency** | It passes Google's "This business IS a ___" test (https://support.google.com/business/answer/3038177). It also covers all of the priority searches (home, auto, the home+auto bundle) instead of just one line. If auto were the primary, the home and bundle searches the agency cares about most would be underweighted. Recheck after the competitor table is filled in: if the Easley Map Pack winners all use a different primary, flag it to the orchestrator before changing. |
| Secondary | **Auto insurance agency** | Confirmed category. Auto is a primary keyword. |
| Secondary | **Home insurance agency** (only if it appears in the picker; **Not verified**) | Home/homeowners is a primary keyword. If the picker does not offer it, skip it. Do not swap in something less accurate. |
| Secondary | **Life insurance agency** | Confirmed category, and the owner says life is written. **Confirm Chad, or a licensed staff member, holds an SC life license** before adding it. |
| Do **not** add | **Insurance broker** | A broker places business with several carriers. This is a captive Allstate agency, so "broker" would fail the "IS a" test and could mislead customers. Google says: "Do not use categories solely as keywords." Revisit only if the agency confirms it brokers other carriers (business.md: "CONFIRM any brokered carriers"). |
| Do **not** add | Health insurance agency, Financial planner, etc. | These lines are not in business.md. |
| Leave out of categories | Boat, golf cart, e-bike, renters, commercial | No GBP category was confirmed for these. Put them in **Services** and **Products** instead (section 3d), where they help relevance without breaking category rules. If the picker turns out to offer a close match (e.g. a business/commercial insurance agency category), confirm the agency actually writes commercial through Allstate before adding it. |

Google advises: "Use as few categories as possible", picking ones that are "as specific as possible". It also says it adds general categories automatically. So 3–4 total is enough.

Changing categories can trigger re-verification or an edit review (https://support.google.com/business/answer/3038311). Change categories **in a separate edit**, not on the same day as the phone or name changes, so a rejected edit is easy to trace.

---

## 2. Allstate brand rules that may limit edits (confirm with Allstate before editing)

I found **no public Allstate document** on GBP rules (searched 2026-11-25; agents.allstate.com returns 403). Treat everything below as **questions to ask your Allstate field/marketing contact or Agency Business Center**, not as known rules:

1. **Business name format.** Google's own example for a sole agent at a branded office is "**Allstate: Joe Miller**", using the format `[brand/company]: [practitioner name]` (https://support.google.com/business/answer/3038177). The current name, "Chad Kish: Allstate Insurance", is the reverse order. **Do not change it on your own.** Ask Allstate which format is required. Google's rule only applies "if Joe is the sole public-facing practitioner at this ... location". If other licensed staff serve customers in their own name, tell me, because the rules for multiple practitioners differ. Never add keywords such as "Home & Auto Insurance Easley" to the name. Google says unnecessary information "isn't permitted" and can lead to suspension.
2. **Who owns the profile.** Does Allstate (or a vendor working for Allstate) have owner or manager access, or sync data into it? If so, your edits may be overwritten. In GBP, check **Menu > Business Profile settings > People and access** and note every owner and manager.
3. **Website field.** Is it required to point at `agents.allstate.com/chad-kish-easley-sc.html`, or may it point at `chadkishagency.com`? This decides which URL gets the UTM tags in section 3f.
4. **Description, services, posts and photos.** Do they need Allstate marketing or compliance pre-approval? Can the Allstate logo be used as the GBP logo?
5. **Product claims.** Can the agency list **e-bike and golf cart** insurance? Are they written on Allstate paper, or brokered out through an Allstate program? research.md also flagged this as open. Don't list a product you can't actually write.
6. **Licensing.** Are the agency's SC, GA and NC licenses for this location? This matters if service areas ever extend outside SC.

---

## 3. Profile audit, field by field

| Field | Current state | Recommended | Status |
|---|---|---|---|
| Business name | "Chad Kish: Allstate Insurance" (owner-provided) | Keep as is. No keywords. Format question goes to Allstate (section 2.1) | Compliant pending Allstate |
| Primary phone | (864) 222-3769 (owner-confirmed) | **(864) 859-3985** | **Change** (owner already agreed) |
| Additional phones | Not verified | (864) 222-3769, plus (864) 671-1117 optional. Google allows additional numbers that are "under the direct control of the business" | Change |
| Address | Not verified on Maps | 114 NW Main St, Easley SC 29640 | Check by hand |
| Closed Hwy 153 office | — | Search Maps for "Chad Kish Allstate 4891 Hwy 153" and "Allstate Easley 29642". If a separate Maps listing exists for the closed office, use **Suggest an edit > Close or remove > Permanently closed**, or, if you own it, mark it closed in GBP. Don't just leave it | Check by hand |
| Service areas | Not verified | Easley, Powdersville, Pickens, Piedmont, Anderson, Greenville (all SC). Google allows a storefront plus service area for "hybrid" businesses as long as the office is staffed during posted hours | Add |
| Hours | Not verified. Website schema says 08:30–17:30 (owner has not confirmed) | Owner confirms real hours, then makes GBP, the website and the schema match | Confirm |
| Holiday hours | Not verified | **Thanksgiving is tomorrow (Thu 2026-11-26).** Set special hours for Thanksgiving, the day after (if closed), Christmas Eve/Day and New Year's Day | **Urgent** |
| Opening date | Not verified | Conflict: the site says "15+ years" but the schema says 2013 (13 years). Owner picks the true date, then sets it in GBP and the site | Confirm |
| Website link | Not verified (Allstate page or own site?) | UTM-tagged URL (3f) | Change after section 2.3 |
| Appointment link | Not verified | `https://chadkishagency.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp&utm_content=appointment#quote` | Add |
| Description | Not verified | Draft in 3c (needs compliance review) | Replace |
| Services | Not verified | List in 3d | Add |
| Products | Not verified | One card per line (3d), each linked to its page once the pages exist | Add |
| Attributes | Not verified | Section 3e | Add (only true ones) |
| Photos | Not verified | Section 3g | Add |
| Q&A | Not verified | Google has been retiring public Q&A in favour of an AI "Ask" feature. The Q&A API ended 2025-11-03, and Google said in Dec 2025 that Q&A would essentially be removed from Maps (https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html ; https://whitespark.ca/blog/with-google-qa-gone-you-need-a-maps-ask-a-question-strategy/). **Check whether your listing still shows a Q&A section.** If it does, answer any open questions accurately. Either way, put the common questions in the GBP description, the services and the website FAQ, since the AI feature draws its answers from those | Check by hand |
| Reviews | Count Not verified | Record the current count and rating from GBP into business.md "Current numbers". The review agent handles strategy | Record |

### 3a. Phone change: exact steps
1. GBP > **Edit profile > Contact > Phone**.
2. Set Primary = (864) 859-3985. Add (864) 222-3769 as an additional phone. Optionally add (864) 671-1117.
3. Save. Phone edits can go into review. Check after 3 days that the primary number shows on the public listing.
4. Before you switch, make sure 859-3985 is answered (or forwarded) during every posted hour. Google treats the phone as the main sign that the profile is real.

### 3b. Name: what not to do
Don't add "Home & Auto", "Insurance Agent Easley", "Best", or a phone number or town name to the name. Google's disallowed examples include taglines, store codes, phone numbers, URLs and location details. The name should match the office sign. Check that the sign at 114 NW Main St matches the GBP name.

### 3c. Draft business description (750-character limit; **needs Allstate/compliance review**; no rates or savings promised)
> Chad Kish: Allstate Insurance is a local Allstate agency at 114 NW Main St in downtown Easley, SC. We help families across Easley, Powdersville, Pickens, Piedmont, Anderson and Greenville protect their homes and vehicles, and we can review home and auto together as a bundle. We also help with renters, life, commercial, boat, golf cart and e-bike coverage. When you call, you talk to a local team that answers the phone and gets back to you within one business day. Quotes are free and no-obligation. Call (864) 859-3985 or stop by the office.

The "within one business day", "no-obligation" and "local team" wording comes from chadkishagency.com via business.md. **Remove golf cart and e-bike until section 2.5 is answered.** I left the years in business out until the 13 vs 15+ conflict is settled.

### 3d. Services (and matching Products)
Add each item as a custom service with a short, factual description. No prices and no "save X%". Suggested order:
1. Home insurance (homeowners)
2. Auto insurance
3. Home and auto bundle
4. Renters insurance
5. Life insurance (once licensing is confirmed)
6. Commercial / business insurance
7. Boat insurance (Lake Hartwell and Lake Keowee boaters)
8. Golf cart insurance (pending 2.5)
9. E-bike insurance (pending 2.5)

Use the same items as **Products** cards with a photo each. Point each card's button at the matching page once the on-page agent builds the niche pages (research.md section 6, item 2). Until then, point them at `chadkishagency.com/#services` with UTM `utm_content=product-<line>`.

Example description (Golf cart): "Coverage options for golf carts used in neighborhoods and on SC roads. Golf carts driven on public roads must be registered with SCDMV. Ask us how a golf cart is covered and whether it is covered under a homeowners policy." The SCDMV fact comes from research.md (firesafe.sc.gov source). **Compliance review needed.**

### 3e. Attributes (only add ones that are true; owner confirms each)
- Online appointments / Appointment required: whichever is accurate
- Wheelchair-accessible entrance, parking and restroom: check the building
- Languages spoken: only if staff speak them
- Identity attributes (e.g. veteran-owned, women-owned): only if true and if the owner wants them shown
- Don't select anything to "look complete"

### 3f. UTM-tagged website link (for call and visit tracking)
- If Allstate allows the agency's own site:
  `https://chadkishagency.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp&utm_content=website`
- If Allstate requires its agent page, add the same parameters to `https://agents.allstate.com/chad-kish-easley-sc.html`. Ask Allstate whether parameters are allowed and whether you can see analytics for that page at all.
- **Not verified:** whether chadkishagency.com has Google Analytics (GA4) installed. Without it, UTMs record nothing. Check in the site's `<head>` for a `gtag`/`G-` ID, or ask whoever set up the Netlify site.
- GBP **Performance > Calls** reports calls made from the profile. Note the last-30-day number in business.md each cycle.
- If a call-tracking number is ever used, it should be the **primary** GBP number, with 859-3985 as **additional**. That would conflict with the NAP plan (859-3985 everywhere), so don't add tracking numbers this cycle. Rely on GBP call metrics plus the UTM.

### 3g. Photos (Not verified what exists)
Add, in this order: (1) exterior with the sign readable from the street, (2) entrance, (3) interior/front desk, (4) Chad and team (names in the caption), (5) logo (if Allstate permits) and a cover photo, (6) local community photos the agency actually took. Then add 1–2 new real photos a month. No stock photos and no photos of the closed Hwy 153 office. The website note that the "Downtown Easley" photo actually shows the life-insurance sign suggests choosing a clearer exterior shot.

---

## 4. Prioritized checklist for the owner (do in this order; each needs your approval)

| # | Action | Where | Time |
|---|---|---|---|
| 1 | **Set holiday hours for Thanksgiving (11/26)** and the rest of the season | GBP > Edit profile > Hours > Special hours | 5 min |
| 2 | Switch primary phone to (864) 859-3985; move 222-3769 (and optionally 671-1117) to additional | GBP > Edit profile > Contact | 5 min |
| 3 | Check People and access; list every owner and manager (is Allstate or a vendor on it?) | GBP > Business Profile settings > People and access | 5 min |
| 4 | Ask Allstate the six questions in section 2 (name format, data sync, website URL, approvals, e-bike/golf cart, licensing) | Allstate field/marketing contact | email |
| 5 | Search Maps for a leftover Hwy 153 listing; if found, mark permanently closed | Google Maps | 10 min |
| 6 | Confirm hours and opening date; make GBP, website and schema match | Owner | 10 min |
| 7 | Read the current categories; set primary **Insurance agency**, secondary **Auto insurance agency**, **Home insurance agency** (if offered), **Life insurance agency** (if licensed); remove **Insurance broker** if present. Separate edit from #2 | GBP > Edit profile > Business category | 5 min |
| 8 | Add service areas: Easley, Powdersville, Pickens, Piedmont, Anderson, Greenville | GBP > Edit profile > Location > Service area | 5 min |
| 9 | Set the website link (UTM version) and the appointment link, once #4 answers the URL question | GBP > Edit profile > Contact | 5 min |
| 10 | Add services (3d) and the description (3c) after compliance review | GBP > Edit services / Edit profile | 20 min |
| 11 | Add true attributes (3e) | GBP > Edit profile > More | 5 min |
| 12 | Upload photos (3g) | GBP > Add photo | 20 min |
| 13 | Add Products cards (3d) | GBP > Edit products | 30 min |
| 14 | Check whether Q&A still shows; answer any open questions accurately | Your Maps listing | 5 min |
| 15 | Fill in the competitor category table (1a) and record your review count/rating and 30-day calls in business.md | Maps + GBP Performance | 20 min |

Afterwards: 3–5 days later, check the public listing to confirm each edit went live. If Google shows "Edits under review" or rejects an edit, appeal it in GBP (https://support.google.com/business/answer/13597551).

## Sources (all checked 2026-11-25)
- Google guidelines (names, practitioners, hybrid service areas, phones, categories): https://support.google.com/business/answer/3038177
- Google: edits and review: https://support.google.com/business/answer/3038311 ; appeals: https://support.google.com/business/answer/13597551
- Category names: https://www.gmbeverywhere.com/categories/insurance-agency-google-business-profile ; https://www.agencybloc.com/marketing/websites/best-practices-google-business-profile-formerly-google-my-business/ ; https://www.brightlocal.com/learn/google-business-profile/categories/
- Q&A retirement: https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html ; https://whitespark.ca/blog/with-google-qa-gone-you-need-a-maps-ask-a-question-strategy/ ; https://www.yext.com/blog/google-retiring-q-and-a-ai-driven-answers
- Listing fetch attempt (no content returned): https://www.google.com/maps?cid=16284229401897283561
- Agency facts: config/business.md; competitor and SC facts: outputs/2026-11-25/research.md
