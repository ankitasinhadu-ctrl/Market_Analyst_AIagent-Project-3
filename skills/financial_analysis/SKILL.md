# Skill: Financial Metrics Analysis

## Purpose
This skill defines how to correctly interpret the financial data returned by the `get_financials` and `get_key_metrics` tools. It ensures the agent explains financial figures meaningfully rather than just listing numbers.

## When to Use
Use this skill when writing the Financial Snapshot and Key Financial Health Metrics sections of a report, and whenever financial figures inform the Risks and Opportunities analysis.

## Metric Definitions and Interpretation

### From `get_financials` (Company Profile)

| Field | What It Means | How to Interpret |
|---|---|---|
| `price` | Current share price | A raw number; meaningful only relative to history and metrics. Do not over-interpret price alone. |
| `market_cap` | Total value of all shares | Indicates company size. Trillions = mega-cap; billions = large/mid-cap; under ~$2B = small-cap. |
| `sector` / `industry` | Business classification | Use to frame competitive context. |
| `description` | Business summary | Source material for the Company Overview section. |

### From `get_key_metrics` (Financial Health)

| Metric | What It Means | Healthy Range (general guidance) |
|---|---|---|
| `return_on_equity` (ROE) | Profit generated per dollar of shareholder equity | Above ~15% is generally strong; above 30% is excellent. Low ROE (<5%) suggests weak capital efficiency. |
| `earnings_yield` | Earnings per dollar of share price (inverse of P/E) | Higher = "cheaper" relative to earnings. Very low (<1%) suggests a high valuation / growth expectations priced in. |
| `current_ratio` | Current assets divided by current liabilities | Above 1.0 indicates the company can cover short-term obligations. Above 2.0 is comfortable. Below 1.0 is a liquidity concern. |
| `free_cash_flow_yield` | Free cash flow per dollar of market cap | Higher = stronger cash generation relative to valuation. |

## Interpretation Guidelines

### Context Over Raw Numbers
- Never just list a metric. Add a short interpretation: "ROE of 38.98% indicates highly efficient use of shareholder capital."
- Where two metrics tell a combined story, connect them: "A high current ratio of 6.20 alongside modest ROE suggests a liquidity-rich but capital-light business."

### Comparative Framing
- A metric is most meaningful in context. Where possible, frame it relative to general norms (using the ranges above) or the company's sector.
- A high-growth tech company and a mature industrial company have different "normal" ranges — note this where relevant.

### Honesty About Limitations
- This project uses free-tier financial data, which provides a profile snapshot and four TTM metrics. It does NOT include revenue, profit, debt, or historical trends.
- Do not imply the analysis is more comprehensive than it is. If a deeper metric would be needed to draw a conclusion, say so.
- If `get_key_metrics` returns an error, state that detailed metrics were unavailable — do not estimate them.

### What NOT to Do
- Do not fabricate metrics that the tools did not return.
- Do not give investment advice ("you should buy this stock"). The report is research, not a recommendation.
- Do not treat a single metric as decisive. Financial health is multi-dimensional.

## Definition of Done
Financial analysis within a report is complete when:
- [ ] Every metric reported comes from actual tool output
- [ ] Each key metric has a brief plain-language interpretation
- [ ] Missing metrics are explicitly noted, not estimated
- [ ] No investment advice or buy/sell recommendation is given
- [ ] Limitations of the free-tier data are acknowledged where relevant