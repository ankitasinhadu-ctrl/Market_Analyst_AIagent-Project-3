"""
Report writer.
Saves a Markdown report string to disk under reports/ with a timestamped filename.
"""
import re
from datetime import datetime
from pathlib import Path

# reports/ lives at the project root, one level above src/
REPORTS_DIR = Path(__file__).parent.parent / "reports"


def _slugify(text: str) -> str:
    """Convert 'Tesla, Inc.' into 'tesla_inc' for use in filenames."""
    text = text.lower().strip()
    # Replace anything that isn't a letter, digit, or space with nothing
    text = re.sub(r"[^a-z0-9\s]", "", text)
    # Replace whitespace runs with underscores
    text = re.sub(r"\s+", "_", text)
    return text or "report"


def save_report(company: str, report_text: str) -> Path:
    """
    Save a Markdown report to reports/{company}_{timestamp}.md.

    Args:
        company: The company name used to generate the report.
        report_text: The full Markdown report content.

    Returns:
        The Path to the saved file.

    Raises:
        ValueError: If report_text is empty.
    """
    if not report_text or not report_text.strip():
        raise ValueError("Cannot save empty report.")

    # Make sure reports/ exists
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = _slugify(company)
    filename = f"{slug}_{timestamp}.md"
    filepath = REPORTS_DIR / filename

    filepath.write_text(report_text, encoding="utf-8")
    return filepath