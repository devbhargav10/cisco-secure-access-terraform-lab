"""Show DLP events you have not been alerted about yet. Read-only.

Usage:  python dlp_alerts.py [--severity CRITICAL ALERT] [--region us|eu] [--watch 5]
Remembers what it has shown in dlp_python/reports/dlp_alerts_seen.json.
"""
import argparse
import collections
import json
import pathlib
import time

from dlp_report import FIELDS, collect
from sa_common import REPORTS, get_token, write_csv

SEEN = REPORTS / "dlp_alerts_seen.json"


def new_alerts(token, region, days, severities):
    seen = set(json.loads(SEEN.read_text(encoding="utf-8"))) if SEEN.exists() else set()
    current = [r for r in collect(token, region, days) if r["severity"] in severities]
    fresh = [r for r in current if r["eventId"] not in seen]
    return fresh, seen | {r["eventId"] for r in current}


def check(args):
    rows, seen = new_alerts(get_token(), args.region, args.days, set(args.severity))
    print(f"{time.strftime('%H:%M:%S')}  {len(rows)} new alert(s)")
    counts = collections.Counter((r["severity"], r["action"], r["rule"]) for r in rows)
    for (severity, action, rule), count in counts.most_common():
        print(f"  {count:5}  {severity:9} {action:8} {rule}")
    if rows:
        path = write_csv("dlp_new_alerts.csv", FIELDS, rows)
        print(f"  details in {path}")
    REPORTS.mkdir(parents=True, exist_ok=True)
    SEEN.write_text(json.dumps(sorted(seen)), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Alert on new DLP events.")
    parser.add_argument("--severity", nargs="+", default=["CRITICAL", "ALERT"])
    parser.add_argument("--region", choices=["us", "eu"], default="us")
    parser.add_argument("--days", type=int, default=1)
    parser.add_argument("--watch", type=int, metavar="MINUTES", help="keep checking")
    args = parser.parse_args()
    while True:
        check(args)
        if not args.watch:
            return
        time.sleep(max(args.watch, 1) * 60)


if __name__ == "__main__":
    main()
