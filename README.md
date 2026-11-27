# Kish SEO/AEO Agents
AI agents that find what's holding back the agency in local search and AI answers, draft the fixes, and track the results, to get more inbound calls for Chad Kish: Allstate Insurance in Easley, SC.

**Status:** Live (weekly runs since Nov 2026)
**Live URL:** https://chadkishagency.com/ (website built from `site/v4/`)
**Netlify site:** elegant-cat-c63545 (https://app.netlify.com/projects/elegant-cat-c63545; linked to this repo: every push to `main` that changes `site/v4/` publishes it)    **Supabase project:** none
**Stripe:** none     **Domain:** chadkishagency.com
**Dashboard:** Agency Growth Dashboard (private Claude artifact) https://claude.ai/artifact/FUDvstBvmPF1GsnrPrMi7d

Nothing is published automatically. Every output is a draft for the owner to approve.

## Run locally

### Option A: Claude Code (in use, no Python or API key)
Open this folder in Claude Code and ask:

> Use the orchestrator agent to run a full SEO/AEO cycle.

Or run one specialist, e.g. "Use the review agent". The agents live in `.claude/agents/` and have web search and page reading. Results go to `outputs/<date>/`.

A scheduled Claude task also runs every Monday at about 8 AM while the Claude desktop app is open. Its prompt lives outside this repo, in `~/.claude/scheduled-tasks/seo-aeo-weekly-cycle/SKILL.md`.

### Option B: Python / CrewAI script (built, not installed)
Needs Python 3.10-3.13 and an Anthropic API key (billed separately from a Claude subscription).

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env   # then fill it in
python src/main.py
```

Add a `SERPER_API_KEY` to `.env` so agents can search Google. Results go to `outputs/<date>/seo_aeo_cycle.md`.

### Website
`site/v4/` is plain HTML and CSS with no build step. Open `site/v4/index.html` in a browser to preview. Netlify is linked to this repo (base and publish directory `site/v4`, branch `main`, no build command), so any push to `main` that changes `site/v4/` goes live automatically. Pushes that touch only other folders do not redeploy the site. Keep website drafts on a separate branch, or outside `site/v4/`, until the owner approves them; merge to `main` only to publish.

## Folder layout
| Path | What it holds |
|---|---|
| `config/business.md` | Single source of truth for the agency's details. Every agent reads it first |
| `.claude/agents/` | The 11 agents |
| `data/` | CSVs that feed the dashboard: monthly Google profile numbers, scorecard, action plan |
| `outputs/<date>/` | Each run's reports and drafts |
| `memory/winning_patterns.md` | Lessons backed by measured results |
| `TODO.md` | Running to-do list (mirrored in the dashboard's action plan) |
| `site/v4/` | Live website files. `site/original-2026-03-25/` is the pre-rebuild backup |
| `saas/docs/` | LocalCite product plan: positioning, PRD, architecture, risks, pilot log |
| `src/main.py` | Optional CrewAI version |

## Docs
- Spec: docs/spec.md
- System summary: SUMMARY.md
- Decisions: docs/decisions.md (TODO: not started)
- Changelog: docs/changelog.md (TODO: not started)

## Notes
- Google often blocks automated fetching of Maps and Business Profile pages, so some numbers come back "Not verified". Check those by hand.
- `config/agents.yaml` and `config/tasks.yaml` are reference copies of the original prompts. `src/main.py` does not read them.
