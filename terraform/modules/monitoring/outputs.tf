output "workspace_id" {
  description = "Azure Resource ID of the Log Analytics Workspace"
  value       = azurerm_log_analytics_workspace.this.id
}

output "workspace_name" {
  description = "Name of the Log Analytics Workspace"
  value       = azurerm_log_analytics_workspace.this.name
}

output "workspace_resource_id" {
  description = "Workspace Resource ID for Azure Monitor integrations"
  value       = azurerm_log_analytics_workspace.this.id
}