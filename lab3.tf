# Lab 3: read the users and groups in Secure Access. Creates nothing.

data "secureaccess_identities" "users" {
  identity_type = "directory_user"
}

data "secureaccess_identities" "groups" {
  identity_type = "directory_group"
}

output "lab_users" {
  value = sort(keys(data.secureaccess_identities.users.items))
}

output "lab_groups" {
  value = sort(keys(data.secureaccess_identities.groups.items))
}
