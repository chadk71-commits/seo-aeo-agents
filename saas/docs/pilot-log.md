# Pilot Log: Agency #1 (Chad Kish: Allstate Insurance, Easley SC)

Written by the weekly SEO/AEO run (this project) after each Monday cycle. One entry per week, newest at the bottom. Data source of truth: `data/gbp-monthly.csv` and `data/scorecard.csv` (never copied here).

Each entry has:
- **Numbers:** Google profile calls (latest full month), reviews and rating, days since newest review, AI checks showing the site / showing a wrong address, pages live.
- **Done by hand:** steps a person or Claude did manually (each is a feature the product would need to automate).
- **Broke or needed a human:** problems and decisions (e.g., Allstate reverting edits).
- **Time spent:** rough minutes of owner time and agent time.

---

## 2026-11-25: Baseline (cycle 1, set up by hand)
- **Numbers:** Google profile calls 1,004 (Jun–Nov), average 172/month Jun–Oct; 177 Google reviews at 4.5★; newest review ~63 days old; AI checks showing the site 0 of 8, wrong address 2 of 8; pages live 6.
- **Done by hand:** competitor research; Google profile edits (description, 12 services, category, website, booking link) through Chrome; website rebuilt and uploaded to Netlify by drag-and-drop (schema, 4 service pages, FAQ, speed, privacy policy); Search Console verified and sitemap submitted; Google profile monthly numbers read by hovering each chart point; dashboard built.
- **Broke or needed a human:** duplicate Google listing for a closed office (owner not a manager; needs Allstate); Allstate previously reverted the profile phone; Nextdoor page showing another agent's contact details; homepage had false or unsourced claims (multiple carriers, 4.9★, BBB A+, placeholder license numbers).
- **Time spent:** one long working session (owner present throughout for approvals and sign-ins).

## 2026-11-30: Week 1 (first automatic Monday run on GitHub)
- **Numbers:** Google profile calls 141 in Oct 2026, the latest full month (data/gbp-monthly.csv; Nov 2026 is partial at 144). Reviews 177 at 4.5★, last recorded 2026-11-25, not rechecked: the GitHub run has no Google sign-in. AI checks, new method from 2026-11-29 (15 non-brand questions × 3 tries per engine): ChatGPT names the agency in 8.9% of answers (range 4–21%) and Claude in 15.6% (8–29%). Neither engine cited the site (0%, range 0–8%). Neither gave the wrong 4891 Hwy 153 address on non-brand questions (0%). On brand questions, Claude gave the wrong address 1 time in 9. Pages live: 6 (sitemap, 2026-11-30).
- **Done by hand:** none by the owner. The agent checked Nextdoor, Yellow Pages and this week's event dates one page at a time, and drafted the Claims page and three posts.
- **Broke or needed a human:** the Nextdoor fix didn't stick (still another agent's phone and email). A second Yellow Pages listing shows a wrong street (123 NE Main St). Yelp and the Allstate agent page block automated checks (403). Search Console isn't connected to the weekly run yet, so there are no search numbers. On 11-29 the first data pull failed for both engines and the second failed for ChatGPT (429 Too Many Requests). Later runs worked, so the product needs rate-limit handling and the ability to resume a failed run (the script now resumes).
- **Time spent:** owner 0 min. Agent: one automated run.

## 2026-12-01: Week 1, second run (Tuesday catch-up)
- **Numbers:** unchanged from 2026-11-30. The newest data pull (run 20261130T2358Z) made only 2 API calls per engine and re-scored the same 11/30 answers, so no new AI-answer measurements exist yet. Unbranded: ChatGPT names the agency in 8.9% of answers (range 4–21%) and Claude in 15.6% (8–29%). Site cited 0% (0–8%) on both. Wrong address 0% (0–8%). Google profile: Oct 2026 = 141 calls (data/gbp-monthly.csv). Reviews last recorded 177 at 4.5★ on 2026-11-25 (not rechecked). Pages live: 6 (sitemap, 2026-12-01).
- **Done by hand:** the agent rechecked the site (all 6 sitemap URLs return 200, verification tag present), Nextdoor and Yellow Pages one page at a time, and drafted the Claims help page that the 11/30 run had reported but not saved.
- **Broke or needed a human:** the 11/30 run's report listed a file that didn't exist; the product needs a check that every output it mentions actually exists (now part of the cycle prompt). BBB's agency profile URL returned 404 to the page reader. allstate.com claim pages timed out, so the Claims draft names no claims phone number; it points to the ID card, app and office instead. Nextdoor and Yellow Pages #546842635 are still wrong.
- **Time spent:** owner 0 min. Agent: one automated run.

## 2026-12-08: Week 2 (Monday run on GitHub)
- **Numbers:** AI checks from run 20261208T0024Z (15 non-brand questions × 3 tries per engine). ChatGPT names the agency in 6.7% of answers (range 2–18%; was 8.9%) and Claude in 24.4% (14–39%; was 15.6%). The ranges overlap, so that's no real change. Site cited 0% (0–8%) on both. Wrong 4891 address 0% (0–8%) on non-brand questions and 0 of 9 on brand questions (Claude was 1 of 9 last week; the ranges overlap). The source both engines cite most is agents.allstate.com (30 cited links), and chadkishagency.com is cited 0 times. The agency is named only on bundle, "Allstate vs State Farm" and "just moved" questions, and never on niche (golf cart, e-bike, boat) or other-town questions. Google profile: Oct 2026 = 141 calls (data/gbp-monthly.csv; Nov partial). Reviews last recorded 177 at 4.5★ on 2026-11-25 (not rechecked). Search Console isn't connected. Pages live: 6 (sitemap, all 200 on 2026-12-08).
- **Done by hand:** the agent checked the site, Nextdoor and both Yellow Pages listings one page at a time. It looked up the Easley parade date (still not published) and checked post sources (Clemson HGIC verified; SCDPS page 404). It drafted the Auto insurance page and posts 3–6.
- **Broke or needed a human:** Nextdoor and both Yellow Pages listings are still wrong (3rd week). Yelp and the Allstate agent page return 403, and BBB search needs JavaScript, so all stay Not verified. An official source page (SCDPS) went 404, so the product needs a fallback when a source disappears. The data pull used about 1.07M tokens and 107 web searches for ChatGPT, and 0.92M tokens and 69 web searches for Claude (data/ai_usage.csv, run 20261208T0024Z). Prices are not set, so there is no cost estimate, so cost tracking is a needed feature.
- **Time spent:** owner 0 min. Agent: one automated run.
