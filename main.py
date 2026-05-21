"""
Market Research Agent — Command Line Interface.

Usage:
    python main.py --company "Tesla"
    python main.py --company "Google"
    python main.py --company "Meta"
"""
import argparse
import sys
from src.agent import run_agent
from src.report import save_report
from src.tools.telegram import send_report_to_telegram


def main():
    parser = argparse.ArgumentParser(
        description="Generate an autonomous market research report for a company.",
    )
    parser.add_argument(
        "--company",
        type=str,
        required=True,
        help="Company name or ticker (e.g., 'Tesla', 'GOOGL', 'Shopify').",
    )
    parser.add_argument(
        "--telegram",
        action="store_true",
        help="Also deliver the generated report to Telegram.",
    )
    args = parser.parse_args()
    company = args.company.strip()

    if not company:
        print("Error: --company cannot be empty.", file=sys.stderr)
        sys.exit(1)

    try:
        # Run the agent — this is the autonomous part
        report_text = run_agent(company)

        # Save the report to disk
        filepath = save_report(company, report_text)

        # Print success summary
        print("\n" + "=" * 60)
        print("✅ Report generated successfully!")
        print(f"   Company: {company}")
        print(f"   Saved to: {filepath}")

        # Optionally deliver to Telegram
        if args.telegram:
            print("   Delivering to Telegram...")
            delivered = send_report_to_telegram(company, report_text)
            if delivered:
                print("   ✅ Delivered to Telegram")
            else:
                print("   ⚠️  Telegram delivery failed (report still saved locally)")

        print("=" * 60)

    except ValueError as e:
        print(f"\n❌ Invalid input: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"\n❌ Agent failed: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user.", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()