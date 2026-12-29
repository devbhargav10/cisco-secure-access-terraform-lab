resource "secureaccess_network_object" "branch_lan" {
  name        = "tf-branch-lan"
  description = "Lab network"
  type        = "network"
  value       = "192.168.10.0/24"
}
