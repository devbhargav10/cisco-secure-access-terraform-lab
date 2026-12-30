"""List what is configured: internet security, private access and branch. Read-only.

Key needs read access to policies and deployments.
"""
from sa_common import get_list, get_token, save

SECTIONS = {
    "access_rules": "/policies/v2/rules",
    "destination_lists": "/policies/v2/destinationlists",
    "private_resources": "/policies/v2/privateResources",
    "connector_groups": "/deployments/v2/connectorGroups",
    "connectors": "/deployments/v2/connectorAgents",
    "network_tunnel_groups": "/deployments/v2/networktunnelgroups",
}


def main():
    token = get_token()
    for name, path in SECTIONS.items():
        try:
            items = get_list(token, path)
            print(f"{len(items):5}  {name}  -> {save(name + '.csv', items)}")
        except SystemExit as error:
            print(f"FAILED {name}: {error}")


if __name__ == "__main__":
    main()
