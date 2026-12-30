# Lab 2: internet security. Every rule applies to this laptop only.
# Uses secureaccess_roaming_computer.laptop, already declared in your folder.

data "secureaccess_threat_category" "default" {
  name = "Default Web Settings"
}

data "secureaccess_notification_page" "default" {
  name = "Default Settings"
}

# A warn rule needs a category or application, not a destination list
data "secureaccess_content_categories" "warn" {
  items = { "Social Networking" = {} }
}

locals {
  laptop = [secureaccess_roaming_computer.laptop.origin_id]
}

resource "secureaccess_destination_list" "block" {
  name         = "tf-lab2-block"
  destinations = [{ destination = "example.net", type = "domain" }]
}

resource "secureaccess_destination_list" "inspect" {
  name = "tf-lab2-inspect"
  destinations = [
    for d in [
      "example.com", "example.org", "eicar.org", "opendnstest.com",
      "internetbadguys.com", "examplemalwaredomain.com", "gist.githubusercontent.com", "gist.githubusercontent.com"
    ] : { destination = d, type = "domain" }
  ]
}

# example.org is left encrypted, to compare with example.com
resource "secureaccess_do_not_decrypt_list" "lab" {
  name         = "tf-lab2-no-decrypt"
  destinations = [{ destination = "example.org" }]
}

resource "secureaccess_security_profile" "lab" {
  name                   = "tf-lab2-web-profile"
  type                   = "internet"
  threat_category_id     = tonumber(data.secureaccess_threat_category.default.id)
  notification_page_id   = tonumber(data.secureaccess_notification_page.default.id)
  decryption             = "enabled"
  do_not_decrypt_list_id = tonumber(secureaccess_do_not_decrypt_list.lab.id)
  file_inspection        = true
  malware_analytics      = true
}

resource "secureaccess_access_rule" "block" {
  name                         = "tf-lab2-block"
  traffic_type                 = "PUBLIC_INTERNET"
  action                       = "block"
  priority                     = 1
  enabled                      = true
  log_level                    = "LOG_ALL"
  source_identity_ids          = local.laptop
  destination_list_ids         = [tonumber(secureaccess_destination_list.block.id)]
  internet_security_profile_id = tonumber(secureaccess_security_profile.lab.id)
}

resource "secureaccess_access_rule" "warn" {
  name                             = "tf-lab2-warn"
  traffic_type                     = "PUBLIC_INTERNET"
  action                           = "warn"
  priority                         = 2
  enabled                          = true
  log_level                        = "LOG_ALL"
  source_identity_ids              = local.laptop
  destination_content_category_ids = [tonumber(data.secureaccess_content_categories.warn.items["Social Networking"].id)]
  internet_security_profile_id     = tonumber(secureaccess_security_profile.lab.id)
  depends_on                       = [secureaccess_access_rule.block]
}

resource "secureaccess_access_rule" "inspect" {
  name                         = "tf-lab2-inspect"
  traffic_type                 = "PUBLIC_INTERNET"
  action                       = "allow"
  priority                     = 3
  enabled                      = true
  log_level                    = "LOG_ALL"
  source_identity_ids          = local.laptop
  destination_list_ids         = [tonumber(secureaccess_destination_list.inspect.id)]
  internet_security_profile_id = tonumber(secureaccess_security_profile.lab.id)
  depends_on                   = [secureaccess_access_rule.warn]
}
