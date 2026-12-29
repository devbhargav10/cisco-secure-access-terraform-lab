resource "secureaccess_destination_list" "test" {
  name         = "tf-lab-test"
  destinations = var.destinations
}
