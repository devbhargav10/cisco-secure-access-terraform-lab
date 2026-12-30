"""Shared by all the Secure Access programs: login, API calls and safe CSV output."""
import base64
import csv
import getpass
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.sse.cisco.com"
PAGE = 50
REPORTS = pathlib.Path(__file__).resolve().parent / "reports"


def call(request):
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"HTTP {error.code} from {request.full_url.split('?')[0]}: "
                 f"{error.read().decode(errors='replace')[:300]}")
    except urllib.error.URLError as error:
        sys.exit(f"Connection failed: {error.reason}")


def get_token(key=None, secret=None):
    key = key or os.environ.get("SECUREACCESS_API_KEY") or getpass.getpass("API key: ")
    secret = secret or os.environ.get("SECUREACCESS_API_KEY_SECRET") or getpass.getpass("API secret: ")
    basic = base64.b64encode(f"{key}:{secret}".encode()).decode()
    return call(urllib.request.Request(
        f"{API}/auth/v2/token",
        data=b"grant_type=client_credentials",
        headers={"Authorization": f"Basic {basic}",
                 "Content-Type": "application/x-www-form-urlencoded"}))["access_token"]


def get_events(token, region, days):
    events, offset = [], 0
    while True:
        query = urllib.parse.urlencode(
            {"from": f"-{days}days", "to": "now", "limit": PAGE, "offset": offset})
        page = call(urllib.request.Request(
            f"{API}/reports.{region}/v2/dlp/realTime/events?{query}",
            headers={"Authorization": f"Bearer {token}"}))["events"]
        events += page
        if len(page) < PAGE:
            return events
        offset += PAGE


def safe(value):
    """Stop Excel from running a file name or URL as a formula."""
    text = "" if value is None else str(value)
    return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text


def write_csv(name, fields, rows):
    """Save into the reports folder next to these programs and return the path."""
    REPORTS.mkdir(exist_ok=True)
    path = REPORTS / name
    with open(path, "w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


SECRET_NAMES = re.compile(r"secret|password|passphrase|preshared|psk|token|apikey|api_key|provisioningkey", re.I)


def redact(value):
    """Blank out secrets (such as tunnel passphrases and connector keys) before saving."""
    if isinstance(value, dict):
        return {k: "(hidden)" if SECRET_NAMES.search(k) else redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value


def find_list(body):
    if isinstance(body, list):
        return body
    for name in ("data", "items", "results", "rules", "events"):
        if isinstance(body, dict) and isinstance(body.get(name), (list, dict)):
            return find_list(body[name])
    sys.exit(f"Unexpected response. Field names: {sorted(body) if isinstance(body, dict) else type(body)}")


def get_list(token, path, params=None, most=1000):
    """Read a list page by page. Returns up to `most` items."""
    items, previous = [], None
    while len(items) < most:
        query = urllib.parse.urlencode({**(params or {}), "limit": PAGE, "offset": len(items)})
        page = find_list(call(urllib.request.Request(
            f"{API}{path}?{query}", headers={"Authorization": f"Bearer {token}"})))
        if page and page == previous:
            print(f"  Warning: {path} repeated a page, so this list may be incomplete")
            break
        items += page
        previous = page
        if len(page) < PAGE:
            break
    return items[:most]


def save(name, items):
    """Save API results of any shape to CSV, one column per field."""
    rows = []
    for item in items:
        item = redact(item) if isinstance(item, dict) else {"value": item}
        rows.append({k: safe(json.dumps(v) if isinstance(v, (dict, list)) else v)
                     for k, v in item.items()})
    fields = list(dict.fromkeys(k for row in rows for k in row)) or ["no_results"]
    return write_csv(name, fields, rows)
