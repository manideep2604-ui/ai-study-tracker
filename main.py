import argparse
import sys
from tracker.service import TrackerService


def main() -> None:
    parser = argparse.ArgumentParser(description="Smart Study & Expense Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a study log")
    add_parser.add_argument("--topic", required=True, help="Topic name")
    add_parser.add_argument("--hours", type=float, required=True, help="Study hours")
    add_parser.add_argument("--cost", type=float, default=0.0, help="Expense cost")

    subparsers.add_parser("list", help="List all study logs")
    subparsers.add_parser("summary", help="Show study and expense summary")

    args = parser.parse_args()
    service = TrackerService()

    try:
        if args.command == "add":
            entry = service.add_log(args.topic, args.hours, args.cost)
            print("Added:", entry)
        elif args.command == "list":
            print("Logs:", service.logs)
        elif args.command == "summary":
            print("Summary:", service.get_summary())
    except (ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
