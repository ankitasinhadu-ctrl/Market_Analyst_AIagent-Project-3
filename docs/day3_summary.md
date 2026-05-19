# Day 3 Summary — Agent Workflow & Second Integration

**Date:** 2026-05-19
**Focus:** Wire everything together into a working autonomous agent that produces real reports

---

## Major Milestone Reached

**The agent is alive.** Running `python main.py --company "Tesla"` now produces a complete Markdown report in `reports/`, written autonomously by GPT-4o-mini using all three tools.

---

## Completed Tasks

### Agent Specification (`AGENTS.md`)
- ✅ Created `AGENTS.md` at project root (the agent's "job description")
- ✅ Defined 7-section report structure (Executive Summary, Overview, Financials, Key Metrics, News, Risks, Sources)
- ✅ Documented agent process with workflow steps and autonomy guardrails
- ✅ Wrote hard constraints to prevent fabrication, ensure sources, demand balanced analysis
- ✅ Documented all 3 tool signatures, return shapes, and failure modes
- ✅ Defined completion criteria so the agent knows when it's done

### Tool Integration
- ✅ Wrapped `search_news`, `get_financials`, and `get_key_metrics` with LangChain's `@tool` decorator
- ✅ Each tool is now a `StructuredTool` the agent can autonomously invoke
- ✅ Verified tools still work via `.invoke()` syntax for direct testing

### Agent Module (`src/agent.py`)
- ✅ Loaded GPT-4o-mini with `temperature=0.2` for factual consistency
- ✅ Loaded `AGENTS.md` as system prompt (using `SystemMessage` to avoid template-variable conflicts with `{}` braces in instructions)
- ✅ Built tool-calling agent with `create_tool_calling_agent` from `langchain_classic`
- ✅ Wrapped in `AgentExecutor` with:
  - `verbose=True` so reasoning is visible during runs
  - `max_iterations=10` as a safety cap
  - `handle_parsing_errors=True` for graceful malformed-call recovery
- ✅ Exposed clean `run_agent(company: str) -> str` public function

### Report Writer (`src/report.py`)
- ✅ Created `save_report(company, report_text)` function
- ✅ Filename slug generator handles messy inputs ("Tesla, Inc." → "tesla_inc")
- ✅ Timestamps in `YYYYMMDD_HHMMSS` format for uniqueness
- ✅ Auto-creates `reports/` folder if it doesn't exist
- ✅ UTF-8 encoding handles special characters (—, ', etc.)

### CLI Entry Point (`main.py`)
- ✅ Uses `argparse` for `--company` argument
- ✅ Required argument validation
- ✅ Tiered exception handling (ValueError, RuntimeError, KeyboardInterrupt, Exception)
- ✅ Clean success/failure visual output
- ✅ Standard `if __name__ == "__main__":` guard

---

## First End-to-End Run

Successful test on Tesla. The agent:
1. Resolved "Tesla" → ticker "TSLA"
2. Called `get_financials` → retrieved profile, price, market cap ($1.51T)
3. Called `get_key_metrics` → retrieved ROE 4.79%, Current Ratio 2.04, FCF Yield 0.46%
4. Called `search_news` with "Tesla" → got 10 articles (mixed relevance)
5. **Autonomously decided** to retry with a smarter query "Tesla earnings" — proving real agency, not scripted behavior
6. Synthesized everything into a 7-section Markdown report
7. Saved to `reports/tesla_20260519_202247.md`

**Cost of one run:** ~$0.002 (less than 1/4 cent)
**Duration:** ~60 seconds

---

## Key Decisions Made

| Decision | Choice | Rationale |
|---|---|---|
| Framework path | LangChain `langchain_classic.agents` | New `langchain` v1.x split agents into a compatibility package; this is the modern correct path |
| LLM temperature | 0.2 | Research reports need consistency, not creativity |
| Prompt template | `SystemMessage` + `HumanMessagePromptTemplate` + `MessagesPlaceholder` | Bypasses template variable substitution so `AGENTS.md` can contain literal `{}` braces |
| Iteration cap | 10 | Prevents runaway loops while leaving room for multi-tool reasoning |
| Verbose mode | Enabled | Makes agent reasoning visible — direct support for rubric Outcome 2 |
| Report format | Markdown | Quick to generate, readable everywhere, convertible to PDF later (planned as Story 5.4) |

---

## Issues Encountered & Resolved

1. **`ImportError: cannot import name 'create_tool_calling_agent' from 'langchain.agents'`**
   - Cause: LangChain 1.x restructured packages; agents moved to `langchain_classic`
   - Fix: Updated import to `from langchain_classic.agents import ...`

2. **`KeyError: 'Input to ChatPromptTemplate is missing variables {'"error"'}'`**
   - Cause: `AGENTS.md` contains literal `{"error": ...}` examples; LangChain interpreted `{}` as template variables
   - Fix: Switched from `("system", instructions)` string tuple to `SystemMessage(content=instructions)` object — bypasses template substitution

---

## Files Created Today

| File | Purpose | Lines |
|---|---|---|
| `AGENTS.md` | Agent specification | 115 |
| `src/agent.py` | LangChain agent + executor | 118 |
| `src/report.py` | Report file writer | 49 |
| `main.py` | CLI entry point | 62 |

**Total:** 344 new lines of production code + agent specification.

---

## Git History (Day 3)