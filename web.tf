resource "secureaccess_roaming_computer" "laptop" {
  name = var.laptop_name
}

resource "secureaccess_roaming_computer_web_security_override" "laptop" {
  enabled_origin_ids = [secureaccess_roaming_computer.laptop.origin_id]
}

variable "laptop_name" {
  type = string
}
