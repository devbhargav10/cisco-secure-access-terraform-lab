# Cisco Secure Access Terraform Lab

A focused Terraform learning lab for managing a Cisco Secure Access destination list and its destinations through the CiscoDevNet Secure Access provider.

This is a starting point for learning provider configuration and infrastructure-as-code workflows, not a complete Secure Access tenant deployment.

## Prerequisites

- Terraform CLI
- A Cisco Secure Access tenant and API credentials
- API permissions for Destination Lists and Destinations (Read/Write)
- The CiscoDevNet Secure Access provider version pinned in the Terraform configuration

The current configuration pins provider version `2.0.0-beta.0`, a beta release. Review provider release notes and schema changes before upgrading or using it for important environments.

## Configure credentials

PowerShell:

```powershell
$env:SECUREACCESS_API_KEY = "<your-key>"
$env:SECUREACCESS_API_KEY_SECRET = "<your-secret>"
```

Do not place real values in source files, commit them, or include them in screenshots or logs. Use a dedicated API key with the minimum permissions required by the lab.

## Run the lab

```powershell
terraform init
terraform fmt -check
terraform validate
terraform plan "-out=lab.tfplan"
```

Review the plan and confirm the target tenant and intended resources. Then apply that saved plan, so Terraform makes only the changes you reviewed:

```powershell
terraform apply lab.tfplan
```

Read the ID of the destination list:

```powershell
terraform output destination_list_id
```

## Change destinations

Edit the default of the `destinations` variable in `variables.tf`, or override it in a `terraform.tfvars` file (ignored by Git):

```hcl
destinations = [
  { destination = "example.net", comment = "My test entry" }
]
```

An override replaces the whole default list. `type` defaults to `domain`; `url` and `ipv4` are also allowed.

To remove resources created by the lab, inspect the destroy plan first:

```powershell
terraform plan -destroy
terraform destroy
```

Destroy is a real change to the Secure Access tenant. Confirm the plan and make sure the destination list is not shared with another workflow.

## Recommended workflow

1. Authenticate with a dedicated lab API key.
2. Initialize the pinned provider.
3. Format and validate the configuration.
4. Review the plan and confirm the target tenant.
5. Apply only the intended lab resources.
6. Verify the destination list in the Secure Access console or API.
7. Record the provider version and observed result.

## References

- [Terraform Registry: CiscoDevNet Secure Access provider](https://registry.terraform.io/providers/CiscoDevNet/secureaccess/latest)
- [Terraform CLI documentation](https://developer.hashicorp.com/terraform/cli)

## Limitations

- The provider version currently pinned is a beta release.
- This is a focused learning lab, not a production landing zone.
- It does not configure a complete Secure Access deployment, identity integration, endpoint rollout, or enterprise policy design.

See [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes.
