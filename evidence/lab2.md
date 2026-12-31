# Lab 2: internet security
- 7 resources applied with Terraform
- Pass: block (example.net), warn (facebook.com), decryption and do-not-decrypt
- Pass: file inspection, eicar.txt blocked (Eicar-Test-Signature); control file loaded
- Pass: DNS blocked examplemalwaredomain.com and internetbadguys.com
- Note: secure.eicar.org was blocked by category, not file scan
- Not proven: PAC file (only DNS events checked)
- Not verified: sandboxing (file allowed as expected; no Malware Analytics account linked to view results)
