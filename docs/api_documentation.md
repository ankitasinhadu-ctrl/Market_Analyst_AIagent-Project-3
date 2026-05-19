# API Documentation

This document covers the external APIs used by the Market Research Agent: authentication, rate limits, costs, and known failure modes.

---

## 1. OpenAI (GPT-4o-mini)

**Purpose:** LLM that powers the agent's reasoning and report writing.

| Property | Value |
|---|---|
| Endpoint | `https://api.openai.com/v1/chat/completions` |
| Auth method | API key in `Authorization: Bearer ...` header |
| Env variable | `OPENAI_API_KEY` |
| Model used | `gpt-4o-mini` |
| Pricing | $0.15 / 1M input tokens, $0.60 / 1M output tokens |
| Rate limit (Tier 1) | 500 requests/min, 200,000 tokens/min |
| Cost per report (estimate) | ~$0.001–0.005 |

**Known failure modes:**
- `AuthenticationError` → invalid or revoked key
- `RateLimitError` → too many requests; retry with backoff
- `BadRequestError` → malformed message format
- Content moderation rejections on sensitive prompts

**Authentication setup:**
1. Account at https://platform.openai.com
2. Add payment method (minimum $5 credit)
3. Create API key from dashboard
4. Add to `.env` as `OPENAI_API_KEY=sk-...`

---

## 2. NewsAPI

**Purpose:** Retrieves recent news articles about target companies.

| Property | Value |
|---|---|
| Endpoint | `https://newsapi.org/v2/everything` |
| Auth method | API key as `apiKey` query parameter |
| Env variable | `NEWS_API_KEY` |
| Pricing | Free for Developer tier |
| Rate limit | 100 requests / 24 hours (Developer tier) |
| Article freshness | Up to 1 month old on free tier |
| Cost per report | $0 (free tier) |

**Known failure modes:**
- `401 Unauthorized` → invalid key
- `426 Upgrade Required` → requesting paid features (e.g., commercial use)
- `429 Too Many Requests` → daily quota exceeded
- Articles returned may be loosely related — keyword matching, not semantic

**Authentication setup:**
1. Register at https://newsapi.org/register
2. Copy API key from dashboard
3. Add to `.env` as `NEWS_API_KEY=...`

**Mitigations implemented:**
- `tenacity` retry with exponential backoff (3 attempts)
- Empty-result handling: returns `[]` instead of crashing
- Input validation rejects empty queries

---

## 3. Financial Modeling Prep (FMP)

**Purpose:** Retrieves company profiles and current financial data.

| Property | Value |
|---|---|
| Endpoint | `https://financialmodelingprep.com/stable/profile` |
| Auth method | API key as `apikey` query parameter |
| Env variable | `FMP_API_KEY` |
| Pricing | Free tier available |
| Rate limit | 250 requests / day (free tier) |
| Coverage | US-listed public companies |
| Cost per report | $0 (free tier) |

**Known failure modes:**
- `403 Forbidden` → free-tier endpoint restriction (legacy `/api/v3/` requires paid plan; using `/stable/` instead)
- Empty list `[]` → unknown ticker, private company, or non-US listing
- `429 Too Many Requests` → daily quota exceeded

**Authentication setup:**
1. Register at https://site.financialmodelingprep.com/developer
2. Copy API key from dashboard
3. Add to `.env` as `FMP_API_KEY=...`

**Known constraints:**
- API key regeneration locked for 12 hours after creation
- Free tier covers US public companies only; private/foreign companies return empty data

**Mitigations implemented:**
- `tenacity` retry with exponential backoff (3 attempts)
- Empty-result handling: returns informative `{"error": "..."}` dict
- Input normalization: strips and uppercases ticker before query
- Defensive check for empty input

### FMP Key Metrics Endpoint (added later)

**Purpose:** Retrieves trailing-twelve-month (TTM) financial health metrics, used by the `get_key_metrics()` tool to enrich the report's financial analysis.

| Property | Value |
|---|---|
| Endpoint | `https://financialmodelingprep.com/stable/key-metrics-ttm` |
| Auth method | API key as `apikey` query parameter |
| Returns | Trailing 12-month metrics: ROE, earnings yield, current ratio, FCF yield, plus ~40 other fields |
| Cost per report | $0 (free tier) |
| Counts toward FMP daily quota | Yes (shares the 250-requests-per-day limit with `/profile`) |

**Known failure modes:**
- `402 Payment Required` → returned for **unknown tickers** on free tier. The endpoint treats invalid symbols as a "paid feature" rather than returning an empty list (different behavior from `/profile`, which returns `[]` for unknowns)
- Standard `429 Too Many Requests` if daily quota exceeded

**Mitigations implemented:**
- Same `tenacity` retry pattern as `/profile`
- 402 responses caught and converted to user-friendly `{"error": ...}` dict
- Error messages exclude the request URL to prevent API key leakage in logs
- Recommended caller pattern: call `get_financials()` first to validate the ticker exists, then call `get_key_metrics()` only if profile data was found

**Metric definitions (for report writing):**
- **Return on Equity (ROE):** Net income / shareholder equity. High = capital-efficient.
- **Earnings Yield:** Earnings per share / price (inverse of P/E). High = "cheap" relative to earnings.
- **Current Ratio:** Current assets / current liabilities. Above 1.0 indicates short-term solvency.
- **Free Cash Flow Yield:** Free cash flow / market cap. High = strong cash generation per dollar of valuation.

---

## Combined Cost Analysis

For a typical end-to-end report on one company:

| Component | Cost |
|---|---|
| OpenAI (1 agent run, ~5K tokens total) | ~$0.002 |
| NewsAPI (1–2 search calls) | $0 (free tier) |
| FMP (1 profile call) | $0 (free tier) |
| **Total per report** | **~$0.002** |

At free-tier limits, the system can produce roughly 50 reports per day before hitting NewsAPI's quota, well within typical project usage.

---

## Security Practices

- All API keys stored in `.env`, which is gitignored
- Keys are never logged or printed in error messages
- Keys are read once at module import time, not passed around as arguments
- `.env.example` (TBD) will document required key names without values