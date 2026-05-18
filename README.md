# Market Research Agent

An autonomous AI agent that researches publicly traded companies and produces structured market research reports. You provide a company name; the agent gathers recent news, retrieves financial data, and generates a comprehensive Markdown report — all without further human input.

---

## What We're Building

A command-line research assistant that takes a single input (a company name) and outputs a complete market research report covering the company's overview, financial snapshot, recent news, risks, and opportunities. The agent uses **LangChain** to orchestrate the workflow and **OpenAI's GPT-4o-mini** as the reasoning engine. It autonomously decides which tools to call and how to synthesize the information into a coherent report.

The user experience is simple:

```bash
python main.py --company "Tesla"
```

A minute later, a Markdown report appears in the `reports/` folder.

---

## Why We're Building It

Manual company research is slow and repetitive. An analyst typically spends hours searching news sites, pulling financial data, and writing a summary — work that follows the same pattern every time. This agent automates that pattern. The goal is not to replace deep analyst judgment but to handle the routine research scaffolding so humans can focus on interpretation and decision-making.

This project also serves as a practical demonstration of three core AI engineering skills:
- Designing and building **autonomous agents** that make their own tool-use decisions
- Integrating **multiple external APIs** with proper error handling
- Producing **structured, useful outputs** from unstructured data synthesis

---

## Tools and Technologies

| Component | Choice | Purpose |
|---|---|---|
| Language | Python 3.12 | Project codebase |
| Agent framework | LangChain | Orchestrates the agent and tool calls |
| LLM | OpenAI GPT-4o-mini | Reasoning, decision-making, report writing |
| News data | NewsAPI | Recent news articles about the company |
| Financial data | Financial Modeling Prep | Stock price, market cap, company profile |
| Retry logic | Tenacity | Handles transient API failures gracefully |
| Environment | python-dotenv | Loads API keys from `.env` securely |
| Version control | Git + GitHub | Tracks development history |

---

## MVP Summary

The Minimum Viable Product is the smallest version of the agent that runs end-to-end. It includes:

- ✅ Single-company input via command line
- ✅ Two real API integrations (NewsAPI + Financial Modeling Prep)
- ✅ Autonomous agent that decides when to call which tool
- ✅ Structured Markdown report output covering six standard sections
- ✅ Error handling and retry logic for API failures
- ✅ Three sample reports proving the agent generalizes across companies

**Demo companies used to validate the MVP:** Tesla (consumer cyclical), Nvidia (semiconductors), Shopify (e-commerce SaaS) — three different sectors to prove the agent isn't tuned to any single industry.

What is intentionally **out of scope** for the MVP:
- ❌ Web interface (terminal only)
- ❌ Multi-company comparison in one run
- ❌ Real-time monitoring or scheduling
- ❌ Vector database / RAG
- ❌ Database storage of historical reports

---

## How It Could Be Improved Later

Once the MVP is stable, natural extensions include:

- **Web interface** — replace the terminal with a Streamlit or FastAPI front-end so non-technical users can run reports
- **Multi-company comparison** — accept several tickers and produce a side-by-side competitive analysis
- **RAG over historical filings** — embed and search 10-K / 10-Q documents so the agent can answer deeper questions about strategy
- **Scheduled monitoring** — run the agent weekly and flag material changes (new risks, earnings surprises, leadership changes)
- **Additional data sources** — add SEC EDGAR for filings, Reddit/Twitter sentiment for retail mood, LinkedIn for hiring signals
- **Report export** — convert the Markdown into formatted PDF or PowerPoint for client-ready deliverables
- **Evaluation framework** — automated quality scoring of generated reports against gold-standard examples
- **Model flexibility** — abstract the LLM layer so users can swap in Claude, Gemini, or local models

---

## Project Status

🚧 Currently in development. See `docs/stories.md` for sprint progress and `docs/architecture.md` for system design.

Setup instructions, full architecture, and usage examples will be added once the MVP is complete.