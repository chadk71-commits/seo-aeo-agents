# Kish SEO/AEO Agents

## What this is
An autonomous multi-agent system that improves local SEO and Answer Engine Optimization (AEO/GEO) to get more inbound calls for Chad Kish: Allstate Insurance (114 NW Main St, Easley, SC). The orchestrator runs specialist agents in a loop: research → optimize → measure → improve. Full spec: docs/spec.md

Core outcome: more homeowners with vehicles finding the agency through Google Search, the Map Pack, AI Overviews, AI Mode and Deep Search, then calling.

## Stack
- Claude Code subagents in `.claude/agents/` (primary; uses Claude Code's web search and page reading)
- Weekly cycle runs on GitHub (`weekly-cycle.yml`, Mondays); it has no Google sign-in, so it never edits `data/gbp-monthly.csv`. The dashboard's Google profile numbers are updated monthly by a task on the owner's computer (the old desktop task, now monthly and profile-only).
- Website: static HTML/CSS, no build step, in its own repo `chadk71-commits/chadkishagency-website` (files at the repo root). Netlify (elegant-cat-c63545) publishes it automatically on every push to that repo's `main`. `site/v4/` in this repo is an old copy (Nov 26, 2026) and is NOT live.
- Dashboard: private Claude artifact fed by the CSVs in `data/`
- GitHub Actions (`.github/workflows/`): `data-pull.yml` (AI-visibility questions + Search Console, Mondays 11:00 UTC) and `weekly-cycle.yml` (Claude cycle, Mondays 13:00 UTC). Scripts in `scripts/`, question list in `config/prompt_panel.yaml`, cycle prompt in `prompts/weekly-cycle.md`. Setup: SETUP.md
- No Supabase, Stripe or Resend

## Rules
- `config/business.md` holds the agency's real details. Never invent anything missing from it.
- Every number needs a source URL and date; anything unverifiable is labeled **Not verified**.
- Human review gate: nothing public changes (website deploy, Google Business Profile, posts, review replies) without the owner's explicit OK each time.
- Insurance compliance: no fake reviews, review gating or incentives; no rate or savings promises; no multi-carrier claims (captive Allstate agency); TCPA-safe outreach only. Never recommend spammy or black-hat tactics.
- Never remove the `google-site-verification` meta tag from the live site's `index.html` (chadkishagency-website repo), or from any draft of it.
- Google profile phones (set 2026-12-10, Allstate requirement): primary 864-859-3985, additional 864-222-3769 (sales line). Don't add 864-671-1117 to it. If the primary ever shows 222-3769 again, that is the stale state, not the target.
- Customer data on the dashboard is counts only, never personal information.
- Secrets live in env vars (`.env`, never committed), never in code or git.
- Prefer specific, data-backed recommendations; prioritize high-intent local calls (home + auto bundle).
- Log every cycle to `outputs/<date>/`, update `TODO.md` and `data/actions.csv`, and add measured wins to `memory/winning_patterns.md`.
- Page drafts go in `site/drafts/` in this repo, never straight into the chadkishagency-website repo. Once the owner approves a draft, it is copied into that repo.
- Small commits with clear messages.

## Execution order (orchestrator enforces)
1. Research competitors & local demand
2. GBP category & profile audit
3. Review velocity & response strategy
4. GBP posts & content calendar
5. Services & on-page optimization
6. AEO / GEO citation readiness
7. AI Mode optimization
8. Query fan-out mapping
9. Deep Search readiness (only if the cycle finds a major research-style gap)
10. Analytics & next-cycle prioritization

## Commands
- Run a cycle: in Claude Code, "Use the orchestrator agent to run a full SEO/AEO cycle." Outputs go to `outputs/<date>/`; review `seo_aeo_cycle.md`.
- Data pull locally: `pip install -r scripts/requirements-scripts.txt`, copy `.env.example` to `.env`, `python scripts/ai_visibility.py --dry-run` (no API calls) or without `--dry-run` for real
- Test: `python -m unittest discover -s tests` (also runs on GitHub as the "Tests" workflow; no API keys needed)
- Deploy website: only after owner approval, commit the approved files to the `chadkishagency-website` repo's `main` branch; Netlify publishes automatically. Pushing this repo does NOT deploy the site.

## Current status
- Done: 11 agents and first full cycle (Nov 25, 2026); website rebuilt (`site/v4/`: redesigned homepage, 4 service pages, privacy policy, schema, sitemap); Google profile optimized; Search Console verified; Jun–Nov baseline and Agency Growth Dashboard; weekly scheduled run; LocalCite plan in `saas/docs/`.
- Next: see `TODO.md` (top items: Allstate email about the duplicate Hwy 153 listing, approve Google post #1 by Dec 2, restart review requests, Claims and Auto/Home pages).
- Known issues: duplicate Google listing for the closed Hwy 153 office; old address on ~8 directories; the new GitHub Actions workflows are untested until API keys are added; unit tests cover only the data-pull scripts (none for the agents or website).
