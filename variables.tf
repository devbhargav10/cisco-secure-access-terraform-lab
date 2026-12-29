variable "destinations" {
  description = "Destinations in the lab destination list. Type is domain, url or ipv4."
  type = set(object({
    destination = string
    type        = optional(string, "domain")
    comment     = optional(string)
  }))

  default = [
    { destination = "example.org", comment = "Added later" },
    { destination = "example.com", comment = "Terraform test" },
  ]

  validation {
    condition     = alltrue([for d in var.destinations : contains(["domain", "url", "ipv4"], d.type)])
    error_message = "Each destination type must be domain, url or ipv4."
  }
}
