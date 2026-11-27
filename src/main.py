"""
SEO / AEO Multi-Agent System for an insurance agency (CrewAI, hierarchical).

Flow: research -> GBP categories -> reviews -> posts -> services -> AEO
      -> AI Mode -> fan-out -> Deep Search -> analytics.

Changes from the original download:
- Uses a current Claude model (override with CLAUDE_MODEL in .env).
- The orchestrator is the real manager (manager_agent), not a spare worker.
- CrewAI memory is off by default: it needs an OpenAI key for embeddings.
- Reads GBP_URL / COMPETITOR_GBP_URLS / WEBSITE_URL and config/business.md.
- Feeds memory/winning_patterns.md into the run.
- Gives agents web search (SERPER_API_KEY) and page reading if crewai-tools is
  installed; without them, agents must mark facts "Not verified".
- Writes a dated, UTF-8 report to outputs/.
"""

import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

if not os.getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("ANTHROPIC_API_KEY is missing. Copy .env.example to .env and fill it in.")

claude_llm = LLM(
    model=f"anthropic/{os.getenv('CLAUDE_MODEL', 'claude-sonnet-5-5')}",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.2,
)

# ---- Optional web tools -------------------------------------------------------
web_tools = []
try:
    from crewai_tools import ScrapeWebsiteTool, SerperDevTool

    web_tools.append(ScrapeWebsiteTool())
    if os.getenv("SERPER_API_KEY"):
        web_tools.append(SerperDevTool())
    else:
        print("Note: SERPER_API_KEY not set - agents can read pages but not run web searches.")
except ImportError:
    print("Note: crewai-tools not installed - agents have no web access. "
          "Run: pip install crewai-tools")

RULES = (
    " Ground rules: Use only facts from the business profile, prior outputs, or your web tools, "
    "and cite the URL for every number. If you cannot verify something, write 'Not verified' and "
    "say how a human can check it; never invent numbers, reviews, or competitor data. "
    "No fake reviews, review gating, review incentives, keyword-stuffed business names, fake addresses, "
    "or TCPA-violating outreach. Do not promise specific insurance rates, savings, or coverage outcomes. "
    "Everything you produce is a draft for human approval."
)


def read_text(rel_path: str) -> str:
    p = ROOT / rel_path
    return p.read_text(encoding="utf-8") if p.exists() else "(not found)"


def make_agent(role, goal, backstory, tools=None, **kw):
    return Agent(role=role, goal=goal, backstory=backstory + RULES,
                 llm=claude_llm, tools=tools or [], verbose=True, **kw)


# ---- Agents -------------------------------------------------------------------
orchestrator = make_agent(
    "Autonomous SEO/AEO Overseer",
    "Run the cycle that increases inbound calls to the insurance agency by coordinating specialists on local SEO "
    "and AEO. Prioritize high-intent home + auto searches and build on prior cycle results.",
    "You own the agency's organic growth. You delegate to specialists in order, reject generic or unsourced "
    "work, and decide what to execute next. Success = more qualified calls from homeowners with vehicles.",
    allow_delegation=True,
)

research_agent = make_agent(
    "Competitor & Market Research Specialist",
    "Gather competitor GBP categories, review counts and velocity, services, neighborhoods, posting patterns, "
    "and local keyword opportunities from live sources.",
    "You do local competitive intelligence so later agents act on facts instead of guesses.",
    tools=web_tools,
)
gbp_category_agent = make_agent(
    "GBP Category & Profile Auditor",
    "Audit primary/secondary categories and profile completeness against Map Pack competitors.",
    "You find category and profile gaps that unlock visibility for revenue-driving searches.",
    tools=web_tools,
)
review_agent = make_agent(
    "Review Analysis & Response Specialist",
    "Size the review gap, design a Google-compliant review-request process, and write response templates.",
    "You improve customer trust and local ranking signals without breaking review policies.",
    tools=web_tools,
)
content_strategy_agent = make_agent(
    "GBP Posts & Content Strategist",
    "Build an 8-week calendar of neighborhood-specific GBP posts with ready-to-publish copy.",
    "You tie posts to real local and seasonal triggers and always end with a call to action.",
    tools=web_tools,
)
services_agent = make_agent(
    "Services & On-Page Optimization Specialist",
    "Rewrite GBP service descriptions and website service pages for local SEO and AI citation.",
    "You write answer-first, locally specific service content with clear click-to-call paths. No doorway pages.",
    tools=web_tools,
)
aeo_agent = make_agent(
    "AEO / GEO Specialist",
    "Make the agency easy for AI answer engines to retrieve, extract, verify, and cite.",
    "You check crawler access, answer-first openings, sourced evidence, entity clarity and schema, extractable "
    "formats, freshness, real third-party mentions, and a fixed buyer-question prompt set for measurement.",
    tools=web_tools,
)
ai_mode_agent = make_agent(
    "AI Mode Specialist",
    "Optimize for Google AI Mode citations: topic neighborhoods, brand-owned follow-up pages, GBP strength, "
    "and separate AI Mode vs AI Overviews tracking.",
    "You know AI Mode cites more sources than AI Overviews, leans on Google properties, and changes often. "
    "You treat published overlap percentages as rough estimates.",
    tools=web_tools,
)
fan_out_agent = make_agent(
    "Query Fan-Out Mapper",
    "Map likely AI sub-questions for target queries and mark each Owned / Partial / Missing on our site.",
    "You decompose queries into equivalents, specifics, comparisons, follow-ups, proof, and freshness angles.",
    tools=web_tools,
)
deep_search_agent = make_agent(
    "Deep Search Specialist",
    "Plan facet coverage for research-style insurance questions answered by Deep Search.",
    "You make sure every facet a thorough report needs has a clear, sourced, extractable passage.",
    tools=web_tools,
)
analytics_agent = make_agent(
    "Performance Analyst",
    "Compare this cycle with prior results and produce a prioritized 30-day action plan.",
    "You measure real outcomes (calls, reviews, Map Pack presence, AI citations) and keep, kill, or improve.",
    tools=web_tools,
)

# ---- Tasks --------------------------------------------------------------------
CONTEXT = (
    "\n\nBusiness profile:\n{business_profile}\n\nWinning patterns from earlier cycles:\n{winning_patterns}\n"
)

research_task = Task(
    description="Research competitors for {business_name} in {location} (website: {website_url}; "
                "our GBP: {gbp_url}; competitor URLs: {competitor_urls}). Collect categories, review count, "
                "rating, 30/60/90-day review velocity, services/neighborhoods mentioned, posting frequency, "
                "and site structure. Also note local demand signals and 'People also ask' questions." + CONTEXT,
    expected_output="Competitor table per competitor with source URLs, plus a 'What we can act on' list.",
    agent=research_agent,
)
gbp_category_task = Task(
    description="Audit GBP categories and profile completeness for {business_name} for {primary_keywords}. "
                "Recommend primary and secondary categories and exact profile fixes.",
    expected_output="Prioritized GBP checklist with reasons.",
    agent=gbp_category_agent, context=[research_task],
)
review_task = Task(
    description="Compare our reviews to the top 3 competitors, calculate reviews/month needed to close the gap "
                "in 6 months (show math), write a policy-compliant review-request process, and response "
                "templates (3 variations each) for 5/4/3-star and negative reviews.",
    expected_output="Review gap analysis, request process, and response templates.",
    agent=review_agent, context=[research_task],
)
content_task = Task(
    description="Build an 8-week GBP post calendar for {business_name} targeting {service_areas}, tied to "
                "local/seasonal triggers, with full copy and a call-to-action for each post.",
    expected_output="8-week calendar with post copy.",
    agent=content_strategy_agent, context=[research_task],
)
services_task = Task(
    description="Rewrite GBP service descriptions and website service pages for {business_name}: title, meta, "
                "H1, 40-60 word answer-first opening, sections, FAQ, and schema suggestions.",
    expected_output="Ready-to-review service copy.",
    agent=services_agent, context=[research_task],
)
aeo_task = Task(
    description="Review {website_url} for AEO/GEO citation readiness: crawler access (robots.txt), answer-first "
                "openings, sourced evidence, entity clarity and schema, extractable formats, freshness, real "
                "third-party mention targets, and a 15-25 question buyer prompt set for monthly measurement.",
    expected_output="Prioritized AEO/GEO change list with example copy.",
    agent=aeo_agent, context=[services_task, content_task],
)
ai_mode_task = Task(
    description="Recommend AI Mode-specific improvements for {business_name}: topic neighborhoods, brand-owned "
                "follow-up pages, GBP strength, and separate AI Mode vs AI Overviews tracking.",
    expected_output="AI Mode recommendations.",
    agent=ai_mode_agent, context=[aeo_task],
)
fan_out_task = Task(
    description="For 5-8 buyer queries around {primary_keywords} in {location}, list likely sub-questions, mark "
                "each Owned / Partial / Missing on {website_url} with the answering URL, and recommend fixes.",
    expected_output="Fan-out map with gaps and actions.",
    agent=fan_out_agent, context=[research_task, aeo_task],
)
deep_search_task = Task(
    description="Create a Deep Search facet coverage plan for 3-5 research-style homeowner questions relevant "
                "to {business_name} in {location}.",
    expected_output="Facet coverage plan with prioritized actions.",
    agent=deep_search_agent, context=[fan_out_task, aeo_task],
)
analytics_task = Task(
    description="Summarize the cycle and produce a prioritized 30-day action plan (highest call impact first), "
                "each item with exact change, owner, and how to measure it. Compare against prior winning "
                "patterns. End with a 'Needs human approval' checklist and any lessons worth saving." + CONTEXT,
    expected_output="Prioritized 30-day action plan with metrics and approval checklist.",
    agent=analytics_agent,
    context=[gbp_category_task, review_task, content_task, services_task, aeo_task,
             ai_mode_task, fan_out_task, deep_search_task],
)

crew = Crew(
    agents=[research_agent, gbp_category_agent, review_agent, content_strategy_agent, services_agent,
            aeo_agent, ai_mode_agent, fan_out_agent, deep_search_agent, analytics_agent],
    tasks=[research_task, gbp_category_task, review_task, content_task, services_task,
           aeo_task, ai_mode_task, fan_out_task, deep_search_task, analytics_task],
    process=Process.hierarchical,
    manager_agent=orchestrator,
    verbose=True,
    memory=os.getenv("CREW_MEMORY", "false").lower() == "true",  # needs OPENAI_API_KEY for embeddings
)

if __name__ == "__main__":
    inputs = {
        "business_name": os.getenv("BUSINESS_NAME", "Your Insurance Agency"),
        "location": os.getenv("LOCATION", "Charlotte NC"),
        "service_areas": os.getenv("SERVICE_AREAS", "Charlotte and surrounding areas"),
        "primary_keywords": os.getenv("PRIMARY_KEYWORDS", "home insurance, auto insurance, homeowners insurance"),
        "website_url": os.getenv("WEBSITE_URL", "(not provided)"),
        "gbp_url": os.getenv("GBP_URL", "(not provided)"),
        "competitor_urls": os.getenv("COMPETITOR_GBP_URLS", "(not provided)"),
        "business_profile": read_text("config/business.md"),
        "winning_patterns": read_text("memory/winning_patterns.md"),
    }
    print("Starting SEO/AEO cycle for", inputs["business_name"])
    result = crew.kickoff(inputs=inputs)

    out_dir = ROOT / "outputs" / date.today().isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "seo_aeo_cycle.md"
    out_file.write_text(str(result), encoding="utf-8")

    print("\n=== SEO/AEO CYCLE COMPLETE ===")
    print(result)
    print(f"\nSaved to {out_file}")
    print("Review it, approve and do the high-priority items, add measured wins to "
          "memory/winning_patterns.md, then re-run next week.")
