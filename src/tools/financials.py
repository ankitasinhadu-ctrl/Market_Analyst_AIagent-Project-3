"""
Financial Modeling Prep (FMP) tool wrapper.
Provides a function the agent can call to fetch financial data for a company.
"""
import os
import requests
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from langchain_core.tools import tool

# Load .env so we can read FMP_API_KEY
load_dotenv()

FMP_API_KEY = os.getenv("FMP_API_KEY")

if not FMP_API_KEY:
    raise RuntimeError("FMP_API_KEY not found in .env")

# FMP migrated to /stable/ endpoints — using the new format
FMP_PROFILE_URL = "https://financialmodelingprep.com/stable/profile"
FMP_KEY_METRICS_URL = "https://financialmodelingprep.com/stable/key-metrics-ttm"


def _format_market_cap(value) -> str:
    """Convert a raw market cap number into a readable string like '$1.54T'."""
    if value is None:
        return "N/A"
    try:
        value = float(value)
    except (TypeError, ValueError):
        return "N/A"

    # Treat zero or implausibly small market caps as missing data
    if value <= 0:
        return "N/A"

    if value >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.2f}T"
    elif value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"
    elif value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    else:
        return f"${value:,.0f}"


def _format_percentage(value) -> str:
    """Convert a decimal ratio (0.0479) into a readable percentage ('4.79%')."""
    if value is None:
        return "N/A"
    try:
        return f"{float(value) * 100:.2f}%"
    except (TypeError, ValueError):
        return "N/A"



def _format_ratio(value) -> str:
    """Format a ratio like current_ratio as a 2-decimal number ('2.04')."""
    if value is None:
        return "N/A"
    try:
        return f"{float(value):.2f}"
    except (TypeError, ValueError):
        return "N/A"

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(requests.RequestException),
    reraise=True,
)
def _call_fmp_profile(ticker: str) -> list:
    """
    Low-level call to FMP's /stable/profile endpoint.
    Retries up to 3 times on network failures with exponential backoff.
    Returns the raw JSON response (a list with one company dict).
    """
    params = {
        "symbol": ticker,
        "apikey": FMP_API_KEY,
    }

    response = requests.get(FMP_PROFILE_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(requests.RequestException),
    reraise=True,
)
def _call_fmp_key_metrics(ticker: str) -> list:
    """
    Low-level call to FMP's /stable/key-metrics-ttm endpoint.
    Retries up to 3 times on network failures with exponential backoff.
    Returns the raw JSON response (a list with one metrics dict).
    """
    params = {
        "symbol": ticker,
        "apikey": FMP_API_KEY,
    }

    response = requests.get(FMP_KEY_METRICS_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

@tool
def get_financials(ticker: str) -> dict:
    """
    Fetch key financial data for a publicly traded company.

    Args:
        ticker: Stock ticker symbol (e.g., "TSLA", "NVDA", "SHOP").

    Returns:
        A dict containing company profile and financial snapshot.
        Returns a dict with an 'error' key if the company is not found
        or the API call fails after retries.
    """
    if not ticker or not ticker.strip():
        return {"error": "Empty ticker provided."}

    ticker = ticker.strip().upper()

    try:
        raw = _call_fmp_profile(ticker)
    except requests.RequestException as e:
        print(f"[get_financials] API call failed after retries (status: {getattr(e.response, 'status_code', 'unknown')})")
        return {"error": f"API call failed with status {getattr(e.response, 'status_code', 'unknown')}"}
        

    # FMP returns an empty list for unknown tickers
    if not raw:
        return {"error": f"No financial data found for ticker '{ticker}'. Company may be private or non-US."}

    company = raw[0]

    # Extract only the fields the agent needs for a market research report
    return {
        "company_name": company.get("companyName", ""),
        "ticker": company.get("symbol", ticker),
        "sector": company.get("sector", "Unknown"),
        "industry": company.get("industry", "Unknown"),
        "ceo": company.get("ceo", "Unknown"),
        "country": company.get("country", "Unknown"),
        "price": company.get("price"),
        "market_cap": company.get("mktCap") or company.get("marketCap"),
        "market_cap_formatted": _format_market_cap(company.get("mktCap") or company.get("marketCap")),
        "currency": company.get("currency", "USD"),
        "exchange": company.get("exchange", ""),
        "website": company.get("website", ""),
        "description": (company.get("description") or "").strip(),
    }

@tool
def get_key_metrics(ticker: str) -> dict:
    """
    Fetch key financial health metrics for a publicly traded company.

    Args:
        ticker: Stock ticker symbol (e.g., "TSLA", "META", "GOOGL").

    Returns:
        A dict with 4 trailing-twelve-month metrics:
          - return_on_equity (as percentage)
          - earnings_yield (as percentage; inverse of P/E)
          - current_ratio (raw number; >1 indicates short-term health)
          - free_cash_flow_yield (as percentage)
        Returns {"error": ...} on failure or unknown ticker.
    """
    if not ticker or not ticker.strip():
        return {"error": "Empty ticker provided."}

    ticker = ticker.strip().upper()

    try:
        raw = _call_fmp_key_metrics(ticker)
    except requests.RequestException as e:
        print(f"[get_key_metrics] API call failed after retries (status: {getattr(e.response, 'status_code', 'unknown')})")
        return {"error": f"API call failed with status {getattr(e.response, 'status_code', 'unknown')}"}

    if not raw:
        return {"error": f"No metrics data found for ticker '{ticker}'."}

    metrics = raw[0]

    return {
        "ticker": ticker,
        "return_on_equity": _format_percentage(metrics.get("returnOnEquityTTM")),
        "earnings_yield": _format_percentage(metrics.get("earningsYieldTTM")),
        "current_ratio": _format_ratio(metrics.get("currentRatioTTM")),
        "free_cash_flow_yield": _format_percentage(metrics.get("freeCashFlowYieldTTM")),
    }