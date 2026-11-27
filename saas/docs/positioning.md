# Positioning & Name Options (draft, 2026-11-25)

**What it is:** a weekly "AI + local search checkup" for a local business: one business profile as the source of truth, weekly checks of what AI engines and listings say about the business, a ranked to-do list, ready-to-approve drafts, and a results dashboard. Nothing public happens without a human click. Insurance agencies first.

**What it's based on:** the hand-run system for Chad Kish: Allstate Insurance (11 agents in `.claude/agents/` (project root), cycle 1 in `outputs/2026-11-25/seo_aeo_cycle.md`). Cycle 1 found the agency's site cited in 0 of 8 buyer-question checks, and 2 of 8 answers gave a wrong address (`data/scorecard.csv`). That gap ("AI repeats your dirty listing data") is the core pitch. It still needs 90 days of results before anyone sells on it (see risks doc).

## Name options
Quick web search on 2026-11-25 (one standard search each). **This is not a trademark clearance.** Before choosing, run a USPTO search (tmsearch.uspto.gov), check the domain, and check SC Secretary of State business names.

| Name | One-sentence positioning | What the search found |
|---|---|---|
| **LocalCite** | Get your local business cited correctly by AI answer engines, every week, with nothing going live without your OK. | No product or mark named "LocalCite" found. Closest: pending USPTO application **LOCAITE** (serial 99633220, filed 2026-02-04, Class 42, AI local business discovery software) ([trademarkdir](https://trademarkdir.com/trademark/locaite-99633220)). That's similar in sound and in the same class, so it's a real confusion risk to check. |
| **AnswerLocal** | Be the local answer when customers ask ChatGPT or Google "who's the best ___ near me." | No exact product found. The category is crowded: BrightLocal Local AI Visibility ([brightlocal](https://www.brightlocal.com/local-seo-tools/local-ai-visibility)), Local Falcon, Semrush, Vendasta, SE Ranking (coming soon). |
| **AgentCited** | AI visibility and compliant marketing drafts built for insurance agents, captive or independent. | No product found. Clearly insurance-focused, which helps sell to agents but limits later verticals. Note "agent" also reads as "AI agent." |
| **MainStreet Mentions** | A done-with-you weekly checkup that gets Main Street businesses mentioned in AI answers. | No exact product found. A Product Hunt launch titled "AI search visibility for Main Street" exists ([Product Hunt](https://www.producthunt.com/posts/1135319)); MentionedOn is a similar tool. |
| ~~CiteReady~~ | (dropped) | Already used by a Google Docs citation add-on with ~9K users ([Workspace Marketplace](https://workspace.google.com/marketplace/app/citeready/953662077328)). |

**Recommendation: LocalCite** as the company/product name, with "LocalCite Insurance Edition" as the first package. It's short, says the outcome (cited, locally), works beyond insurance, and no exact match turned up. Fallback: **AgentCited** if the founder only ever plans to serve insurance agents. Either way, clear LOCAITE first.

## Competitive notes (sourced, not exhaustive)
- **Big tools already track local AI visibility:** BrightLocal (released Aug 2026, covers ChatGPT, AI Overviews, AI Mode) ([release notes](https://help.brightlocal.com/hc/en-us/articles/38813340694162-August-2026-Release-Notes)); Local Falcon (8 AI platforms) ([FAQ](https://www.localfalcon.com/faq)); Semrush; Vendasta. Tracking alone won't stand out.
- **Appearify** (the founder's pilot vendor) says it focuses on making the business's own website a parseable source for AI ([appear-dashboard.pages.dev](https://appear-dashboard.pages.dev/solutions/local-businesses)). That's a staging-style domain; no independent reviews found. The overlap is direct (see risks doc).
- **Possible edge (hypothesis, not proven):** (1) vertical compliance: insurance-safe drafts with a licensed-approver gate; (2) fixes, not just scores: drafts of the exact copy, posts and review replies; (3) built and used by a working agent. Validate each with the first agency's results.

## 5 decisions before coding
1. Pick the name (LocalCite vs. AgentCited) after a USPTO search and LOCAITE review.
2. Insurance-only, or insurance first with a general local version later?
3. Which edge to lead with: compliance, done-for-you drafts, or price?
4. Who is the buyer: captive agents, independent agents, or both (the messaging differs)?
5. Is this a product he sells or a service he runs with software behind it for the first 5–10 clients?
