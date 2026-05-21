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

**Demo companies used to validate the MVP:** Google/Alphabet (internet services & advertising), Meta (social media & advertising), and Shopify (e-commerce SaaS), plus Tata Motors as a non-US edge case — proving the agent generalizes across sectors and handles incomplete data gracefully.

What is intentionally **out of scope** for the MVP:
- ❌ Multi-company comparison in one run
- ❌ Real-time monitoring or scheduled delivery
- ❌ Vector database / RAG
- ❌ Database storage of historical reports

**Delivered beyond the original MVP scope:**
- ✅ Streamlit web interface (in addition to the command-line tool)
- ✅ A third API integration (FMP key-metrics) for richer financial analysis
- ✅ Graceful handling of non-US and private companies

---

## Known Limitations

- **Designed for publicly traded companies.** The agent works best with US-listed public companies. Private companies and obscure local businesses may not be identifiable.
- **Ambiguous short names.** A company name that resembles a stock ticker may occasionally be misidentified. The agent is instructed to decline rather than guess, but verification is recommended for obscure inputs.
- **Free-tier data scope.** Financial data covers company profile and four key metrics; it does not include full income statements, balance sheets, or historical trends.
- **Foreign companies.** Companies without a US listing receive news-focused analysis; detailed financial data may be unavailable.
- **News relevance.** News is retrieved via keyword search; while the agent filters for genuine journalism, occasional tangential results are possible.


## How It Could Be Improved Later

Once the MVP is stable, natural extensions include:


- **Multi-company comparison** — accept several tickers and produce a side-by-side competitive analysis
- **RAG over historical filings** — embed and search 10-K / 10-Q documents so the agent can answer deeper questions about strategy
-- **Scheduled delivery & monitoring** — integrate with a workflow tool like n8n to run the agent on a schedule and email reports automatically; flag material changes between runs (new risks, earnings surprises, leadership changes)
- **Additional data sources** — add SEC EDGAR for filings, Reddit/Twitter sentiment for retail mood, LinkedIn for hiring signals
- **Report export** — convert the Markdown into formatted PDF or PowerPoint for client-ready deliverables
- **Evaluation framework** — automated quality scoring of generated reports against gold-standard examples
- **Model flexibility** — abstract the LLM layer so users can swap in Claude, Gemini, or local models

---
## Usage

The agent can be run two ways — both use the same underlying engine.

## Demo

A screen recording of the Streamlit web interface in action is available here:

📹 [Watch the demo video](docs/demo/agent_demo.webm)

The video shows the full workflow: entering a company name, the agent autonomously gathering data, and the generated report rendering in the browser.

### Optional: Telegram Delivery

Reports can be automatically delivered to a Telegram chat. Add the `--telegram` flag to the CLI command:

```bash
python main.py --company "Tesla" --telegram
```

This generates the report, saves it locally, and sends it as a file to the configured Telegram chat. Requires `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in `.env` (see `.env.example`). If Telegram credentials are not set, report generation proceeds normally and delivery is skipped.

### Option 1: Command Line

Generate a report from the terminal:

```bash
python main.py --company "Tesla"
```

The report is saved to `reports/{company}_{timestamp}.md` and the path is printed on completion.

### Option 2: Web Interface (Streamlit)

Launch the interactive web app:

```bash
streamlit run app.py
```

This opens a browser at `http://localhost:8501` where you can:
- Enter a company name
- Generate a report with one click
- View the formatted report on the page
- Download the report as a Markdown file

The web app also saves a copy to `reports/`, identical to the CLI.

### Setup (First Time)

Before running either option:

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/Scripts/activate        # Windows (Git Bash)
# source venv/bin/activate          # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create a .env file with your API keys
OPENAI_API_KEY=your_openai_key
NEWS_API_KEY=your_newsapi_key
FMP_API_KEY=your_fmp_key
```

API keys can be obtained free from [OpenAI](https://platform.openai.com), [NewsAPI](https://newsapi.org), and [Financial Modeling Prep](https://site.financialmodelingprep.com).


## Project Status

🚧 Currently in development. See `docs/stories.md` for sprint progress and `docs/architecture.md` for system design.

Setup instructions, full architecture, and usage examples will be added once the MVP is complete.