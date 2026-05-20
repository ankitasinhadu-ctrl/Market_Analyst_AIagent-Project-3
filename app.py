"""
Streamlit web interface for the Market Research Agent.
Run with: streamlit run app.py
"""
import streamlit as st
from datetime import datetime
from src.agent import run_agent
from src.report import save_report

# --- Page setup ---
st.set_page_config(
    page_title="Market Research Agent",
    page_icon="📊",
    layout="wide",
)

# --- Sidebar: about and instructions ---
with st.sidebar:
    st.header("About")
    st.write(
        "This is an autonomous AI agent that researches publicly traded "
        "companies and generates structured market research reports."
    )
    st.subheader("How it works")
    st.write(
        "1. Enter a company name\n"
        "2. The agent gathers financial data and recent news\n"
        "3. It synthesizes a structured report\n"
        "4. Download or read the result"
    )
    st.subheader("Data sources")
    st.write("- Financial Modeling Prep (financials)\n- NewsAPI (recent news)\n- OpenAI GPT-4o-mini (synthesis)")
    st.caption("Best results with US-listed companies. Foreign companies receive news-focused analysis.")

# --- Main header ---
st.title("📊 Market Research Agent")
st.write("Generate an autonomous research report for any publicly traded company.")

# --- Input row ---
col1, col2 = st.columns([3, 1])
with col1:
    company = st.text_input(
        "Company name or ticker",
        placeholder="e.g., Tesla, Google, Meta, Apple",
        label_visibility="collapsed",
    )
with col2:
    generate = st.button("Generate Report", type="primary", use_container_width=True)

# --- Report generation ---
if generate:
    if not company.strip():
        st.warning("Please enter a company name first.")
    else:
        with st.spinner(f"Researching {company}... this may take up to a minute."):
            try:
                report = run_agent(company)

                # Save a copy to disk (same as the CLI version)
                saved_path = save_report(company, report)

                st.success(f"Report generated and saved to: {saved_path.name}")

                # Download button
                st.download_button(
                    label="⬇️ Download Report (Markdown)",
                    data=report,
                    file_name=f"{company.strip().lower().replace(' ', '_')}_report.md",
                    mime="text/markdown",
                )

                st.markdown("---")

                # Render the report
                st.markdown(report)

            except ValueError as e:
                st.warning(f"Invalid input: {e}")
            except RuntimeError as e:
                st.error(f"The agent could not complete the report: {e}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")

# --- Footer ---
st.markdown("---")
st.caption("Built with LangChain + OpenAI GPT-4o-mini · Reports are AI-generated and for research purposes only.")