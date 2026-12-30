"""Export recent internet and private access activity. Read-only. Key needs reports read access.

Usage:  python activity_report.py [--days 1] [--region us|eu] [--max 1000]
"""
import argparse
import collections

from sa_common import get_list, get_token, save


def collect(token, region="us", days=1, most=1000):
    return get_list(token, f"/reports.{region}/v2/activity",
                    {"from": f"-{days}days", "to": "now"}, most)


def main():
    parser = argparse.ArgumentParser(description="Export activity.")
    parser.add_argument("--days", type=int, default=1)
    parser.add_argument("--region", choices=["us", "eu"], default="us")
    parser.add_argument("--max", type=int, default=1000)
    args = parser.parse_args()
    events = collect(get_token(), args.region, args.days, args.max)
    print(f"{len(events)} event(s), saved to {save('activity.csv', events)}")
    if len(events) == args.max:
        print("  Reached the limit, so there may be more. Raise it with --max.")
    for column in ("type", "verdict"):
        print(f"\nBy {column}:")
        for name, count in collections.Counter(str(e.get(column)) for e in events).most_common():
            print(f"  {count:5}  {name}")


if __name__ == "__main__":
    main()
