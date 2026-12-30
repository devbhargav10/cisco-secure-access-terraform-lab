"""Export Secure Access real-time DLP events to CSV and print a summary. Read-only.

Usage:  python dlp_report.py [--days 7] [--region us|eu] [--out dlp_events.csv]
Uses SECUREACCESS_API_KEY / SECUREACCESS_API_KEY_SECRET, or asks for them.
The API key needs the read scope reports.dlp:read. Standard library only.
"""
import argparse
import collections

from sa_common import get_events, get_token, safe, write_csv

FIELDS = ["detected", "severity", "action", "rule", "classifications", "matches",
          "fileName", "application", "destinationUrl", "identityId", "eventId"]


def to_row(event):
    rule = event.get("rule") or {}
    classes = rule.get("classifications") or []
    row = {
        "detected": event.get("detected"),
        "severity": event.get("severity"),
        "action": event.get("action"),
        "rule": rule.get("name"),
        "classifications": "; ".join(c.get("name", "") for c in classes),
        # Counts only: the matched text itself is sensitive, so it is not saved.
        "matches": sum(k.get("totalMatches") or 0
                       for c in classes for k in c.get("classifiers") or []),
        "fileName": event.get("fileName"),
        "application": (event.get("application") or {}).get("name"),
        "destinationUrl": event.get("destinationUrl"),
        "identityId": (event.get("identity") or {}).get("originId"),
        "eventId": event.get("eventId"),
    }
    return {name: safe(value) for name, value in row.items()}


def collect(token, region="us", days=7):
    return [to_row(e) for e in get_events(token, region, days)]


def main():
    parser = argparse.ArgumentParser(description="Export real-time DLP events to CSV.")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--region", choices=["us", "eu"], default="us",
                        help="where your logs are stored (Admin > Log Management)")
    parser.add_argument("--out", default="dlp_events.csv")
    args = parser.parse_args()

    rows = collect(get_token(), args.region, args.days)
    path = write_csv(args.out, FIELDS, rows)

    print(f"{len(rows)} event(s) in the last {args.days} day(s), saved to {path}")
    for column in ("rule", "severity", "action"):
        print(f"\nBy {column}:")
        for name, count in collections.Counter(r[column] for r in rows).most_common():
            print(f"  {count:5}  {name}")


if __name__ == "__main__":
    main()
