data "secureaccess_identity_types" "lab" {
  items = {
    "AD Users" = {}

  }
}

resource "secureaccess_dlp_custom_data_identifier" "lab" {
  name  = "tf-lab-identifier"
  terms = ["TF-LAB-SECRET"]

  threshold_ranges = [
    {
      minimum  = 1
      maximum  = -1
      severity = "low"
    }
  ]
}

resource "secureaccess_dlp_custom_classification" "lab" {
  name                = "tf-lab-classification"
  evaluation_strategy = "any"

  included_data_identifiers = [
    { id = secureaccess_dlp_custom_data_identifier.lab.id }
  ]
}

resource "secureaccess_dlp_real_time_rule" "lab" {
  name        = "tf-lab-dlp-rule"
  description = "Lab rule, monitor only"
  enabled     = true
  action      = "MONITOR"
  severity    = "INFO"

  data_classification_scannable_contexts = ["CONTENT"]
  data_classifications = [
    { id = secureaccess_dlp_custom_classification.lab.id }
  ]

  identities_included = [{ type_id = 34 }, { type_id = 9 },
    { type_id = data.secureaccess_identity_types.lab.items["AD Users"].id }

  ]

  all_destinations_scope = "FILES_AND_FORMS"
}
