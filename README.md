# Cisco Secure Access Terraform Lab

A learning lab that manages a Cisco Secure Access destination list with Terraform.

## Requirements
- Terraform 1.0 or later
- Cisco Secure Access API key with Destination Lists and Destinations (Read/Write)
- Provider CiscoDevNet/secureaccess 2.0.0-beta.0 (beta)

## Usage (PowerShell)
```powershell
$env:SECUREACCESS_API_KEY = "<your-key>"
$env:SECUREACCESS_API_KEY_SECRET = "<your-secret>"
terraform init
terraform plan
terraform apply
```

To remove the lab objects, run `terraform destroy`.
