resource "azurerm_monitor_data_collection_endpoint" "diagnostics" {
  name                          = "dce-aiops-diagnostics-dev"
  resource_group_name           = var.resource_group_name
  location                      = var.location
  kind                          = "Linux"
  public_network_access_enabled = true

  tags = var.tags
}