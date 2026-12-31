# Lab 3: directory user and group samples

This folder contains synthetic CSV examples for the directory identity exercise.

| File | Purpose |
|---|---|
| `lab3_users_groups.csv` | Sample starting user records and group memberships |
| `lab3_users_after_changes_groups.csv` | Sample records after membership changes |
| `Cisco_SecureAccess_UserObject_Template.csv` | Blank Cisco user-object CSV template; retain the vendor-provided column names |

All user names, email addresses, and directory paths in the two sample datasets are fictional lab data. Do not replace them with customer or employee records in this public repository.

The Terraform data sources in the root-level `lab3.tf` file query users and groups from the connected Secure Access tenant. They are read-only and do not import these CSV files or create identities. Use the template only when preparing a separate, explicitly approved user-object import workflow.
