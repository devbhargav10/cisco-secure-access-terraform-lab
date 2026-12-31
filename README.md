# Cisco Secure Access Terraform Lab

A hands-on lab for exploring Cisco Secure Access configuration with Terraform and read-only reporting scripts. The repository is organized by lab so you can follow individual exercises without treating the examples as a complete production deployment.

## What is included

| Lab / area | What it covers |
|---|---|
| Lab 1 | Destination-list and destination management using Terraform |
| Lab 2 | Internet security profile, destination lists, do-not-decrypt behavior, and laptop-scoped allow, warn, and block rules |
| Lab 3 | Read-only inventory of directory users and groups, with sample CSV data and Cisco's user-object import template |
| DLP | Custom data identifiers, classifications, and real-time DLP rules configured in **MONITOR** mode |
| Google Drive DLP | A separate real-time DLP rule example for cloud file activity, also configured in **MONITOR** mode |
| Python tools | Read-only DLP event exports, activity and inventory reports, SaaS rule inventory, combined HTML reporting, and new-event alerting |

The Terraform examples are independent exercises in one working directory. Review the resources and dependencies before running a plan that includes more than one lab.

## Prerequisites

- Terraform CLI (the version constraint is in `main.tf`)
- A Cisco Secure Access tenant for exercises that query or manage tenant resources
- Cisco Secure Access API credentials with only the permissions needed for the exercise
- Python 3 for the reporting tools (standard library only)

Some exercises require a lab roaming-computer identity or existing tenant objects. Read the comments in the relevant `.tf` file and verify prerequisites in your tenant before planning.

## Credentials and safety

The provider reads credentials from the environment. Set them in your shell rather than committing credentials to Terraform files:

```powershell
$env:SECUREACCESS_API_KEY = "<your-key>"
$env:SECUREACCESS_API_KEY_SECRET = "<your-secret>"
```

The Python tools use the same environment variables and prompt securely if they are not set.

- Never commit API keys, secrets, populated `.tfvars`, Terraform state, or plan files.
- Use a dedicated lab API key with least-privilege permissions.
- Inspect every Terraform plan and confirm the tenant, identities, destinations, rule priorities, and actions before applying.
- DLP rules in the committed examples are intended to remain in `MONITOR` mode. Run `python check_monitor.py .` before planning changes.
- Do not run `terraform apply` or `terraform destroy` against a customer or production tenant as part of these exercises.
- The examples are not a production-ready policy baseline. Adjust scope and test with approved identities and dummy data only.

## Repository layout

```text
.
├── lab2.tf
├── lab3.tf
├── dlp.tf
├── block_sensitive.tf
├── drive_dlp.tf
├── dlp_python/
│   ├── dlp_alerts.py
│   ├── dlp_report.py
│   ├── activity_report.py
│   ├── inventory.py
│   ├── saas_rules.py
│   ├── full_report.py
│   └── reports/                 # generated CSV/HTML output and alert state
└── lab3/
    ├── README.md
    ├── lab3_users_groups.csv
    ├── lab3_users_after_changes_groups.csv
    └── Cisco_SecureAccess_UserObject_Template.csv
```

## Start here

- [Future goals — 16-lab hands-on roadmap](FUTURE-GOALS.md)

Run non-mutating checks first:

```powershell
terraform fmt -check -recursive
terraform init -backend=false
terraform validate
python check_monitor.py .
python -m compileall -q dlp_python
```

For a tenant-backed exercise, initialize normally, create and review a plan, and apply only after confirming the exact changes:

```powershell
terraform init
terraform plan -out=lab.tfplan
terraform show lab.tfplan
# Apply only after reviewing the plan:
terraform apply lab.tfplan
```

Terraform commands operate on the configuration in the current working directory. Because this repository contains multiple lab configurations, do not assume that a root-level plan is limited to one lab.

## Lab 3: sample user and group data

The `lab3/` folder contains two synthetic CSV datasets for before/after directory membership exercises and the blank Cisco user-object CSV template. These are sample files, not real customer identities. See [lab3/README.md](lab3/README.md) for their intended use.

The root-level `lab3.tf` data sources query users and groups from the connected tenant; they do not create or import identities.

## Python reporting tools

Run the scripts from the repository root or another working directory. Generated reports and the alert de-duplication state are stored under `dlp_python/reports/`, next to the scripts, rather than in the caller's current directory.

Examples:

```powershell
python dlp_python/dlp_report.py --days 7 --region us
python dlp_python/dlp_alerts.py --days 1 --region us
python dlp_python/dlp_alerts.py --watch 5 --region us
python dlp_python/full_report.py --days 7 --region us
```

Use `--region eu` when your Secure Access logs are stored in the EU region. The alert script remembers event IDs in `dlp_python/reports/dlp_alerts_seen.json`; generated report files and this local state are intentionally ignored by Git.

The tools are read-only and require the DLP/activity reporting permissions described by the Cisco API. Treat exported reports as sensitive because they can contain user, application, file, and destination metadata. Matched content is not exported by the DLP event report.

## Validation and contribution

See [CONTRIBUTING.md](CONTRIBUTING.md) for the expected checks and pull-request details. Do not claim a live apply or API test unless it was actually performed against an authorized lab tenant.
