# Future Goals — Cisco Secure Access Hands-on Labs

**Created:** 31 December 2026  
**Purpose:** Track the practical labs to complete from the studied Cisco Secure Access course topics. This roadmap records future work and evidence gaps; it does not claim that every feature has been configured or tenant-verified.

The lab numbers below are the new canonical numbering and replace the earlier Lab 0–7 numbering.

## Lab tracker

| Lab | Topic | Related phase(s) | Status | Evidence / next action |
|---:|---|---|---|---|
| 1 | Tenant, licences, roles and API keys | 2 | Done | Existing lab completed. |
| 2 | Translate console rules into Terraform | 2 | Done | Existing lab completed. |
| 3 | DNS security, web rules, HTTPS decryption and file inspection | 5 | Done | Existing lab completed. |
| 4 | PAC file and traffic steering | 5 | Needs evidence | Re-run and save repeatable validation showing the PAC decision and resulting traffic path. |
| 5 | Users, groups, mover and leaver lifecycle | 4 | Done | Existing lab completed. |
| 6 | SAML sign-in and automatic user synchronisation | 4 | To do | Configure an available test identity provider and validate authentication separately from user provisioning. |
| 7 | AWS resource connector and private application | 6 | AWS lab pending | Build a test AWS resource connector and verify private-app reachability. |
| 8 | ZTA client and browser access, including private access rules | 6 | AWS / enrolment dependency | Complete Lab 6 first if identity-provider enrolment is required; then validate client and browser access paths and policy decisions. |
| 9 | AWS IPsec tunnel and routing, with IPS | 3, 5 | AWS lab pending | Validate tunnel state, routes, return path and intended IPS inspection path. |
| 10 | DLP, including SaaS API DLP and cloud uploads | 7 | Needs saved test evidence | Real-time DLP and Google Drive/cloud-upload rules are configured, and dummy data has triggered events. Capture a repeatable evidence set covering the rule, test file/content, event and observed monitor outcome. |
| 11 | Cloud malware protection | 7 | To do | Exercise supported test cases and record detection and policy outcomes. |
| 12 | Sandboxing with Malware Analytics | 7 | Blocked: account access | Resume when required account or service access is available. Do not mark complete without access and evidence. |
| 13 | AI Guardrails | 7 | Needs saved test evidence | AI Guardrails have been tested and rules created. Save representative prompt/content cases, rule configuration and resulting event/outcome evidence so the lab can be repeated. |
| 14 | Remote browser isolation | 7 | To do | Validate an eligible isolated browsing flow and capture the policy and user experience. |
| 15 | Endpoint security integration | 7 | Dependency check | Identify available endpoint/security tools and integrations before defining the executable test. |
| 16 | Remote access VPN | 8 | To do | Build and validate a remote-access VPN workflow, including authentication, client/profile, traffic steering and reachability as applicable. |

**Status key:** Done means the lab is recorded as completed. Needs evidence means configuration or rules exist, but a saved, repeatable test result is still missing. To do / pending means not yet completed. A dependency or access blocker must remain visible rather than being counted as completion.

## Priority plan — 1 January 2027

The immediate priority is to use the available licence window, currently expected to end on **9 January 2027**. Confirm the actual entitlement and expiry in the tenant before relying on that date.

### First priority: AWS-dependent labs

1. **Lab 6 — SAML and automatic user sync** first, because Lab 8 may require a test identity to enrol in ZTA.
2. **Lab 7 — AWS resource connector and private application.**
3. **Lab 8 — ZTA client, browser access and private access rules.**
4. **Lab 9 — AWS IPsec tunnel, routing and IPS.**

Have AWS sign-in and the intended AWS region ready. If available, also prepare a test identity provider such as Microsoft Entra ID, Okta or Duo. Use test resources and record anything that needs cleanup.

### Next: labs that do not require a VM

- **Lab 10 — DLP and SaaS API DLP:** capture repeatable evidence for existing real-time and cloud-upload rules.
- **Lab 13 — AI Guardrails:** capture repeatable evidence for the tested rules.
- **Lab 14 — Remote browser isolation.**

### Then, as time and access allow

- **Lab 16 — Remote access VPN.**
- **Lab 11 — Cloud malware protection.**
- **Lab 12 — Sandboxing with Malware Analytics**, once account access is available.
- **Lab 15 — Endpoint security integration**, after confirming available tools.
- **Lab 4 — PAC file and traffic steering**, to close the outstanding evidence gap.

## Lab evidence checklist

For each lab, save enough evidence that the exercise can be repeated and reviewed:

- Objective, prerequisites, tenant/licence requirements and test topology.
- Configuration steps and relevant policy/rule names, with secrets and personal data removed.
- Test identity, source/destination and traffic or file scenario.
- Expected result versus observed result.
- Screenshots or exported events/logs with timestamps where available.
- Troubleshooting notes and cleanup steps, especially for AWS resources.
- Final status: **Done**, **Needs evidence**, **Blocked**, or **To do**.

## Repository-specific implementation notes

This repository already contains Terraform examples and read-only reporting scripts for selected labs. Treat the tracker as the broader learning roadmap, not a claim that all 16 labs are implemented in Terraform.

- Keep Terraform changes scoped to the relevant lab and inspect plans before applying.
- Preserve DLP rules in **MONITOR** mode unless an explicitly approved test requires otherwise.
- Use synthetic identities and dummy files/content. Do not use customer data.
- Never commit API keys, secrets, tokens, populated variable files, Terraform state, plan files or private certificates.
- Do not run `terraform apply` or `terraform destroy` against a customer or production tenant.
- Record whether evidence came from study, a local simulation, a lab tenant or an AWS test environment.

Studying a feature is not the same as practising it, and a successful lab is not automatically proof of production readiness.
