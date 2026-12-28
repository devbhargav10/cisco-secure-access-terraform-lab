# Contributing

This repository is a focused Terraform lab for Cisco Secure Access destination-list resources.

## Standards

- Keep the lab small and easy to reproduce.
- Pin provider versions and explain beta or breaking-version dependencies.
- Never commit API keys, secrets, tenant identifiers, or populated local state.
- Do not add broad tenant-wide changes without documenting their scope and rollback.
- Include `terraform fmt`, `terraform validate`, and a reviewed plan in validation notes.
- Do not claim an apply was tested unless it was run against an authorized lab tenant.

## Pull requests

Describe the provider version, resources affected, permissions required, plan impact, and validation performed. Include redacted examples only.
