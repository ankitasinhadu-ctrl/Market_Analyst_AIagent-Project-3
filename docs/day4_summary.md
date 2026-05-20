# Day 4 Summary — Reliability, Quality & Edge Cases

**Date:** 2026-05-20
**Focus:** Test the agent on realistic inputs, fix quality bugs, generate sample reports, create skills artifacts

---

## Completed Tasks

### Realistic Workflow Testing
Ran the full agent workflow on 7 companies across different categories:
- **US mega-caps:** Tesla, Google (Alphabet), Meta
- **US-listed mid-cap:** Shopify
- **Foreign company, OTC ADR:** Maersk
- **Foreign company, NYSE ADR:** Infosys
- **Foreign company, partial data:** Tata Motors

All runs completed without crashes. The agent correctly resolved company names to tickers (e.g., "Google" → GOOGL, "Tata Motors" → TTM) and degraded gracefully when data was incomplete.

### Quality Bugs Found and Fixed

1. **News quality issue (Shopify)**
   - Problem: News search returned marketing pages and partner directory listings from shopify.com instead of journalism.
   - Fix: Tuned `AGENTS.md` Step 4 to use focused queries and explicitly discard non-journalism results (company blogs, directory pages, software package pages).
   - Result: Regenerated Shopify report pulled real financial news (Barchart, Financial Post, Yahoo Finance).

2. **Zero market cap display (Tata Motors)**
   - Problem: When FMP returned `0` for market cap, the report displayed "$0", which looked broken.
   - Fix: Updated `_format_market_cap()` to return "N/A" for zero or missing values.

3. **False "no financial data" contradiction (Maersk, Infosys, Tata Motors)**
   - Problem: The agent added a blanket "financial data is not available" line even when `get_financials` had returned a valid profile.
   - Fix: Rewrote the `AGENTS.md` failure-modes table to treat the three tools independently and forbid blanket unavailability claims when partial data exists.

4. **Sources list accuracy**
   - Problem: Sources section sometimes listed articles not actually used in the report body.
   - Fix: Added an `AGENTS.md` citation rule that Sources must contain only articles referenced in the body.

### Sample Reports
- Generated and saved 4 sample reports to `docs/sample_reports/`:
  - `google_sample_report.md` (US mega-cap)
  - `meta_sample_report.md` (US mega-cap)
  - `shopify_sample_report.md` (US-listed mid-cap)
  - `tata_motors_edge_case_report.md` (foreign company — demonstrates graceful degradation)
- All generated with the post-tuning `AGENTS.md` for consistent quality.

### Skills Documentation
Created the `skills/` directory with two reusable skill files:
- `skills/report_writing/SKILL.md` — report structure, tone, synthesis standards, quality checklist
- `skills/financial_analysis/SKILL.md` — metric definitions, interpretation guidance, "no investment advice" guardrail

---

## Edge-Case Behavior Verified

| Scenario | Agent Behavior |
|---|---|
| US company, full data | Complete report, all sections populated |
| Foreign company with US ADR | Resolves ADR ticker, retrieves available data |
| Foreign company, partial data | Reports what is available, precisely flags what is missing |
| `get_key_metrics` fails (402) | Notes metrics unavailable, continues with profile + news |
| Market cap returns 0/null | Displays "N/A" instead of misleading "$0" |
| News search returns weak results | Retries once with a focused query, discards non-journalism |

This confirms the reliability and graceful-degradation behavior required by the project rubric.

---

## Key Decisions Made

| Decision | Choice | Rationale |
|---|---|---|
| Fix approach for quality bugs | Prompt tuning over code changes where possible | Keeps tools generic; faster to iterate |
| Number of sample reports | 4 (3 standard + 1 edge case) | Demonstrates both normal operation and robustness |
| Stopped edge testing after 7 companies | Deliberate scope control | Robustness already proven; time better spent on deliverables |
| Skills as separate files | `report_writing` + `financial_analysis` | Modular, reusable, satisfies brief's skills/ requirement |

---

## Git History (Day 4)