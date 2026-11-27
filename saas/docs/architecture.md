# Architecture (draft, 2026-11-25)

## Stack for a solo founder (boring and managed)
- **App:** Next.js (TypeScript) on Vercel or Netlify (he already uses Netlify).
- **DB/Auth/Storage:** Supabase Postgres with Row-Level Security for tenant isolation, plus Supabase Auth.
- **Jobs:** a queue with scheduled + retryable steps (Inngest, Trigger.dev, or Supabase cron + a worker). The weekly run is a multi-step job, not a request.
- **LLM:** Claude API for analysis and drafts (the agent prompts already exist in `.claude/agents/` (project root)); engine-specific APIs for monitoring (below).
- **Billing later:** Stripe. Not needed for the friends-and-family pilot.

These vendors are a preference, not a requirement. All are swappable.

## Data model (multi-tenant; every row carries `tenant_id`, RLS enforced)
| Table | Key fields |
|---|---|
| `tenants` | id, name, plan, created_at |
| `users` / `memberships` | user_id, tenant_id, role (owner/staff/admin), `is_licensed`, license_state, license_number |
| `businesses` | id, tenant_id, vertical (insurance), captive_or_independent, carriers[] |
| `profiles` | business_id, version, NAP, hours, phones, service_area[], lines[], licenses[], approved_claims[], unknown_fields[]. **Versioned**; each run records which version it used |
| `listings` | business_id, source (GBP, Yelp, BBB, Nextdoor…), url, last_seen_nap, mismatch flags |
| `prompt_sets` / `prompts` | business_id, text, intent, city, active |
| `monitoring_runs` | id, business_id, profile_version, started/finished, status, cost_usd |
| `ai_answers` | run_id, prompt_id, engine, model, raw_answer, cited_urls[], mentioned, own_site_cited, nap_correct, competitors_named[], method (api/manual) |
| `metrics` | business_id, date, key (gbp_calls, google_reviews, …), value, source |
| `actions` | run_id, rank, title, why, owner, exact_change, measure, impact, effort, status |
| `drafts` | action_id, type (gbp_post/service_copy/review_reply), body, compliance_flags[], status |
| `approvals` | draft_id, approver_user_id, approver_license, decision, text_hash, attestation, decided_at |
| `audit_log` | tenant_id, actor (user or agent), event, entity, before/after, at. Append-only |

## Agent orchestration
The 11 hand-run agents become one pipeline job per business per week. Each step is a durable job step with stored inputs and outputs:
1. `load_profile`: refuse to run if the profile is mostly blank (same as `orchestrator.md` step 1).
2. `monitor` (parallel, per engine × prompt) writes to `ai_answers`; `listings_check` runs alongside.
3. `analyze`: the research, gbp-category, review, aeo, ai-mode, fan-out and deep-search agents. Each gets the profile, this run's answers and last run's outputs, and returns **structured JSON** (findings + sources) instead of free markdown.
4. `verify`: the orchestrator's reject/re-run check, plus a rule check that every number has a source URL or reads "Not verified."
5. `plan` produces the top-10 `actions`; `draft` runs the content-strategy, services and review agents.
6. `compliance_check`: deterministic phrase rules plus an LLM review against the Insurance Edition rules (prd.md). Results go to `drafts.compliance_flags`.
7. `analytics`: compare with prior runs, update the dashboard, notify the owner.

Nothing in this pipeline can publish. Publishing is a separate, human-triggered action (post-MVP: API calls that require an `approvals` row).

## AI engine monitoring: API vs. scraping (checked 2026-11-25)
| Engine | Official route | Notes / risk |
|---|---|---|
| ChatGPT | OpenAI Responses API `web_search` tool: $10 per 1K calls + tokens ([OpenAI pricing](https://developers.openai.com/api/docs/pricing)) | Users report bills that differ from the listed rate ([OpenAI forum](https://community.openai.com/t/heads-up-web-search-tool-billing-can-be-higher-than-you-expect-here-s-why/1236954)). |
| Perplexity | Sonar API (tokens + a request fee set by context size); separate Search API at $5 per 1K ([Perplexity pricing](https://docs.perplexity.ai/getting-started/pricing)) | Third-party sources say Sonar chat completions was deprecated, with support ending 2026-09-27 ([activepieces](https://www.activepieces.com/blog/perplexity-sonar-api-cost-per-search-2026-guide)). **Not verified**: check the Perplexity changelog. |
| Gemini | Gemini API "Grounding with Google Search": 5,000 prompts/month free (Gemini 3), then $14 per 1K queries ([Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing)) | Google's own pages disagree on per-prompt vs. per-query billing ([Google forum](https://discuss.google.dev/t/grounding-with-google-search-detailed-costing/183024)). |
| Claude | Anthropic web search tool: $10 per 1K searches + tokens ([Anthropic pricing](https://docs.claude.com/en/docs/about-claude/pricing)) | |
| **Google AI Overviews / AI Mode** | **No official API found.** | Google has said automated queries violate its terms ([SE Roundtable](https://www.seroundtable.com/google-warns-automated-queries-23135.html)). Google sued SerpApi in Dec 2025 over SERP scraping ([Google blog](https://blog.google/technology/safety-security/serpapi-lawsuit/)). Reports on the outcome conflict: claims dismissed ([SE Roundtable](https://www.seroundtable.com/google-ads-tests-blue-dotted-underlines-sitelinks-on-sponsored-listings-41731.html)) vs. suit amended ([SEJ](https://www.searchenginejournal.com/google-amends-serpapi-suit-with-content-licensing-terms/)). **Not verified.** |

**Caveat:** API answers with search tools are a *proxy* for what consumers see in the ChatGPT or Gemini apps, which add personalization, location and different models. The product should label these results "API check." Cycle 1 used web results as a proxy too, and said so.

**Recommendation for Google AIO/AI Mode in the MVP:** a guided manual check. The owner or founder runs 8 prompts in a browser and logs the results (the method in `ai-mode.md`). A licensed SERP vendor is an option only *after* a lawyer reviews its terms and the SerpApi case. Don't build a Google scraper. This draft doesn't cover Copilot, Grok or Meta AI.

## Google Business Profile API access
Prerequisites: a Google account, a Google Cloud project, a business website, and a legitimate business reason that isn't a prohibited use. Apply through the GBP API contact form ("Application for Basic API Access") using an email that is an owner or manager on a GBP. Review takes up to about 14 days. After approval, enable the Business Profile APIs. Approval only reaches profiles you already have access to, so each client must grant manager access or OAuth. Google can deactivate projects that break policy ([prerequisites](https://developers.google.com/my-business/content/prereqs), [policies](https://developers.google.com/my-business/content/policies)). The MVP doesn't need the API: metrics are entered by hand and drafts are pasted in by hand. Apply early anyway, because approval isn't guaranteed.

## Cost per client per weekly run (estimate; assumptions stated)
**Assumptions:** 20 prompts × 4 API engines = 80 searched answers, one search each (reasoning models may run several); about 5K tokens per answer; analysis and drafts take 11 agent steps at about 60K input / 8K output tokens each.
- **Search fees:** 20 × ($0.010 OpenAI + $0.010 Claude + $0.014 Gemini + about $0.005–0.014 Perplexity) ≈ **$0.80–1.00**. Gemini may cost $0 while inside the free tier.
- **Monitoring tokens:** 80 × 5K = 400K tokens, roughly **$0.50–2.00** depending on the models. **Not checked against live per-model rates.**
- **Analysis and drafts on Claude:** about 660K input / 88K output tokens. At an *assumed* $3/M input and $15/M output that's about **$3.30**. **Check current Sonnet pricing.** Prompt caching of the profile and agent prompts could cut this a lot.
- **Total: about $5–6 per client per week (about $20–25 a month)**, plus hosting of roughly $0–50 a month at pilot scale. Plan for 2× if searches multiply or a SERP vendor is added. Measure the real `monitoring_runs.cost_usd` for agency #1 before setting prices.

## 5 decisions before coding
1. **Stack:** Next.js + Supabase + a job queue, or reuse the CrewAI/Python code in `src/` (project root)?
2. **Engines:** which ones go in the MVP? Recommended: OpenAI, Gemini and Claude, with Perplexity only once its API status is confirmed.
3. **Google AIO/AI Mode:** manual (recommended), a vendor after legal review, or skip?
4. **GBP API:** apply now, and if so in whose name and for which entity?
5. **Cost ceiling:** what's the monthly limit per client (for example, cap runs at $X and drop to every other week when over)?
