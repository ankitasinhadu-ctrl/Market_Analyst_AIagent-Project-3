# Market Research Agent — User Stories & Sprint Plan

## Project Goal
Build an autonomous LangChain agent that takes a company name as input and produces a structured Markdown research report. The agent gathers recent news from NewsAPI and financial data from Financial Modeling Prep, then synthesizes both sources using OpenAI's GPT-4o-mini.

## Framework Justification
**Why LangChain over n8n or LangGraph for this MVP?**
- **LangChain** provides clean tool-calling abstractions with minimal boilerplate, which suits a single-agent, single-purpose research workflow.
- **n8n** was considered but rejected: a visual workflow tool adds orchestration complexity without benefit for a code-first, terminal-triggered MVP.
- **LangGraph** is excellent for branching, multi-step agent flows but is overkill for this linear MVP. It is noted as a future improvement if the agent grows to handle multi-company comparisons or conditional research paths.

## Sprint Plan (5 Days)
| Day | Focus | Key Deliverable |
|-----|-------|-----------------|
| 1 | Planning, setup, API smoke tests | Working dev environment + 3 passing API tests |
| 2 | Build and test individual tool wrappers | Two LangChain-compatible tools |
| 3 | Build LangChain agent workflow | End-to-end report generation |
| 4 | Error handling, validation, reliability | Robust agent that handles failures |
| 5 | Polish, sample reports, docs, demo | Submittable project + demo video |

---

## Story Completion Status

All stories below were completed and verified against their definitions of done.

| Story | Description | Estimate | Status |
|-------|-------------|----------|--------|
| 1.1 | Repository and environment setup | 1h | ✅ Complete |
| 1.2 | API smoke tests | 1h | ✅ Complete |
| 2.1 | NewsAPI tool wrapper | 2h | ✅ Complete |
| 2.2 | Financial Modeling Prep tool wrapper | 2h | ✅ Complete |
| 3.1 | LangChain agent definition | 3h | ✅ Complete |
| 3.2 | Report generation and file output | 2h | ✅ Complete |
| 3.3 | CLI entry point | 1h | ✅ Complete |
| 4.1 | Error handling and retries | 2h | ✅ Complete |
| 4.2 | End-to-end multi-company test | 1h | ✅ Complete |
| 5.1 | README and architecture documentation | 2h | ✅ Complete |
| 5.2 | AGENTS.md and skills documentation | 1h | ✅ Complete |
| 5.3 | Demo / presentation | 1h | 🔄 In progress |
| 5.4 | PDF export (optional) | 1h | ⏳ Optional — deferred |

**Beyond original scope:** A Streamlit web interface and a third API integration (FMP key-metrics) were added during development. These are documented in the README under "Delivered beyond the original MVP scope."

## Epic 1: Project Setup

### Story 1.1: Repository and environment setup
**As a** developer
**I want** a working project skeleton with dependencies installed
**So that** I can start building features without infrastructure friction

- **Estimate:** 1h
- **Dependencies:** None
- **Definition of Done:**
  - Folder structure created (`docs/`, `src/tools/`, `skills/`, `tests/`, `scratch/`, `reports/`)
  - Python virtual environment created and activated
  - All dependencies installed and frozen into `requirements.txt`
  - `.env` configured with all three API keys (OpenAI, NewsAPI, FMP)
  - `.gitignore` excludes `.env`, `venv/`, `scratch/`, `reports/`, `__pycache__/`
  - Git initialized on `main` branch with initial commit

### Story 1.2: API smoke tests
**As a** developer
**I want** to verify each external API works independently
**So that** I confirm my keys, network, and quotas are functional before building the agent

- **Estimate:** 1h
- **Dependencies:** Story 1.1, valid API keys
- **Definition of Done:**
  - Standalone script successfully calls OpenAI and prints a response
  - Standalone script successfully calls NewsAPI and prints recent articles
  - Standalone script successfully calls FMP and prints company profile data
  - All three scripts are stored in `scratch/` (gitignored)

---

## Epic 2: Tool Development

### Story 2.1: NewsAPI tool wrapper
**As an** agent
**I want** a `search_news` tool
**So that** I can retrieve recent news articles about a company

- **Estimate:** 2h
- **Dependencies:** Story 1.2
- **Definition of Done:**
  - Function accepts a company name as input, returns a list of articles with title, source, date, URL, and snippet
  - Retry logic implemented via `tenacity` (3 attempts with exponential backoff)
  - Response shape validated before returning
  - Decorated as a LangChain `@tool` so the agent can invoke it
  - Handles "no results" gracefully (returns empty list, not crash)
  - Lives in `src/tools/news.py`

### Story 2.2: Financial Modeling Prep tool wrapper
**As an** agent
**I want** a `get_financials` tool
**So that** I can retrieve current financial data for a publicly traded company

- **Estimate:** 2h
- **Dependencies:** Story 1.2
- **Definition of Done:**
  - Function accepts a ticker or company name, returns dict of key financial metrics (price, market cap, sector, industry, CEO, description, etc.)
  - Retry logic implemented via `tenacity`
  - Handles "company not found" or private-company cases gracefully (returns informative message, not crash)
  - Decorated as a LangChain `@tool`
  - Lives in `src/tools/financials.py`

---

## Epic 3: Agent Workflow

### Story 3.1: LangChain agent definition
**As a** user
**I want** the agent to autonomously decide which tools to call and in what order
**So that** I don't have to manually script every research step

- **Estimate:** 3h
- **Dependencies:** Stories 2.1, 2.2
- **Definition of Done:**
  - Agent initialized with both tools using LangChain's tool-calling agent pattern
  - System prompt incorporates instructions from `AGENTS.md`
  - Agent successfully retrieves data from both tools in a single end-to-end run
  - Verbose mode shows the agent's reasoning steps clearly during execution
  - Lives in `src/agent.py`

### Story 3.2: Report generation and file output
**As a** user
**I want** the agent's findings converted into a structured Markdown report and saved to disk
**So that** I have a readable, professional deliverable

- **Estimate:** 2h
- **Dependencies:** Story 3.1
- **Definition of Done:**
  - Report follows the structure defined in `README.md` (Executive Summary, Overview, Financials, Recent News, Risks, Sources)
  - Saved to `reports/{company}_{YYYYMMDD_HHMMSS}.md`
  - Sources are cited with URLs in the Sources section
  - Report is readable and well-formatted when rendered as Markdown

### Story 3.3: CLI entry point
**As a** user
**I want** to run the agent from the command line with a company name
**So that** the system has a clear, simple trigger

- **Estimate:** 1h
- **Dependencies:** Story 3.2
- **Definition of Done:**
  - `main.py` accepts `--company "Name"` argument
  - Validates input is non-empty
  - Prints progress messages during execution
  - Prints path to generated report on completion

---

## Epic 4: Reliability

### Story 4.1: Error handling and retries
**As a** user
**I want** the agent to handle API failures gracefully
**So that** one bad call doesn't crash the entire research run

- **Estimate:** 2h
- **Dependencies:** Stories 2.1, 2.2, 3.1
- **Definition of Done:**
  - All API calls wrapped in `tenacity` retry decorators (3 attempts, exponential backoff)
  - Missing data does not crash the agent — it notes the gap in the report
  - Edge cases tested: unknown company, no news found, simulated rate limit
  - User-facing error messages are clear and actionable

### Story 4.2: End-to-end multi-company test
**As a** developer
**I want** the agent to produce reports for several different companies
**So that** I can demo it confidently and prove it generalizes

- **Estimate:** 1h
- **Dependencies:** Story 4.1
- **Definition of Done:**
  - Agent successfully produces reports for at least 3 different companies (Tesla, Nvidia, Shopify)
  - Reports are stored in `docs/sample_reports/`
  - Each report passes a visual quality check (all sections populated, sources cited)

---

## Epic 5: Documentation and Demo

### Story 5.1: README, architecture, and AGENTS.md
- **Estimate:** 2h
- **Dependencies:** Story 4.2
- **Definition of Done:**
  - `README.md` includes setup instructions, usage example, architecture overview
  - `docs/architecture.md` contains a workflow diagram and design decisions
  - `AGENTS.md` written with role, objective, process, constraints, and tools

### Story 5.2: Skills documentation
- **Estimate:** 1h
- **Dependencies:** Story 3.1
- **Definition of Done:**
  - `skills/report_writing/SKILL.md` documents the report template and writing guidelines
  - `skills/financial_analysis/SKILL.md` documents how the agent should interpret financial data

### Story 5.3: Demo video
- **Estimate:** 1h
- **Dependencies:** Story 5.1
- **Definition of Done:**
  - 5–7 minute recording covers: trigger, agent workflow walkthrough, sample output, design decisions, key challenges
  - Video is accessible via a link in the README

---

## Total Estimate
~19 hours of focused work across 5 days. Realistic with buffer for debugging.

## Risk Register
| Risk | Likelihood | Mitigation |
|------|------------|------------|
| API rate limits hit during development | Medium | Use smoke tests, cache results in scratch when iterating |
| FMP free tier endpoint changes | Low | Already happened on day 1; using `/stable/` endpoints now |
| LangChain API changes between versions | Medium | `requirements.txt` pins exact versions |
| Agent hallucinates financial data | Medium | AGENTS.md constraint: never fabricate, mark missing as "Data unavailable" |
| Time overrun on day 3 (agent integration) | High | Reserve day 4 buffer; cut Epic 5.2 (skills docs) first if needed |

### Story 5.4: PDF export (optional polish)
**As a** user
**I want** the option to export reports as PDF in addition to Markdown
**So that** I can share polished reports with non-technical readers

- **Estimate:** 1h
- **Dependencies:** Story 4.2 (working report generation)
- **Priority:** Optional — only if Day 5 polish work has time remaining
- **Definition of Done:**
  - A `--format pdf` CLI flag is supported alongside the default Markdown output
  - Generated PDFs preserve headers, lists, and source links
  - Output saved to `reports/{company}_{timestamp}.pdf`
  - Falls back to Markdown gracefully if PDF library install fails
  - Decision (and any deviation) noted in `docs/day5_summary.md`