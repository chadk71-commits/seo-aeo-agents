# Website design plan for SEO + AEO (final merge: Claude + Grok), 2026-11-25

Status: ON HOLD until the owner says "build Phase 1". Nothing below is built yet.

## Already done (don't redo)
- InsuranceAgency schema with address, phone, hours, exact map pin and sameAs, deployed. Service pages reference it via @id.
- Answer-first opening, FAQ + FAQPage schema, sources and cross-links on all 4 service pages.
- Name, address and phone consistent across the site; sitemap.xml and robots.txt live.

## Step 1: Homepage session (~1–2 hrs, nothing needed from owner)
- **H1:** "Home & Auto Insurance in Easley, SC". Grok's alternative, "Home, Auto & Specialty Insurance in Easley, SC", is also fine; owner's choice. No "|" in the H1; the brand goes on the line below and in <title>.
- **Line under the H1:** "Chad Kish, Your Local Allstate Agent · Protecting What Matters Most"
- **Direct-answer intro:** Grok's 3 sentences.
- **FAQ high on the page + FAQPage schema:** Grok's 6 questions, plus a licensing question. Fixes:
  - Keep "Allstate 24/7" only if verified on allstate.com.
  - Use "We're licensed in SC, NC and GA".
  - Link the bundle, boat, golf cart and e-bike answers to their pages.
  - Schema text must match the visible text.
- **Sticky "Call (864) 859-3985" bar on phones.**
- **"Coverage" dropdown + full footer** (Grok's structure) with the 4 live pages now; add About, Claims, Auto and Home as they're built. Cheap to do in the same session.

## Step 2: Speed
- Compile Tailwind into one minified CSS file on all pages; remove the CDN script.
- Hero image: about 1200 px WebP/AVIF with responsive sizes, width/height set. Target mobile LCP (main content load time) under 2.5 s.

## Step 3: Measurement (~15–20 min, owner signs in)
- Google Search Console: verify the Netlify site, submit sitemap.xml.
- Privacy-friendly analytics (Plausible/Fathom) or GA4.
- UTM tags on quote/booking links (e.g., the Google profile booking link) so form leads show their source. Calls to 222-3769 already show Google calls.

## Step 4: Trust (needs owner photos and bio)
- About Chad Kish / Team page: photo, years, communities, licensed SC/NC/GA, real community involvement. Add Person schema.
- Show 4.5★ / 177 Google reviews with a link to the reviews; embedded Google Map in Contact; real badges only.

## Step 5: Careful expansion
- Claims help page, then dedicated Auto and Home pages.
- Renters, Life, Business, Umbrella only if the agency writes meaningful volume and Search Console shows demand.
- No thin town-swap pages.

## Later
- Breadcrumbs + schema; seasonal local guides (hail, winter driving, boating season).

## Off-site (biggest ongoing lever, both agree)
- Steady, compliant review requests after binding/renewal (outputs/2026-11-25/review.md).
- Finish name/address/phone cleanup: duplicate Google listing, Nextdoor, old Hwy 153 directory listings (TODO.md).
