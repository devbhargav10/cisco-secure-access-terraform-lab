terraform {
  required_version = ">= 1.3"

  required_providers {
    secureaccess = {
      source  = "CiscoDevNet/secureaccess"
      version = "2.0.0-beta.0"
    }
  }
}

provider "secureaccess" {}
