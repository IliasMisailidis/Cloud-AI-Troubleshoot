# Custom Log Analytics table
# Schema will be provisioned using Azure AzAPI Provider.
resource "azapi_resource" "diagnostics_table" {
  type      = "Microsoft.OperationalInsights/workspaces/tables@2022-10-01"
  name      = "AIOpsDiagnostics_CL"
  parent_id = azurerm_log_analytics_workspace.this.id

  body = {
    properties = {
      plan = "Analytics"

      schema = {
        name = "AIOpsDiagnostics_CL"

        columns = [
          {
            name = "TimeGenerated"
            type = "dateTime"
          },
          {
            name = "Computer"
            type = "string"
          },
          {
            name = "Severity"
            type = "string"
          },
          {
            name = "Component"
            type = "string"
          },
          {
            name = "DiagnosticAction"
            type = "string"
          },
          {
            name = "Result"
            type = "string"
          },
          {
            name = "CorrelationId"
            type = "string"
          }
        ]
      }

      retentionInDays = 30
    }
  }
}