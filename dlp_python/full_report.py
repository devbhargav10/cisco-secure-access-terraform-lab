"""Central program: run every collector and build one HTML report. Read-only.

Usage:  python full_report.py [--days 7] [--region us|eu]
"""
import argparse
import collections
import html
import time

import activity_report
import dlp_report
import inventory
import saas_rules
from sa_common import REPORTS, get_list, get_token, save, write_csv


def table(title, headings, rows):
    cells = lambda tag, row: "".join(f"<{tag}>{html.escape(str(v))}</{tag}>" for v in row)
    body = "".join(f"<tr>{cells('td', r)}</tr>" for r in rows)
    return f"<h2>{html.escape(title)}</h2><table><tr>{cells('th', headings)}</tr>{body}</table>"


def main():
    parser = argparse.ArgumentParser(description="Full Secure Access report.")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--region", choices=["us", "eu"], default="us")
    args = parser.parse_args()
    token = get_token()
    status, parts = [], []

    def section(name, work):
        try:
            status.append((name, "OK", work()))
        except SystemExit as error:
            status.append((name, "FAILED", str(error)))
        print(f"{status[-1][1]:7} {name}: {status[-1][2]}")

    def dlp():
        rows = dlp_report.collect(token, args.region, args.days)
        write_csv("dlp_events.csv", dlp_report.FIELDS, rows)
        counts = collections.Counter((r["rule"], r["severity"], r["action"]) for r in rows)
        parts.append(table("DLP events", ["Rule", "Severity", "Action", "Events"],
                           [(*key, n) for key, n in counts.most_common()]))
        return f"{len(rows)} events"

    def activity():
        events = activity_report.collect(token, args.region, args.days)
        save("activity.csv", events)
        counts = collections.Counter(
            (str(e.get("type")), str(e.get("verdict"))) for e in events)
        parts.append(table("Activity (latest 1000 events at most)", ["Type", "Verdict", "Events"],
                           [(*key, n) for key, n in counts.most_common()]))
        return f"{len(events)} events"

    def listing(name, fetch):
        def work():
            items = fetch()
            save(name + ".csv", items)
            parts.append(table(name.replace("_", " "), ["Name", "Action or status", "Enabled"], [
                (i.get("name") or i.get("ruleName") or i.get("id"),
                 i.get("action") or i.get("ruleAction") or i.get("status") or "",
                 i.get("enabled", i.get("ruleIsEnabled", ""))) for i in items]))
            return f"{len(items)} items"
        section(name, work)

    section("dlp_events", dlp)
    section("activity", activity)
    listing("saas_rules", lambda: saas_rules.collect(token))
    for name, path in inventory.SECTIONS.items():
        listing(name, lambda path=path: get_list(token, path))

    REPORTS.mkdir(exist_ok=True)
    path = REPORTS / f"full_report_{time.strftime('%Y%m%d_%H%M%S')}.html"
    path.write_text(
        "<!doctype html><meta charset='utf-8'><title>Secure Access report</title>"
        "<style>body{font-family:sans-serif;margin:24px}table{border-collapse:collapse}"
        "th,td{border:1px solid #bbb;padding:4px 10px;text-align:left}</style>"
        f"<h1>Secure Access report</h1><p>Created {time.strftime('%d %b %Y %H:%M')}, "
        f"events from the last {args.days} day(s)</p>"
        + table("Collection status", ["Section", "Result", "Detail"], status)
        + "".join(parts), encoding="utf-8")
    print(f"\nReport: {path}")


if __name__ == "__main__":
    main()
