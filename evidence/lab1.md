# Lab 1: console rules into Terraform
- Imported the lab-drive-block DLP rule; default access rules left out on purpose
- Plan: existing resources show no changes or destroys
- Pass: check_monitor.py, all DLP rules on MONITOR
- Fail: a copy changed to BLOCK was rejected
