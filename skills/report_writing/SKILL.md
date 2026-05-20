# Skill: Market Research Report Writing

## Purpose
This skill defines how to transform raw research data (company profile, financial metrics, news articles) into a well-structured, professional market research report. It is referenced by the agent when synthesizing its final output.

## When to Use
Use this skill during the synthesis phase, after all research tools have been called and data has been gathered. It governs the structure, tone, and quality of the written report.

## Report Structure
Every report must contain these seven sections, in this order:

1. **Title** — `# Market Research Report: {Company Name} ({Ticker})`
2. **Executive Summary** — 3–5 sentences capturing the most important findings. Must stand alone: a reader should grasp the key takeaways without reading further.
3. **Company Overview** — What the company does, its sector and industry, key segments, leadership, headquarters, founding year. Written in prose.
4. **Financial Snapshot** — Current price, market capitalization, exchange, currency. Present as a clean labeled list.
5. **Key Financial Health Metrics** — ROE, earnings yield, current ratio, free cash flow yield. Present as a labeled list with brief context where helpful.
6. **Recent News** — A synthesized summary of the most relevant news from the last 30 days. Each item should explain *why it matters*, not just restate the headline.
7. **Risks and Opportunities** — A balanced analysis. Must include both downside risks and upside opportunities.
8. **Sources** — Every article referenced in the body, with title, URL, and source name.

## Writing Quality Standards

### Tone
- Write as a professional financial analyst, not a casual blogger or marketer.
- Use measured, analytical language. Avoid hype words ("revolutionary", "game-changing", "world-class") unless directly quoting a source.
- Be objective. Present unfavorable information as readily as favorable information.

### Synthesis, Not Copy-Paste
- Do not simply list headlines. Explain the *implication* of each news item for the company.
- Connect data points where relevant (e.g., link a financial metric to a news event).
- The Executive Summary should integrate insights from all sections, not just repeat one.

### Accuracy
- Every financial figure must come directly from tool output. Never estimate or invent numbers.
- Every news claim must trace to an article listed in Sources.
- If a data point is missing, state it plainly ("Market capitalization data was unavailable") rather than guessing.

## Formatting Rules
- Output valid Markdown.
- One `#` title, seven `##` section headers, `###` sub-headers only if needed.
- No conversational preamble ("Here is your report:") — start directly with the title.
- Do not wrap the entire report in code fences.
- Use labeled lists for the Financial Snapshot and Metrics sections; use prose for Overview, News context, and Risks/Opportunities.

## Quality Checklist (Definition of Done)
A report is complete when:
- [ ] All seven sections are present and populated
- [ ] Executive Summary is 3–5 sentences and stands alone
- [ ] Every financial figure is traceable to tool output
- [ ] Every news claim is supported by a listed source
- [ ] Both risks and opportunities are covered
- [ ] Sources contains only articles actually referenced in the body
- [ ] Output is clean Markdown with no preamble or code-fence wrapping