# Contributing

Thanks for helping improve the Cisco Secure Access Terraform lab. The repository contains several independent exercises: destination lists, internet security, directory inventory, DLP policy examples, Google Drive DLP, and read-only Python reporting tools. Keep documentation and examples aligned with the actual files.

## Before changing a lab

- Identify which lab and tenant resources the change affects.
- Keep examples scoped to explicitly named lab identities wherever possible.
- Keep DLP rule actions set to `MONITOR`. The repository check enforces this for Terraform DLP rule resources.
- Use synthetic identities, dummy files, and non-production test data in examples.
- Document required API permissions, provider assumptions, resource dependencies, and any tenant-side prerequisites.
- Do not commit API credentials, populated `.tfvars`, Terraform state, plan files, generated reports, or alert-state files.

## Python tools

- Keep collection/reporting commands read-only unless a change is explicitly documented and reviewed.
- Write generated artifacts and local state under `dlp_python/reports/` using paths anchored to the script location, not the caller's current working directory.
- Do not export matched sensitive text from DLP events.
- Preserve safe CSV output behavior and avoid leaking credentials or tokens in errors and logs.

## Lab 3 sample files

Keep the two synthetic user/group CSV datasets and Cisco's blank user-object template under `lab3/`. Preserve their headers and document whether a file is sample input, before/after data, or a vendor template. Do not add real user records.

## Checks

Run the checks that apply to your change:

```powershell
terraform fmt -check -recursive
terraform init -backend=false
terraform validate
python check_monitor.py .
python -m compileall -q dlp_python
```

If Terraform validation needs provider initialization or network access, report that limitation rather than implying the check passed. Do not run `terraform apply` or `terraform destroy` as part of routine contribution validation.

## Pull requests

Include:

- The lab or scripts changed and the reason for the change.
- Any provider/API permissions or tenant prerequisites.
- The output of the formatting, validation, DLP monitor, and Python checks that you ran.
- Whether validation was static/local or performed against an authorized lab tenant.
- Redacted plan excerpts only when useful. Never attach secrets, state files, or customer data.
