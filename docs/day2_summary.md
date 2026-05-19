# Day 2 Summary — Research Foundation & Tool Integration

**Date:** 2026-05-19
**Focus:** Build production-quality tool wrappers for both APIs with retry logic, error handling, and data shaping

---

## Completed Tasks

### Architectural Decisions
- ✅ **Retrieval pattern decision:** Chose **live API search** over RAG / vector database
  - News changes daily; live calls always return the latest
  - No corpus of static documents to index, so RAG would add complexity without benefit
  - Decision is reversible if scope expands later (e.g., to historical filings)

### NewsAPI Tool (`src/tools/news.py`)
- ✅ Module created with proper Python package structure (`src/__init__.py`, `src/tools/__init__.py`)
- ✅ Loads `NEWS_API_KEY` from `.env` with fail-fast validation at import time
- ✅ Private helper `_call_newsapi()` makes the HTTP call
- ✅ Retry logic via `tenacity`: 3 attempts, exponential backoff (2s → 4s → 8s, max 10s)
- ✅ 10-second timeout on every request
- ✅ Public function `search_news(query, max_results)` returns clean list of dicts
- ✅ Each article shaped to 5 fields: `title`, `source`, `published_at`, `url`, `snippet`
- ✅ Empty/whitespace input returns `[]` without making API call
- ✅ Network failures return `[]` after retries exhausted (does not crash agent)

### Financial Modeling Prep Tool (`src/tools/financials.py`)
- ✅ Uses new `/stable/profile` endpoint (legacy `/api/v3/` returns 403 on free tier)
- ✅ Loads `FMP_API_KEY` from `.env` with fail-fast validation
- ✅ Private helper `_call_fmp_profile()` makes the HTTP call
- ✅ Same retry decorator as news tool (3 attempts, exponential backoff)
- ✅ Public function `get_financials(ticker)` returns clean dict with 13 fields
- ✅ Includes both raw `market_cap` (number for math) and `market_cap_formatted` (e.g., "$1.54T" for display)
- ✅ Input normalized (strip + uppercase) before API call
- ✅ Empty input returns `{"error": "Empty ticker provided."}`
- ✅ Unknown ticker returns `{"error": "No financial data found..."}` instead of crashing
- ✅ Internal helper `_format_market_cap()` converts billions/trillions into readable strings

### Documentation
- ✅ Created `docs/api_documentation.md` covering auth, rate limits, costs, failure modes, and mitigations for all 3 APIs
- ✅ Cost analysis: estimated total project cost under $1 (only OpenAI charges; NewsAPI and FMP are free-tier)

---

## Key Decisions Made

| Decision | Choice | Rationale |
|---|---|---|
| Retrieval pattern | Live API calls | Fresh data; no document corpus needed |
| Retry library | `tenacity` | Industry standard, clean decorator syntax |
| Retry strategy | 3 attempts with exponential backoff | Avoids hammering overloaded servers |
| Error response style | Return error dict, don't raise | Agent can read errors and adapt instead of crashing |
| Input normalization | strip + uppercase for tickers | Robust to user input variations |
| Module pattern | Private `_helper` + public function | Separation of concerns; helpers retry-decorated independently |
| Number formatting | Both raw + formatted versions | Raw for math, formatted for readable reports |

---

## Validation Performed

Each tool tested independently:

| Tool | Happy path | Unknown input | Empty input |
|---|---|---|---|
| `search_news` | ✅ Returns articles | ✅ Returns `[]` | ✅ Returns `[]` |
| `get_financials` | ✅ Returns dict | ✅ Returns error dict | ✅ Returns error dict |

---

## Issues Encountered & Resolved

1. **Wrong filename created (`financial.py` instead of `financials.py`)**
   - Cause: typo
   - Fix: renamed via VS Code right-click → Rename

2. **PowerShell terminal opened by default instead of Bash**
   - Cause: VS Code defaulted to PowerShell after restart
   - Fix: switched to Git Bash from terminal dropdown

3. **FMP returned the value `1539807642800` (unreadable raw number)**
   - Cause: API returns raw market cap in dollars; no human formatting
   - Fix: added `_format_market_cap()` helper that converts to "$1.54T" / "$150B" / "$50M"

---

## Git History (Day 2)

finished day 2 with Below :

✅ Two production-quality tool wrappers (NewsAPI + FMP profile)
✅ Bonus: Third tool (FMP key metrics) for richer reports
✅ Retry logic, error handling, input validation on all three
✅ Security: no API keys leaked in logs
✅ Number formatting helpers ($1.54T, 33.22%)
✅ Comprehensive API documentation covering all endpoints, costs, limits, failure modes
✅ Architectural decision recorded (live API over RAG)
✅ Day 2 summary doc
