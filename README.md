# Kish SEO/AEO Agents
AI agents that find what's holding back the agency in local search and AI answers, draft the fixes, and track the results, to get more inbound calls for Chad Kish: Allstate Insurance in Easley, SC.

**Status:** Live (weekly runs since Nov 2026)
**Live URL:** https://chadkishagency.com/ (website files live in the separate `chadkishagency-website` repo)
**Netlify site:** elegant-cat-c63545 (https://app.netlify.com/projects/elegant-cat-c63545; deploys from the `chadkishagency-website` repo, not this one)    **Supabase project:** none
**Stripe:** none     **Domain:** chadkishagency.com
**Dashboard:** Agency Growth Dashboard (private Claude artifact) https://claude.ai/artifact/FUDvstBvmPF1GsnrPrMi7d

Nothing is published automatically. Every output is a draft for the owner to approve.

## Run locally

### Option A: Claude Code (in use, no Python or API key)
Open this folder in Claude Code and ask:

> Use the orchestrator agent to run a full SEO/AEO cycle.

Or run one specialist, e.g. "Use the review agent". The agents live in `.claude/agents/` and have web search and page reading. Results go to `outputs/<date>/`.

The weekly cycle runs on GitHub (Option B below), so your computer doesn't need to be on. A scheduled Claude task on your computer runs monthly to update only the Google profile numbers and the dashboard (its prompt is outside this repo, in `~/.claude/scheduled-tasks/seo-aeo-weekly-cycle/SKILL.md`).

### Option B: GitHub Actions (runs without your computer)
See .github/workflows/: data-pull.yml (AI-visibility questions + Search Console, Mondays 6 AM ET) and weekly-cycle.yml (Claude cycle, Mondays 8 AM ET). Setup: SETUP.md.

### Website
The live website is in its own repo, `chadk71-commits/chadkishagency-website` (plain HTML and CSS at the repo root, no build step). Netlify publishes it automatically on every push to that repo's `main`. Nothing in this repo deploys the site. Agents write page drafts to `site/drafts/` here; once the owner approves a draft, it is copied into the website repo, which publishes it. `site/v4/` here is an old copy from Nov 26, 2026 and is not live.

## Folder layout
| Path | What it holds |
|---|---|
| `config/business.md` | Single source of truth for the agency's details. Every agent reads it first |
| `.claude/agents/` | The 11 agents |
| `data/` | CSVs that feed the dashboard: monthly Google profile numbers, scorecard, action plan |
| `outputs/<date>/` | Each run's reports and drafts |
| `memory/winning_patterns.md` | Lessons backed by measured results |
| `TODO.md` | Running to-do list (mirrored in the dashboard's action plan) |
| `site/v4/` | Old copy of the website (Nov 26, 2026), not live. Live files are in the `chadkishagency-website` repo. `site/original-2026-03-25/` is the pre-rebuild backup |
| `saas/docs/` | LocalCite product plan: positioning, PRD, architecture, risks, pilot log |
| `scripts/` | AI-visibility tracker and Search Console pull |
| `prompts/weekly-cycle.md` | Weekly cycle instructions |
| `config/prompt_panel.yaml` | AI-visibility question list |

## Docs
- Spec: docs/spec.md
- System summary: SUMMARY.md
- Decisions: docs/decisions.md (TODO: not started)
- Changelog: docs/changelog.md (TODO: not started)

## Notes
- Google often blocks automated fetching of Maps and Business Profile pages, so some numbers come back "Not verified". Check those by hand.
- `config/agents.yaml` and `config/tasks.yaml` are reference copies of the original prompts. `src/main.py` does not read them.
