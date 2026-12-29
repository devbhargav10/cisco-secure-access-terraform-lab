# Switches the lab's Terraform DLP rules to MONITOR and removes the QUIC firewall block.
# Run as Administrator, in a window where the SECUREACCESS_ variables are set.
Set-Location "C:\Users\devbh\Downloads\Cisco-Study\secureaccess-lab"

foreach ($name in "dlp.tf", "block_sensitive.tf") {
    $path = Join-Path $PWD.Path $name
    $text = [IO.File]::ReadAllText($path).Replace('"BLOCK"', '"MONITOR"')
    [IO.File]::WriteAllText($path, $text)
}

terraform plan "-out=lab.tfplan"
if ($LASTEXITCODE -ne 0) { Write-Host "Plan failed. Nothing applied."; exit 1 }

$answer = Read-Host "Type yes if the plan shows only action BLOCK -> MONITOR changes"
if ($answer -ne "yes") { Write-Host "Nothing applied."; exit }

terraform apply lab.tfplan
if ($LASTEXITCODE -ne 0) { Write-Host "Apply failed. Firewall rule left in place."; exit 1 }

Remove-NetFirewallRule -DisplayName "lab-block-quic"
Write-Host "Now delete or disable lab-drive-block in the console."
