# Project 3 — Self-Evaluation

## Rubric Self-Assessment

| Outcome | Self-Score | Reasoning |
|---------|-----------|-----------|
| 1. Technical requirements met | 2 | Working agent, 3 real APIs (exceeds 2 minimum), reports generated, all artifacts present, architecture justified |
| 2. Autonomous workflow | 2 | Agent runs trigger→report autonomously and makes real decisions (refines weak news searches); reasoning visible via verbose mode |
| 3. Reliable API integration | 2 | 3 APIs with retry logic, validation, graceful degradation, documented rate limits and failure modes |
| 4. Report quality | 1.5 | Well-structured, sourced, balanced reports with genuine synthesis; news relevance still has occasional tangential results |
| 5. Documentation & presentation | 2 | Comprehensive documentation with diagrams, testing notes, limitations, and collaboration notes |
| **Total** | **9.5 / 10** | |

## Self-Reflection

**What do you like most about your project?**
The agent genuinely makes its own decisions — when a news search returns weak results, it independently refines the query. It is a real autonomous agent, not a scripted pipeline. It also offers two interfaces (CLI and Streamlit) that share a single engine.

**What would you change if you started from scratch?**
Set up the project structure and a consistent shell environment from the very start to avoid early Windows path and terminal friction. Plan the news-search query strategy earlier, since relevance needed tuning later.

**What would you like to add when you have more time?**
Scheduled delivery via n8n, PDF export, a RAG layer over historical filings for deeper analysis, and a multi-company comparison mode.

**What was the biggest challenge, and how did you overcome it?**
News quality — early searches returned marketing pages instead of journalism. I diagnosed it by testing multiple companies, fixed it by tuning AGENTS.md to use focused queries and discard non-journalism sources, and verified by regenerating reports.

**What agent/workflow architecture did you choose, and why?**
A LangChain tool-calling agent with GPT-4o-mini. LangChain fit a single-agent, single-purpose research workflow with minimal boilerplate. n8n was rejected as overhead for a code-first MVP; LangGraph was more than a linear workflow needed.

**How did you design the workflow from trigger to report?**
Input (company name) → run_agent() → LangChain agent guided by AGENTS.md → agent autonomously calls get_financials, get_key_metrics, and search_news → synthesizes a 7-section report → save_report() writes a timestamped Markdown file.

**Which tools/APIs did you integrate, and what challenges?**
NewsAPI and Financial Modeling Prep (profile + key-metrics endpoints). Challenges: FMP endpoint migration causing 403 errors (fixed via /stable/ endpoints), 402 responses for unknown tickers, and news search query tuning.

**How did you organize user stories, sprint tasks, estimates, dependencies, and definitions of done?**
In docs/stories.md — 5 epics, 13 stories, each with an hour estimate, dependencies, and a definition of done, plus a sprint plan and completion-status table.

**Which tasks did you run with the agent, and how did you define done?**
Documented in docs/agent_collaboration_notes.md. A delegated task was done only when it ran without errors, produced correct output, passed edge-case tests, and was committed only after verification.

**What did you include in skills/, the spec, and AGENTS.md?**
AGENTS.md defines the agent's role, process, constraints, tools, and failure handling. skills/ contains report_writing (report structure and quality standards) and financial_analysis (metric interpretation with a no-investment-advice guardrail).

**How did you make the system reliable?**
Tenacity retry logic with exponential backoff on all API calls, input validation before calls, structured error returns instead of crashes, graceful degradation on partial data, and a 10-iteration cap to prevent runaway loops.

**How did report generation perform? What would you improve?**
It produces consistent, well-structured, sourced reports for public companies. I would improve news relevance and add deeper financial data beyond free-tier metrics.

**If you built this for a real client, what would you do differently?**
Use paid-tier financial data, add automated report quality scoring, deploy as a hosted service with scheduled delivery, and add human review checkpoints before reports reach stakeholders.

## Goals for Next Project

**Goal 1:** Set up the environment and project structure correctly on day 1 to eliminate early-stage friction.

**Goal 2:** Build a small automated evaluation step that scores output quality, so quality issues are caught systematically rather than by manual spot-checking.