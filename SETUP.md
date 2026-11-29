# Setup guide: what to do, step by step (plain language)

These files carry out the gap analysis. I couldn't push them to GitHub for you (this session has no
permission to write to your repos), so you copy them in. Two folders, two repos:

| Folder here | Goes into repo | What it adds |
|---|---|---|
| `seo-aeo-agents/` | chadk71-commits/seo-aeo-agents | Weekly AI-visibility check, Search Console pull, the weekly Claude cycle on GitHub's computers |
| `chadkishagency-website/` | chadk71-commits/chadkishagency-website | Automatic website checks on every change |

Easiest way to copy them in: on GitHub, open the repo → **Add file → Upload files** → drag the folder's
contents in (keep the folder structure, including `.github/workflows/`) → **Commit changes**.
If the upload screen hides the `.github` folder, use GitHub Desktop or ask Claude Code to copy the files and commit.

---

## Step 1: Website checks (no keys needed, do this first)
1. Upload `chadkishagency-website/scripts/` and `chadkishagency-website/.github/` into the website repo.
2. Open the repo's **Actions** tab. You'll see "Website checks" run. Green check = good, red X = click it to see what's wrong.
3. From then on, every change to the site is checked automatically: correct name/phone/address/map pin in the
   schema, the Search Console verification tag still there, no banned claims (multi-carrier, fake ratings,
   savings promises, the old Hwy 153 address), no broken links, sitemap matches the pages, pages stay small.
4. Weekly, it also runs Lighthouse speed checks on every page of the live site (fails under a score of 80).

Note: when the address, phone or map pin ever changes, update `scripts/site_facts.json` too, or the check will fail.

## Step 2: API keys (the "robot passes")
In the **seo-aeo-agents** repo: **Settings → Secrets and variables → Actions → New repository secret**.
Add the ones you want; engines without a key are simply skipped.

| Secret name | Where to get it | Needed for |
|---|---|---|
| `ANTHROPIC_API_KEY` | console.anthropic.com → API keys | Weekly Claude cycle + Claude answers |
| `OPENAI_API_KEY` | platform.openai.com → API keys | ChatGPT-style answers |
| `PERPLEXITY_API_KEY` | perplexity.ai → API settings | Perplexity answers |
| `GEMINI_API_KEY` | aistudio.google.com → Get API key | Gemini answers (Google-search grounded) |
| `GSC_SERVICE_ACCOUNT_JSON` | see Step 3 | Search Console numbers |

Then under the **Variables** tab, add the current model names (these change often, check each provider's docs):
`OPENAI_MODEL`, `PERPLEXITY_MODEL` (e.g. `sonar`), `GEMINI_MODEL`, `CLAUDE_MODEL`.

Set a monthly spending limit in each provider's billing page. Rough size of a run: 18 questions × 3 samples
× 4 engines = 216 questions a week. Check current per-call prices before turning on all four.

## Step 3: Search Console without signing in (service account)
1. Go to console.cloud.google.com → create a project (e.g. "kish-seo").
2. **APIs & Services → Library** → enable **Google Search Console API**.
3. **IAM & Admin → Service accounts → Create**. Name it "gsc-reader". No roles needed.
4. Open it → **Keys → Add key → JSON**. A file downloads. Keep it private.
5. In Search Console → **Settings → Users and permissions → Add user** → paste the service account's email
   (ends in `iam.gserviceaccount.com`) → permission **Restricted**.
6. Open the downloaded JSON in Notepad, copy everything, and save it as the secret `GSC_SERVICE_ACCOUNT_JSON`.
7. Delete the downloaded file from your computer.

## Step 4: Move the weekly cycle off your laptop
1. Upload everything in `seo-aeo-agents/` (`.github/`, `scripts/`, `config/prompt_panel.yaml`, `prompts/`).
2. Open your old desktop task's instructions (`~/.claude/scheduled-tasks/seo-aeo-weekly-cycle/SKILL.md`) and
   paste anything not already covered into `prompts/weekly-cycle.md`.
3. In the repo's **Actions** tab, open **Weekly data pull** → **Run workflow** to test. Then **Weekly SEO/AEO cycle** → **Run workflow**.
4. When both work, **change the desktop scheduled task to run monthly and update only the Google profile numbers
   and the dashboard** (GitHub's computers can't sign in to Google). Don't leave it running the whole weekly cycle,
   or the cycle will run twice.

What runs every Monday:
- 6 AM Eastern (11:00 UTC): **data pull** asks the 18 questions in `config/prompt_panel.yaml` 3 times per engine
  and saves results to `data/ai_answers.csv` and `data/ai_visibility_summary.csv` (with 95% ranges). It also saves
  Search Console numbers to `data/gsc-weekly.csv`.
- 8 AM Eastern (13:00 UTC; 9 AM in daylight time): **Claude cycle** reads that data, does the usual checks and drafts,
  and commits `outputs/<date>/weekly-report.md`. It never publishes anything.

## Step 5: Remove the untested Python version
Delete `src/main.py` and `requirements.txt` (GitHub keeps them in history). In the README, remove "Option B".
`.env.example` can stay but only needs the keys above.

## Changing the questions
Edit `config/prompt_panel.yaml`. **Change the `version` line** whenever you add, remove or reword questions,
so old and new results aren't compared as if they were the same test.

## Reading the results (plain language)
- **mentioned %**: how often AI answers named the agency.
- **site cited %**: how often they linked to chadkishagency.com.
- **wrong address %**: how often they gave the closed Hwy 153 address. This should go to 0 once the duplicate listing is closed.
- **range95**: the honest range. If this week's and last week's ranges overlap, the change may be just chance.
- These are API answers, which can differ from what people see in the ChatGPT app or Google's AI Overviews.
  Use them as a consistent trend line. Check Google's own numbers in Search Console's Generative AI report.

## If an AI engine fails (OpenAI 429, bad key, wrong model)
In **Actions → Weekly data pull → Run workflow**, set **mode** to:
- `preflight`: checks the key, billing and model with one tiny request (cheap) and stops. Start here.
- `models`: lists the OpenAI model IDs your key can use. Copy one into the `OPENAI_MODEL` variable.
- `full`: the normal run.

The log prints the provider's exact error code and message (keys are always hidden) and a fix:
- `insufficient_quota` / "exceeded your current quota": out of credits. Add prepaid credits at platform.openai.com → Billing. A ChatGPT subscription does not count.
- `rate_limit_exceeded`: a temporary limit. The script waits and retries automatically. If it keeps happening, set the variable `AI_CONCURRENCY` to `1`.
- `invalid_api_key` (401): re-create the key and re-save the secret with no spaces or quotes.
- `model_not_found` (404): fix `OPENAI_MODEL` using the `models` mode.

A billing, key or model error stops that engine at once (no more requests are sent) and the run turns red.
Answers already collected this week are kept: running it again only asks the missing questions.
Each run adds a row per engine to `data/ai_usage.csv` (requests, retries, tokens, web searches). To also see
estimated dollars, add repository Variables `OPENAI_PRICE_IN_PER_M`, `OPENAI_PRICE_OUT_PER_M`,
`OPENAI_PRICE_PER_SEARCH` (and the `CLAUDE_...` ones) from each provider's pricing page.
For lower cost, pick the provider's cheapest model that supports web search for `OPENAI_MODEL`.
