# Architecture Overview

This document describes the architecture of the Market Research Agent — how it is structured, how data flows from input to final report, and the key design decisions behind it.

## System Workflow

The diagram below shows the end-to-end flow, from user input to the saved report.

```mermaid
flowchart TD
    A[User Input: company name] --> B{Interface}
    B -->|CLI| C[main.py]
    B -->|Web| D[app.py - Streamlit]
    C --> E[run_agent]
    D --> E[run_agent]
    E --> F[LangChain Agent Executor<br/>GPT-4o-mini + AGENTS.md]
    F --> G{Agent decides<br/>which tools to call}
    G --> H[search_news<br/>NewsAPI]
    G --> I[get_financials<br/>Financial Modeling Prep]
    G --> J[get_key_metrics<br/>Financial Modeling Prep]
    H --> K[Agent synthesizes report]
    I --> K
    J --> K
    K --> L[save_report]
    L --> M[Markdown report saved to reports/]
```

### Text Diagram (fallback)

For environments where the Mermaid diagram does not render, the same workflow is shown below:

```
                    ┌─────────────────────────┐
                    │  User Input              │
                    │  (company name/ticker)   │
                    └────────────┬─────────────┘
                                 │
                  ┌──────────────┴──────────────┐
                  │                             │
            ┌─────▼──────┐              ┌────────▼────────┐
            │  main.py   │              │    app.py       │
            │   (CLI)    │              │  (Streamlit UI) │
            └─────┬──────┘              └────────┬────────┘
                  │                             │
                  └──────────────┬──────────────┘
                                 │
                    ┌────────────▼─────────────┐
                    │      run_agent()         │
                    └────────────┬─────────────┘
                                 │
                    ┌────────────▼─────────────┐
                    │  LangChain Agent Executor│
                    │  GPT-4o-mini + AGENTS.md │
                    │  (decides what to do)    │
                    └────────────┬─────────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                  │
       ┌──────▼──────┐   ┌────────▼───────┐  ┌───────▼────────┐
       │ search_news │   │ get_financials │  │get_key_metrics │
       │  (NewsAPI)  │   │     (FMP)      │  │     (FMP)      │
       └──────┬──────┘   └────────┬───────┘  └───────┬────────┘
              │                   │                  │
              └───────────────────┼──────────────────┘
                                  │
                    ┌─────────────▼────────────┐
                    │  Agent synthesizes the   │
                    │  7-section report        │
                    └─────────────┬────────────┘
                                  │
                    ┌─────────────▼────────────┐
                    │      save_report()       │
                    │  writes Markdown file    │
                    │  to reports/             │
                    └──────────────────────────┘
```


## Components

The system is organized into clearly separated layers, each with a single responsibility.

### Entry Points (Interfaces)
- **`main.py`** — Command-line interface. Parses a `--company` argument, calls the agent, saves the report, and prints the result. Used for scripted or terminal-based runs.
- **`app.py`** — Streamlit web interface. Provides a browser-based form for entering a company name, displays the rendered report, and offers a download button. Used for interactive and demo use.

Both interfaces are thin wrappers. Neither contains agent logic — they both call the same `run_agent()` function. This separation means new interfaces could be added without modifying the agent.

### Agent Layer
- **`src/agent.py`** — The core of the system. It loads GPT-4o-mini, loads the agent instructions from `AGENTS.md`, registers the three tools, and builds a LangChain tool-calling agent wrapped in an `AgentExecutor`. Exposes a single public function, `run_agent(company)`, which returns the finished report text.
- **`AGENTS.md`** — The agent's specification. Loaded as the system prompt. Defines the agent's role, the research process, hard constraints (no fabricated data, balanced analysis, source citation), tool descriptions, failure handling, and completion criteria.

### Tool Layer
- **`src/tools/news.py`** — Wraps the NewsAPI `/everything` endpoint as the `search_news` tool. Returns recent articles shaped to five fields.
- **`src/tools/financials.py`** — Wraps two Financial Modeling Prep endpoints as two tools: `get_financials` (company profile and valuation) and `get_key_metrics` (ROE, earnings yield, current ratio, free cash flow yield).

All three tools include retry logic, input validation, response shaping, and graceful error handling. They are decorated with LangChain's `@tool` decorator so the agent can invoke them autonomously.

### Output Layer
- **`src/report.py`** — Saves the agent's Markdown output to disk. Generates a safe, timestamped filename and writes the file to the `reports/` directory.

### Configuration
- **`.env`** — Stores the three API keys. Gitignored; never committed.
- **`.env.example`** — A committed template showing which keys are required, without exposing secrets.

## Key Design Decisions

### Why LangChain (not n8n or LangGraph)
LangChain's tool-calling agent pattern fits a single-agent, single-purpose research workflow with minimal boilerplate. n8n was considered but rejected: a visual workflow tool adds orchestration overhead without benefit for a code-first, terminal-triggered MVP. LangGraph excels at branching, multi-step state machines but is more than this linear workflow requires. LangGraph is noted as a sensible future upgrade if the agent grows to handle multi-company comparison or conditional research paths.

### Why GPT-4o-mini
GPT-4o-mini is inexpensive (roughly $0.002 per report), fast, and produces strong structured output. For factual research reports, raw model power matters less than consistency, so the cheaper model is the appropriate choice. Temperature is set to 0.2 to favor consistent, factual output over creative variation.

### Why Live API Calls (not RAG)
The use case requires current news and current financial data. A retrieval-augmented (RAG) approach over a static document store would add complexity without benefit, because the relevant data changes daily and must be fetched fresh on each run. RAG would be appropriate if the agent needed to search a large corpus of historical filings — noted as a possible future extension.

### Why an Agent (not a fixed script)
A fixed script would call the three tools in a hardcoded order. An agent, by contrast, decides which tools to call and can adapt — for example, retrying a news search with a more specific query when initial results are weak. This decision-making is the defining feature of the system and is visible in the agent's verbose reasoning output.

### Reliability Design
- **Retry logic:** All external API calls use `tenacity` with three attempts and exponential backoff, so transient network failures recover automatically.
- **Graceful degradation:** Tools return structured error values instead of raising exceptions. The agent is instructed to continue with partial data — for example, producing a news-only report when financial data is unavailable for a private or non-US company.
- **Input validation:** Empty or whitespace inputs are rejected before any API call. Tickers are normalized before use.
- **Iteration cap:** The agent executor is limited to 10 iterations, preventing runaway tool-calling loops and capping cost.
- **No fabrication:** `AGENTS.md` explicitly forbids inventing financial figures or news; missing data is reported as unavailable.

### Tradeoffs Accepted
- **Free-tier data scope:** Financial data is limited to a profile and four key metrics; full statements and historical trends are out of scope for the MVP.
- **News relevance:** Keyword-based news search can return tangential results; the agent filters for genuine journalism but is not perfect.
- **Non-determinism:** LLM agents can make slightly different tool-use choices across runs. This is acceptable for research output but means runs are not bit-for-bit reproducible.

## Workflow Summary

1. The user provides a company name via the CLI or the Streamlit interface.
2. `run_agent()` builds the LangChain agent executor.
3. The agent, guided by `AGENTS.md`, resolves the company to a ticker.
4.  It autonomously calls `get_financials`, `get_key_metrics`, and `search_news`, deciding order and whether to refine the news query.
5. It synthesizes the gathered data into a structured seven-section Markdown report.
6. `save_report()` writes the report to `reports/` with a timestamped filename.
7. The report is displayed to the user (printed in CLI, rendered in Streamlit) and is available for download.