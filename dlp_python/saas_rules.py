"""List SaaS API DLP rules. Read-only. Key needs policies.dlp read access."""
from sa_common import get_list, get_token, save


def collect(token):
    return get_list(token, "/policies/v2/dlp/saasApi/rules")


if __name__ == "__main__":
    rules = collect(get_token())
    print(f"{len(rules)} SaaS API rule(s), saved to {save('saas_rules.csv', rules)}")
    for rule in rules:
        print(f"  {rule.get('name')}  action={rule.get('action')}  enabled={rule.get('enabled')}")
