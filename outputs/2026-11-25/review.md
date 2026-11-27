# Review Analysis & Response Strategy (cycle 2026-11-25)

Agent: review. Client: Chad Kish: Allstate Insurance, 114 NW Main St, Easley SC 29640, (864) 859-3985.
Inputs: `config/business.md`, `outputs/2026-11-25/research.md`. All web checks below were done 2026-11-25.

**Nothing here goes live without human approval.** Every template needs a check by the owner and, where flagged, by Allstate compliance or counsel.

## 0. Limits (read first)
- **Our Google review count, rating and velocity are unknown.** The field in `config/business.md` ("Google reviews (count / average rating)") is blank, and Google Maps cannot be fetched. I have not guessed it. Get it from the GBP dashboard or by opening https://maps.google.com/?cid=16284229401897283561 and reading the number under the name.
- **Map Pack top 3: Not verified** (research.md, section "Method and limits"). In its place I compare against the three competitors with the largest self-reported Google review counts near Easley. Swap in the real Map Pack top 3 once someone checks by hand.
- **Competitor counts are self-reported.** They come from the "on Google" badge on each competitor's own site, not from Maps. Treat them as **Not verified on Google Maps** until checked by hand.
- **Competitor velocity: Not verified.** The competitor /reviews pages show a hand-picked set of reviews, not the full stream, so the dates there show recent activity but can't give a monthly rate. To check by hand, open each listing on Google Maps, sort by "Newest", and count the reviews from the last 30, 60 and 90 days.

## 1. Review gap

### 1a. Comparison table

| | Google count | Google rating | Recent activity seen | Source (checked 2026-11-25) |
|---|---|---|---|---|
| **Chad Kish: Allstate (us)** | **_____ (unknown, fill in)** | **_____** | **_____ in last 30 days** | GBP dashboard (owner to fill) |
| Johnny Harvin, State Farm (Powdersville) | 224 (self-reported) | 4.9 | Newest shown on site: Oct 23, 2026; 6 shown between Feb and Oct 2026 | https://www.johnnyharvin.com , https://www.johnnyharvin.com/reviews |
| Sara Turgeon, State Farm (Pickens) | 184 (self-reported) | 4.9 | Newest shown: Sep 1, 2026; 7 shown between Feb and Sep 2026 | https://www.saraturgeon.com , https://www.saraturgeon.com/reviews |
| Daniel Crosby, State Farm (Easley, 630 Powdersville Rd) | 76 (self-reported) | 4.9 | Newest shown: Sep 30, 2026; 3 shown in September 2026 | https://www.thecrosbyagency.com/reviews |
| *Reference:* Meg Boyles, State Farm (Easley) | 26 (self-reported) | 4.3 | Not checked this cycle | https://www.megboyles.com (per research.md) |
| *Reference, not Google:* Chad Kish on experience.com | 151 | 4.46 (80% 5-star, 10% 1-star) | Newest review shown on the page: Oct 6, 2024 | https://www.experience.com/reviews/chad-7312150 |

Note: the experience.com reviews do not count toward Google. They still show that customers will leave reviews when asked. The newest one visible is from October 2024, so the request habit appears to have stopped (**Not verified**: the page may show only a subset).

### 1b. The math (6-month goal)

Definitions:
- `C` = competitor's Google review count today
- `v` = competitor's reviews gained per month (**Not verified**; count it on Maps)
- `O` = our Google review count today (**unknown, fill in**)
- `N` = reviews per month we need to gain to match that competitor in 6 months

Formula, with competitor growth during the 6 months included:

`N = (C + 6v − O) / 6`

If `v` is not yet known, the simpler version is a floor (the real need is higher if the competitor keeps growing):

`N_min = (C − O) / 6`

With the competitor numbers filled in and ours left blank:

| Target | Floor: `(C − O) / 6` | With growth: `(C + 6v − O) / 6` |
|---|---|---|
| Harvin | `(224 − ____) / 6` | `(224 + 6v − ____) / 6` |
| Turgeon | `(184 − ____) / 6` | `(184 + 6v − ____) / 6` |
| Crosby | `(76 − ____) / 6` | `(76 + 6v − ____) / 6` |

**WORKED EXAMPLE ONLY. These are made-up inputs, not our real numbers.** Suppose `O = 40` and each competitor gains `v = 2` per month:
- Harvin: (224 + 12 − 40) / 6 = 196 / 6 = **32.7 per month** (floor without growth: 184 / 6 = 30.7)
- Turgeon: (184 + 12 − 40) / 6 = 156 / 6 = **26.0 per month** (floor: 144 / 6 = 24.0)
- Crosby: (76 + 12 − 40) / 6 = 48 / 6 = **8.0 per month** (floor: 36 / 6 = 6.0)

How to read it: Crosby is the realistic first target, because he is the closest State Farm office in Easley. Harvin and Turgeon are probably a 12-month goal, not a 6-month one. Redo the math with the real `O` and `v` before setting any target.

A sanity check on the target: monthly asks needed ≈ `N ÷ response rate`. The response rate is **Not verified** for this agency, so measure it. Log how many customers are asked each month and how many reviews arrive, then divide.

Rating: Google shows the average to one decimal. Competitors sit at 4.9, so a steady flow of honest reviews from every customer matters more than any single review. Do not chase only 5-star reviews (see section 3).

## 2. Themes customers praise or complain about

From the review text on competitor /reviews pages and experience.com, checked 2026-11-25. These are paraphrases.

| Theme | Competitors (State Farm sites) | Us (experience.com, 2024 reviews) | What to do |
|---|---|---|---|
| **Named staff** | The biggest single pattern. Harvin's reviews name Tim most often, plus Ron, Don and Sierra. Turgeon's name Naomi, Kristine, Rose, Nikki, Evan and Kim. Crosby's name Dawn, Tommy, Michelle, Joan and Julie. | Chad is praised by name once. One 1-star review names a staff member. | Each team member asks their own customers, so reviews naturally name them. Never script the wording. |
| **Responsiveness** | Common praise: quick replies, available, explains clearly, "walk in without an appointment" (Crosby), boat insured "in under an hour" (Crosby). Complaints: unanswered calls and texts for months (Turgeon); "dropped the ball" while short-staffed (Crosby, 2024). | Praise: always helpful with questions. Complaint: a 3-day wait for a promised roof tarp during a claim. | Ties straight to our stated edge, "response within 1 business day" (business.md). Ask right after a fast, good interaction. |
| **Claims help** | Rare but strong: Crosby's Dawn walked a customer through a home claim after a drunk driver hit the house. One Turgeon reviewer was unhappy with a roof appraisal. | Complaint about claim follow-through (tarp delay). | Ask after a claim is **resolved**, not while it is open. Claims handling is partly the carrier's; respond without discussing the claim (section 4). |
| **Savings / price** | Harvin's most common praise is lower rates after switching; one names a renters + auto bundle. Crosby's reviewers cite savings. | One says price compares well. One complains a rate rose without notice or explanation. | Do not write responses that promise or repeat savings figures. A renewal check-in call that explains rate changes may head off the "no notice" complaint. |
| **Bundle / multiple policies** | Mentioned, but seldom as "bundle savings". Reviewers value having home, auto and business in one place. | Not mentioned. | Fits our primary keyword (home + auto bundle). Responses can mention the service once, naturally. |
| **Long-term relationship** | Turgeon: long-time family client. | One customer with Allstate 30+ years; "family-like" service. | Ask long-time customers at renewal. |
| **Policy cancellations / mistakes** | Turgeon: two complaints about policies canceled or mishandled; one got no public reply. | Not seen. | Answer every negative review within 1 to 2 business days. An unanswered 1-star review is the worst look. |

Competitor response habit: Crosby and Harvin publicly replied to their 1-star reviews; one of Turgeon's did not get a reply. Whether competitors reply to positive reviews is **Not verified** (check on Maps).

## 3. Review-request process (follows Google policy)

### Rules that don't bend
1. **Ask every customer at the trigger moments. No gating.** Don't run a "how did we do, 1 to 5?" screen that sends happy people to Google and unhappy people to a private form. Don't pick who to ask by who seems happy. Google's policy prohibits discouraging negative reviews or soliciting only positive ones. Check the current wording at https://support.google.com/contributionpolicy/answer/7400114 and https://support.google.com/business/answer/3474122 (**Not verified this cycle**: I didn't fetch them; confirm before rollout).
2. **No incentives.** No gift cards, drawings, discounts, donations-per-review or "thank-you" gifts tied to a review, whether for customers or staff. Don't pay staff bonuses per review either; track asks, not reviews.
3. **No reviews from staff, family, or the agency's own devices.** Never ask customers to write the review in the office on an agency tablet (same IP and device can get reviews filtered).
4. **Never suggest wording or star ratings.** Just ask for honest feedback.
5. **One platform per request.** The Google link is primary. If Allstate requires experience.com surveys, keep those separate and never route people by satisfaction (that is gating too). **Flag for Allstate compliance:** confirm whether Allstate has rules on agents asking for Google reviews and on text messaging.
6. **No policy or claim details** in any request or reply.

### Trigger moments (ask everyone who hits one)
| Trigger | When to send | Channel |
|---|---|---|
| New policy bound (home, auto, bundle, boat, golf cart, e-bike) | 3 to 7 days after binding, once ID cards and documents are in hand | Email, plus text if the customer has given a mobile number for texts |
| Claim resolved and closed | 7 to 14 days after the claim is closed, never while it's open | Email, or a personal call followed by email |
| Renewal review completed | Right after the renewal call or meeting | Email or text |
| Service win (same-day ID card, coverage question answered, policy change) | Same day | Text or email |

Frequency cap: at most **one request plus one reminder per customer per 12 months**. If they don't respond, stop.

### Setup steps (owner)
1. Get the GBP review link: GBP dashboard > "Ask for reviews" (or "Get more reviews") > copy the short link. Paste it in the `[REVIEW LINK]` spots below. Use only Google's own link (**Not verified** that this menu name is current).
2. Keep a simple tracker: date asked, trigger, channel, staff member, review posted (Y/N). This gives the real response rate for the section 1b math.
3. Reply to every review within 2 business days (section 4).
4. Each cycle, record our Google count and reviews in the last 30 days in `config/business.md` under "Current numbers".

### TCPA and texting safeguards (flag for counsel)
- **Text only existing customers who gave us their mobile number and agreed to texts** (for example, a checkbox on the application or service form). If there's no record of consent, use email or ask in person.
- **Send texts one-to-one by a staff member**, not through a bulk or autodialed platform, unless counsel has approved that platform and the consent language.
- **Identify the agency** in every text and **include opt-out language** ("Reply STOP to opt out"). Honor opt-outs by any reasonable means (a "stop", "no more texts" or a phone request) right away, and record them. The FCC has tightened revocation rules; counsel should confirm the current deadline for honoring opt-outs (**Not verified**).
- **Send only between 8 a.m. and 9 p.m. local time**, and check the SC Telephone Privacy Protection Act with counsel (**Not verified** whether it applies to texts to existing customers).
- **No marketing content** in the review text: no quotes, no offers, no cross-sell.
- Don't text anyone on the agency's internal do-not-contact list.

### Request templates

All templates: no incentives, no suggested wording or stars, no policy or claim details. Fill-ins in [brackets].

**Text A: after binding** (existing customer, text consent on file)
> Hi [First name], this is [Staff name] at Chad Kish: Allstate Insurance in Easley. Thanks for choosing us! If you have a minute, we'd appreciate an honest Google review of your experience: [REVIEW LINK]. Questions? Call (864) 859-3985. Reply STOP to opt out of texts.

**Text B: after a claim is closed**
> Hi [First name], it's [Staff name] at Chad Kish: Allstate Insurance. We hope everything is back to normal. If you're willing, an honest Google review of how our office helped would mean a lot: [REVIEW LINK]. We're at (864) 859-3985 anytime. Reply STOP to opt out.

**Text C: after a renewal review or service call**
> Hi [First name], [Staff name] from Chad Kish: Allstate Insurance here. Thanks for your time today. If you'd share an honest Google review of our office, here's the link: [REVIEW LINK]. Reply STOP to opt out of texts.

**Text D: single reminder** (only if no response after 5 to 7 days; then stop)
> Hi [First name], [Staff name] at Chad Kish: Allstate Insurance. Just a quick reminder in case you'd like to leave a Google review: [REVIEW LINK]. No worries if not. Reply STOP to opt out.

**Email 1: after binding**
> Subject: Thanks from Chad Kish: Allstate Insurance
>
> Hi [First name],
>
> Thank you for choosing our office. Your documents should be in hand by now, and if anything looks off, call us at (864) 859-3985.
>
> Reviews help other families in the Upstate find a local agent. If you have a minute, we'd appreciate an honest review on Google, good or bad:
> [REVIEW LINK]
>
> Thank you,
> [Staff name]
> Chad Kish: Allstate Insurance
> 114 NW Main St, Easley, SC 29640 | (864) 859-3985
>
> *[Footer: to stop getting these emails, reply "unsubscribe" or call us.]*

**Email 2: after a claim is closed**
> Subject: Checking in from our Easley office
>
> Hi [First name],
>
> We hope things are back to normal. If there's anything else we can help with, call us at (864) 859-3985.
>
> If you're willing, we'd value an honest Google review of how our office supported you:
> [REVIEW LINK]
>
> Thank you,
> [Staff name], Chad Kish: Allstate Insurance

**Email 3: after a renewal review**
> Subject: Thanks for your time
>
> Hi [First name],
>
> Thanks for reviewing your coverage with us. If you'd share an honest Google review of our office, here's the link:
> [REVIEW LINK]
>
> [Staff name], Chad Kish: Allstate Insurance | (864) 859-3985

**In-person / phone script** (works for everyone, no screening)
> "One favor: we're a local office and reviews help people find us. If you're willing, I can text or email you our Google link, and an honest review, good or bad, helps us. Would text or email be better?" *(Text only if they say yes and it's recorded.)*

**Email compliance note:** these are transactional and relationship messages to existing customers, but include the agency's physical address and an unsubscribe option anyway (CAN-SPAM good practice; counsel to confirm).

## 4. Response templates

Rules for every reply:
- **Never confirm or mention** a policy, claim, coverage, premium, rate, vehicle, property, date or any account detail, even if the reviewer mentioned it. Don't confirm that the reviewer is a customer beyond thanking them.
- Mention the service and/or town **at most once per reply**, naturally (a few templates use none, which is fine).
- No promises of rates, savings or coverage outcomes.
- Negative replies move the conversation offline to (864) 859-3985.
- Reply within 2 business days. Use the reviewer's first name only if it's shown on the review.
- Rotate variations; don't paste the same text on every review.
- Sign as "Chad" or "[Staff name], Chad Kish: Allstate Insurance".

### 5-star
1. > Thank you, [First name]! We're glad the experience was a good one. It's a pleasure being your local agency here in Easley. Reach out anytime you need us. – Chad
2. > [First name], thanks so much for taking the time to write this. [Staff name] will be glad to hear it. Whenever you have a question about your home and auto coverage, we're a phone call away. – Chad Kish: Allstate Insurance
3. > We really appreciate this, [First name]. Helping neighbors is why we do this work. Thanks for trusting our team, and don't hesitate to call if anything comes up. – Chad

### 4-star
1. > Thanks for the kind review, [First name]. We're glad it went well, and we're always looking for ways to be even better. If there's anything we could have done differently, please call me at (864) 859-3985. – Chad
2. > [First name], thank you for the feedback and for choosing our Easley office. We'd love to hear what would make it a 5-star experience next time, so feel free to call us anytime. – Chad Kish: Allstate Insurance
3. > We appreciate you taking the time to share this, [First name]. Your feedback helps our team improve. If anything is still on your mind, we're at (864) 859-3985. – [Staff name]

### 3-star
1. > Thank you for the honest feedback, [First name]. It sounds like we didn't fully meet your expectations, and I'd like to understand why. Please call me directly at (864) 859-3985. – Chad
2. > [First name], we appreciate you letting us know. We want every visit to our office to be a good one, and it sounds like this one fell short. I'd welcome a call at (864) 859-3985 so we can talk it through. – Chad Kish: Allstate Insurance
3. > Thanks for sharing this, [First name]. We take feedback like yours seriously and use it to improve. If you're open to it, please reach out at (864) 859-3985 so we can make things right. – Chad

### Negative (1 to 2 stars)
1. > [First name], I'm sorry to hear about your experience. This isn't the standard we hold ourselves to. For privacy reasons we don't discuss account details here, but I'd like to talk with you directly. Please call me at (864) 859-3985. – Chad Kish
2. > Thank you for bringing this to our attention, [First name]. I'm sorry we let you down. To protect your privacy we can't go into specifics online. Please call our office at (864) 859-3985 and ask for me so we can look into it. – Chad
3. > [First name], I'm sorry for the frustration. Every customer deserves prompt, clear help, and I want to understand what happened. Please reach me at (864) 859-3985 so we can talk privately. – Chad, Chad Kish: Allstate Insurance

**If the review isn't from a customer, looks fake, or contains a policy violation** (hate speech, personal info, conflict of interest): don't argue in public. Reply with negative template 1 or 2 if appropriate, and report it in GBP (Reviews > ⋮ > Report review). Never ask a customer to remove or change a review in exchange for anything.

**If a reviewer mentions their own claim or policy details**, still don't repeat or confirm any of it. Use the negative templates as written.

## 5. Compliance flags for human review
- Allstate compliance: confirm agents may ask for Google reviews by text and email, whether approved templates or a required disclaimer exist, and how this fits with experience.com surveys.
- Counsel: confirm the text consent language, opt-out handling time, the 8 a.m. to 9 p.m. window, and whether the SC Telephone Privacy Protection Act applies.
- Owner: confirm who signs replies (Chad or staff) and fill in `[REVIEW LINK]`.
- No template promises rates, savings or coverage outcomes.

## 6. What the human needs to do next
1. Fill in our Google review count, rating and reviews in the last 30 days in `config/business.md`, then redo section 1b with the real numbers.
2. On Google Maps, verify the competitor counts (Harvin 224, Turgeon 184, Crosby 76) and count each one's reviews in the last 30, 60 and 90 days to get `v`.
3. Check the Map Pack top 3 by hand (research.md open item) and swap the comparison set if it differs.
4. Get the GBP review link, approve the templates, and start asking every customer at each trigger moment.
5. Reply to every existing unanswered Google review using section 4 (count of unanswered reviews: **Not verified**).

## Sources (all checked 2026-11-25)
- https://www.johnnyharvin.com and https://www.johnnyharvin.com/reviews (4.9 / 224, review dates and themes)
- https://www.saraturgeon.com and https://www.saraturgeon.com/reviews (4.9 / 184, review dates and themes)
- https://www.thecrosbyagency.com/reviews (4.9 / 76, review dates and themes)
- https://www.megboyles.com (4.3 / 26, via research.md)
- https://www.experience.com/reviews/chad-7312150 (4.46 / 151, star distribution, themes, newest shown Oct 6, 2024)
- `outputs/2026-11-25/research.md` and `config/business.md`
- Google policy pages (not fetched this cycle; confirm the current wording): https://support.google.com/contributionpolicy/answer/7400114 , https://support.google.com/business/answer/3474122
