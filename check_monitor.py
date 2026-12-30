"""Policy check: every DLP rule in the .tf files must have action = "MONITOR"."""
import pathlib
import re
import sys

RULE = re.compile(r'^resource\s+"(secureaccess_dlp_\w*rule)"\s+"(\w+)"\s*\{(.*?)^\}', re.M | re.S)
ACTION = re.compile(r'^\s*action\s*=\s*(.+?)\s*$', re.M)

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
checked, failed = 0, 0
for path in sorted(root.glob("*.tf")):
    for kind, name, body in RULE.findall(path.read_text(encoding="utf-8-sig")):
        checked += 1
        found = ACTION.search(body)
        value = found.group(1) if found else "missing"
        if value != '"MONITOR"':
            failed += 1
            print(f"FAIL {path.name}: {kind}.{name} action = {value}")

print(f"{checked} DLP rule(s) checked, {failed} not on MONITOR")
sys.exit(1 if failed or not checked else 0)
