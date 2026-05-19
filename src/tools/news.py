"""
NewsAPI tool wrapper.
Provides a function the agent can call to search for recent news about a company.
"""
import os
import requests
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from langchain_core.tools import tool


# Load the .env file so we can read NEWS_API_KEY
load_dotenv()

# Read API key once at import time
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Validate the key exists — fail loudly at startup, not deep inside the agent
if not NEWS_API_KEY:
    raise RuntimeError("NEWS_API_KEY not found in .env")

# Constants — the API endpoint and reasonable defaults
NEWS_API_URL = "https://newsapi.org/v2/everything"
DEFAULT_PAGE_SIZE = 10   # 10 articles is enough for a good report

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(requests.RequestException),
    reraise=True,
)
def _call_newsapi(query: str, page_size: int = DEFAULT_PAGE_SIZE) -> dict:
    """
    Low-level call to NewsAPI's /everything endpoint.
    Retries up to 3 times on network failures with exponential backoff.
    Returns the raw JSON response as a dict.
    """
    params = {
        "q": query,
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "language": "en",
        "apiKey": NEWS_API_KEY,
    }

    response = requests.get(NEWS_API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

@tool
def search_news(query: str, max_results: int = DEFAULT_PAGE_SIZE) -> list[dict]:
    """
    Search recent news articles about a company or topic.

    Args:
        query: The search term, typically a company name (e.g., "Tesla").
        max_results: Maximum number of articles to return. Defaults to 10.

    Returns:
        A list of article dicts, each containing: title, source, published_at,
        url, and snippet. Returns an empty list if no articles are found.
    """
    if not query or not query.strip():
        return []

    try:
        raw = _call_newsapi(query.strip(), page_size=max_results)
    except requests.RequestException as e:
        # All retries failed — return empty rather than crash the agent
        print(f"[search_news] API call failed after retries: {e}")
        return []

    articles = raw.get("articles", [])

    # Transform raw API response into clean, agent-friendly format
    cleaned = []
    for article in articles:
        cleaned.append({
            "title": article.get("title", "").strip(),
            "source": article.get("source", {}).get("name", "Unknown"),
            "published_at": article.get("publishedAt", ""),
            "url": article.get("url", ""),
            "snippet": (article.get("description") or "").strip(),
        })

    return cleaned