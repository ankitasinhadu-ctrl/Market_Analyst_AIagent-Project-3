"""
Market Research Agent.
Loads the LLM, tools, and AGENTS.md instructions, then runs an autonomous
research workflow that produces a Markdown report given a company name.
"""
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder, HumanMessagePromptTemplate
from langchain_core.messages import SystemMessage

from src.tools.news import search_news
from src.tools.financials import get_financials, get_key_metrics

# Load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not found in .env")

# Path to AGENTS.md (assumes it lives at the project root)
AGENTS_MD_PATH = Path(__file__).parent.parent / "AGENTS.md"

def load_agent_instructions() -> str:
    """Read AGENTS.md and return its content as the system prompt."""
    if not AGENTS_MD_PATH.exists():
        raise FileNotFoundError(f"AGENTS.md not found at {AGENTS_MD_PATH}")
    return AGENTS_MD_PATH.read_text(encoding="utf-8")


def build_llm() -> ChatOpenAI:
    """Initialize the GPT-4o-mini chat model."""
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.2,
        api_key=OPENAI_API_KEY,
    )

def build_agent_executor() -> AgentExecutor:
    """
    Build the LangChain agent executor with our tools, LLM, and instructions.
    Returns an AgentExecutor ready to run on a company query.
    """
    llm = build_llm()
    instructions = load_agent_instructions()

    # Tools the agent can choose from
    tools = [search_news, get_financials, get_key_metrics]

    # Use SystemMessage to bypass template variable substitution in the instructions.
    # This lets AGENTS.md contain literal {} braces (e.g., example dicts) without errors.
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=instructions),
        HumanMessagePromptTemplate.from_template("{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # Create the tool-calling agent
    agent = create_tool_calling_agent(llm, tools, prompt)

    # Wrap in an executor with safety guards
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,            # print reasoning steps so we can see what the agent does
        max_iterations=10,       # safety guard: cap tool calls per run
        handle_parsing_errors=True,
        return_intermediate_steps=False,
    )

    return executor

def run_agent(company: str) -> str:
    """
    Run the market research agent on a single company.

    Args:
        company: Company name or ticker (e.g., "Tesla", "META", "Shopify").

    Returns:
        The final Markdown report as a string.

    Raises:
        ValueError: If the company input is empty.
        RuntimeError: If the agent fails to produce output.
    """
    if not company or not company.strip():
        raise ValueError("Company name cannot be empty.")

    company = company.strip()

    print(f"\n{'='*60}")
    print(f"Starting market research agent for: {company}")
    print(f"{'='*60}\n")

    executor = build_agent_executor()

    user_message = (
        f"Produce a complete market research report for the company: {company}. "
        f"Follow the process and constraints described in your instructions. "
        f"Output only the final Markdown report — no preamble, no closing chat."
    )

    try:
        result = executor.invoke({"input": user_message})
    except Exception as e:
        raise RuntimeError(f"Agent execution failed: {e}") from e

    output = result.get("output", "")

    if not output or not output.strip():
        raise RuntimeError("Agent returned empty output.")

    return output.strip()