resource "secureaccess_dlp_custom_data_identifier" "confidential" {
  name             = "tf-lab-confidential-word"
  terms            = ["confidential"]
  threshold_ranges = [{ minimum = 1, maximum = -1, severity = "high" }]
}

# 32 hex characters, near a word that suggests a key
resource "secureaccess_dlp_custom_data_identifier" "api_key" {
  name             = "tf-lab-api-key"
  patterns         = ["\\b[0-9a-f]{32}\\b"]
  proximity        = ["api_key", "api key", "secret"]
  threshold_ranges = [{ minimum = 1, maximum = -1, severity = "critical" }]
}

resource "secureaccess_dlp_custom_classification" "sensitive" {
  name                = "tf-lab-sensitive"
  evaluation_strategy = "any"
  included_data_identifiers = [
    { id = secureaccess_dlp_custom_data_identifier.confidential.id },
    { id = secureaccess_dlp_custom_data_identifier.api_key.id }
  ]
}

resource "secureaccess_dlp_real_time_rule" "sensitive" {
  name                                   = "tf-lab-block-sensitive"
  severity                               = "CRITICAL"
  enabled                                = true
  action                                 = "MONITOR"
  data_classification_scannable_contexts = ["CONTENT"]
  data_classifications = [
    { id = secureaccess_dlp_custom_classification.sensitive.id }
  ]
  # macOS/Windows devices
  identities_included    = [{ type_id = 34 }, { type_id = 9 }]
  all_destinations_scope = "FILES_AND_FORMS"
}
