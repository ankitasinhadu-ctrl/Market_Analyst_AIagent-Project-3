# Agent Collaboration Notes

This document describes how AI assistance was used during the development of the Market Research Agent, and how AI-assisted output was reviewed before being accepted. It is provided for transparency, as required by the project deliverables.

## Summary

AI assistance (a conversational AI coding assistant) was used throughout the project as a development aid — for sprint planning, explaining concepts, drafting code, structuring documentation, and debugging. All AI-assisted output was reviewed, tested, and verified by the developer before being accepted into the project. No code or document was committed without first being run, tested, or read for correctness.

## Tasks Where AI Assistance Was Used

| Area | How AI Assisted | How It Was Reviewed |
|------|-----------------|---------------------|
| Sprint planning | Helped structure `docs/stories.md` — user stories, estimates, dependencies, definitions of done | Reviewed each story for accuracy against the project brief; adjusted scope decisions personally |
| API integration | Drafted the NewsAPI and FMP tool wrappers | Each tool was run independently with smoke tests (happy path, unknown input, empty input) before being accepted |
| Agent implementation | Drafted `src/agent.py` (LangChain agent setup) | Ran end-to-end; debugged real errors together (e.g., LangChain import path change, prompt template variable conflict) |
| Report generation | Drafted `src/report.py` and `main.py` | Verified reports were saved correctly with proper filenames and content |
| Web interface | Drafted the Streamlit `app.py` | Ran the app, generated reports through the UI, confirmed download and display worked |
| Documentation | Drafted README, architecture docs, API docs, skill files | Read for accuracy; corrected outdated content (e.g., scope section, demo company names) |
| Debugging | Helped diagnose errors from terminal output | Errors were reproduced and fixes verified by re-running the affected component |

## How Output Was Reviewed (Definition of Done for Delegated Tasks)

A delegated task was only considered "done" when:

1. **It ran without errors** — every script and tool was executed, not just read.
2. **It produced correct output** — tool outputs were inspected; reports were read in full.
3. **Edge cases were tested** — tools and the agent were tested with invalid input, unknown companies, and non-US companies, not only the happy path.
4. **It was committed only after verification** — code was committed to Git only after the above checks passed.

## Developer-Driven Decisions

While AI assisted with drafting and debugging, the following decisions and corrections were made by the developer:

- Choosing the industry (market research) and the framework (LangChain over n8n).
- Selecting the APIs (NewsAPI + Financial Modeling Prep) and the demo companies.
- Identifying a leaked API key in error output and regenerating it.
- Catching a folder-structure issue (`src/tools` path) and verifying the real filesystem state.
- Deciding scope boundaries — deferring n8n integration, choosing to add a Streamlit interface, deferring PDF export.
- Initiating edge-case testing on non-US companies (Maersk, Infosys, Tata Motors), which surfaced real bugs that were then fixed.
- Reviewing every generated report for quality before accepting the agent's behavior as correct.

## Reflection

AI assistance accelerated drafting and debugging, but correctness depended on hands-on testing at every step. The most valuable practice was running each component independently before integrating it, which made bugs easy to isolate. Quality issues found during testing (news relevance, zero market cap display, false "no data" claims, wrong-entity matching) were only caught because output was reviewed rather than trusted blindly.