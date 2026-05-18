# Day 1 Summary — Planning & Foundation

**Date:** 2026-05-18
**Focus:** Project scoping, environment setup, and API validation

---

## Completed Tasks

### Planning & Documentation
- ✅ Selected target industry: **Market Research / Competitive Intelligence**
- ✅ Defined MVP scope: single-company autonomous research → Markdown report
- ✅ Justified framework choice: **LangChain** (over n8n and LangGraph) — documented in `docs/stories.md`
- ✅ Identified two required APIs: **NewsAPI** (news data) + **Financial Modeling Prep** (financial data)
- ✅ Wrote project README with what/why/how, MVP definition, and future improvements
- ✅ Wrote `docs/stories.md` with 5 epics, 12 user stories, estimates, dependencies, definitions of done, and risk register

### Environment & Repository
- ✅ Folder structure created (`docs/`, `src/tools/`, `skills/`, `tests/`, `scratch/`, `reports/`)
- ✅ Python 3.12 virtual environment created and activated
- ✅ Dependencies installed: `langchain`, `langchain-openai`, `langchain-community`, `openai`, `requests`, `tenacity`, `python-dotenv`
- ✅ `requirements.txt` generated with locked versions
- ✅ `.env` configured with three API keys (OpenAI, NewsAPI, FMP) — gitignored
- ✅ `.gitignore` protects secrets, venv, scratch, reports, cache files
- ✅ Git initialized, `main` branch, multiple atomic commits made

### API Smoke Tests (all passing)
- ✅ **OpenAI** — GPT-4o-mini responds correctly (`scratch/test_openai.py`)
- ✅ **NewsAPI** — returns recent articles for Tesla query (`scratch/test_newsapi.py`)
- ✅ **Financial Modeling Prep** — returns Tesla company profile (`scratch/test_fmp.py`) using new `/stable/` endpoint

---

## Key Decisions Made

| Decision | Choice | Rationale |
|---|---|---|
| Industry | Market Research | Strongest data availability via free-tier APIs |
| Framework | LangChain | Clean tool-calling abstractions; appropriate scope for MVP |
| LLM | OpenAI GPT-4o-mini | Cheap, fast, good at structured output |
| News source | NewsAPI | Free tier (100 req/day), well-documented |
| Financial source | Financial Modeling Prep | Free tier (250 req/day), includes profile + price |
| Output format | Markdown | Easy to generate, easy to read, convertible later |
| Demo companies | Tesla, Nvidia, Shopify | Three different sectors to prove generalization |

---

## Issues Encountered & Resolved

1. **FMP returned 403 on `/api/v3/profile/{ticker}`**
   - Cause: FMP migrated free-tier keys to new `/stable/` endpoints
   - Fix: Updated to `https://financialmodelingprep.com/stable/profile?symbol={ticker}`
   - Time lost: ~15 minutes

2. **VS Code showed `src\tools` as a single folder name**
   - Cause: Display compaction feature, not a real filesystem issue
   - Verified with Python `os.listdir` — actual folders are correctly nested
   - No fix needed; can disable "Compact Folders" setting if desired

3. **API key accidentally pasted in error log**
   - Action: Will regenerate FMP key in 12 hours when allowed
   - Lesson: never paste full error URLs in shared contexts — mask the key portion

---

## Git History (Day 1)

