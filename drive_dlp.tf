# __generated__ by Terraform
# Please review these resources and move them into your main configuration files.

# __generated__ by Terraform from "c9198d4d-67dc-45f3-98a5-b94842737d52"
resource "secureaccess_dlp_real_time_rule" "drive" {
  action                                 = "MONITOR"
  all_destinations_scope                 = "FILES_AND_FORMS"
  application_categories_excluded        = null
  application_categories_included        = null
  applications_excluded                  = null
  applications_included                  = null
  data_classification_scannable_contexts = ["CONTENT"]
  data_classifications = [
    {
      id   = "39ed0f9e-15ba-488a-9f3a-c4956e1e78c7"
      name = "tf-lab-sensitive"
    },
  ]
  description                    = null
  destination_list_excluded_ids  = null
  destination_list_included_ids  = null
  email_notification_template_id = null
  email_notify_actor             = null
  email_notify_actors_manager    = null
  email_notify_custom_recipients = null
  enabled                        = true
  file_labels                    = null
  file_size_configuration_type   = "ALL"
  file_size_from                 = null
  file_size_from_unit            = null
  file_size_to                   = null
  file_size_to_unit              = null
  file_type_groups_excluded      = null
  file_type_groups_included      = null
  file_types_excluded            = null
  file_types_included            = null
  identities_excluded            = null
  identities_included = [
    {
      id      = 687292305
      type_id = 34
    },
  ]
  name                             = "lab-drive-block"
  notification_popup               = true
  notification_template_id         = "00000000-0000-0000-0000-000000000000"
  override_block                   = false
  private_resource_groups_excluded = null
  private_resource_groups_included = null
  private_resources_excluded       = null
  private_resources_included       = null
  severity                         = "ALERT"
  unclassified_files_scan          = false
}
