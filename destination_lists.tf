resource "secureaccess_destination_list" "test" {
  name = "tf-lab-test"
  destinations = [
    { destination = "example.org", type = "domain", comment = "Added later" },
    {
      destination = "example.com"
      type        = "domain"
      comment     = "Terraform test"
    }
  ]
}

