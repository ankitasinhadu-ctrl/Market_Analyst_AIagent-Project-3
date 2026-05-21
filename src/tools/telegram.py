"""
Telegram delivery tool.
Sends a generated report to a Telegram chat via the Telegram Bot API.
The report is sent as a document (file) because reports exceed Telegram's
4096-character message limit.
"""
import os
import io
import requests
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(requests.RequestException),
    reraise=True,
)
def _send_document(filename: str, content: str, caption: str) -> dict:
    """
    Low-level call to Telegram's sendDocument endpoint.
    Sends `content` as a file named `filename` with a short `caption`.
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendDocument"

    # Telegram needs the file as a binary stream
    file_stream = io.BytesIO(content.encode("utf-8"))

    response = requests.post(
        url,
        data={"chat_id": TELEGRAM_CHAT_ID, "caption": caption},
        files={"document": (filename, file_stream)},
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


def send_report_to_telegram(company: str, report_text: str) -> bool:
    """
    Send a market research report to the configured Telegram chat.

    Args:
        company: The company the report is about (used in filename and caption).
        report_text: The full Markdown report content.

    Returns:
        True if the report was sent successfully, False otherwise.
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("[telegram] Telegram credentials not configured — skipping delivery.")
        return False

    if not report_text or not report_text.strip():
        print("[telegram] Report is empty — nothing to send.")
        return False

    safe_company = company.strip().lower().replace(" ", "_")
    filename = f"{safe_company}_report.md"
    caption = f"📊 Market Research Report: {company.strip()}"

    try:
        result = _send_document(filename, report_text, caption)
        if result.get("ok"):
            print(f"[telegram] Report delivered to Telegram for: {company}")
            return True
        else:
            print(f"[telegram] Telegram API returned not-ok: {result}")
            return False
    except requests.RequestException as e:
        status = getattr(e.response, "status_code", "unknown")
        print(f"[telegram] Delivery failed after retries (status: {status})")
        return False 