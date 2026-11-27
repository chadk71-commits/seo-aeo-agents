# Risks & Open Questions (draft, 2026-11-25)
**Order matters:** settle A and B before writing any code or talking to prospects. This isn't legal advice. A and B need the actual contracts and possibly a lawyer.

## A. Appearify pilot: possible conflict (blocker)
- The founder is in a pilot with Appearify, which sells local AI visibility focused on the business's own website ([Appearify page](https://appear-dashboard.pages.dev/solutions/local-businesses)). LocalCite would compete with it directly.
- **What to check in the pilot terms, NDA or any click-through ToS:**
  - Confidentiality: did he receive non-public product info, roadmaps, pricing or methods?
  - Any non-compete or non-solicit clause.
  - Limits on reverse engineering or building "competitive products."
  - IP or feedback assignment: do ideas he shared now belong to Appearify?
  - How long these terms last after the pilot ends.
- **Clean-room rule until then:** build only from his own agency-system work in this project (dated 2026-11-25 and earlier) plus public sources. Don't use Appearify screens, outputs or docs. Keep this folder's history as evidence of independent origin.
- **Options:** finish or exit the pilot first, get written confirmation from Appearify, or get a lawyer's read.

## B. Allstate exclusive agency agreement: outside business (blocker)
- Captive agents work under the R3001 Exclusive Agency Agreement and related manuals and standards. Public sources describe the R3001 and say Allstate can end it on 90 days' notice for any reason ([agencychecklists](https://agencychecklists.com/2013/11/18/allstate-agency-contract-10619/)). **I couldn't find the outside-business terms publicly. Not verified.**
- **What to check in his agreement, the EA Manual and Agency Standards:**
  - Whether outside business activity needs approval or disclosure.
  - Whether he may sell services to *other* insurance agents, especially other Allstate agents or agents of competing carriers.
  - Use of Allstate names, marks, customer data or agency results in marketing. The case study cites his Allstate agency.
  - Time-commitment requirements.
  - Confidentiality of Allstate systems and data.
- Ask the field leader or compliance in writing, and keep the answer. Cycle 1 already left Allstate questions open (marketing pre-approval, GBP name format), so send them together.
- **If it's allowed:** use a separate LLC and a separate brand with no Allstate marks, keep Allstate customer data out of the product, and get a written OK for the case study.

## C. Validation plan: prove it on agency #1 before selling
- **Baseline (2026-11-25, from `data/scorecard.csv` and `data/gbp-monthly.csv`):**
  - 177 Google reviews at 4.5★, newest 63 days old
  - Site cited in 0 of 8 AI checks; wrong address in 2 of 8
  - 1 quote form in 90 days, and it was a test
  - 141–204 GBP calls a month, Jun–Oct 2026
- **Run the weekly loop for 90 days** (to about 2026-02-23). Log every action with its date so changes can be tied to results.
- **Success bar, fixed now before any results come in:**
  - Wrong-address answers drop to 0 of 8.
  - The agency's own site is cited in at least 2 of 8 checks in at least one engine.
  - Reviews per month beat the cycle-1 rate.
  - GBP calls are flat or up vs. the same months last year, if that data exists. Calls are seasonal, and Nov 2026 is a partial month.
- **Honest case study:** report the misses too, and don't claim causation without the dated action log. Allstate must approve before the agency is named (see B).
- **Then** onboard 3–5 friendly agencies, free or at cost, on the software version before any public launch or paid ads.

## Other risks
| Risk | Note / mitigation |
|---|---|
| Google AIO/AI Mode has no API, and scraping is risky | Manual checks in the MVP (see architecture.md). |
| API answers ≠ what consumers see in the apps | Label them as a proxy; spot-check by hand monthly. |
| Crowded market (BrightLocal, Local Falcon, Semrush, Vendasta) | Win on insurance compliance + ready drafts, or don't build. Test with prospects first. |
| Compliance incident in a client's public copy | Licensed-approver gate, phrase rules and audit log; terms make the approving client responsible for content; carry E&O/cyber insurance. |
| API prices or products change (e.g., Perplexity Sonar status) | One adapter per engine; record the cost of every run. |
| GBP API access not approved | The MVP doesn't depend on it. |
| Founder time (he runs a full-time agency) | Run it as a service for the first clients; hold scope to the 7 MVP features. |
| Client data (licenses, review text) | Keep PII to a minimum; no customer phone lists in the MVP. |

## 5 decisions the founder must make before coding
1. **Appearify:** after reading the pilot terms, continue the pilot, end it, or get written clearance? This blocks everything else.
2. **Allstate:** request written outside-business approval now? Which entity will own LocalCite?
3. **Validation bar:** adopt the 90-day success criteria above as the go/no-go test, fixed today?
4. **Pilot clients:** which 3–5 agencies (captive, independent, non-Allstate?), and free or at cost?
5. **Time and budget:** how many hours a week and dollars a month until the go/no-go date, and service-first or software-first?
