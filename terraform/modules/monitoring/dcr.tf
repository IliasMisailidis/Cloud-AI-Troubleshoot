resource "azurerm_monitor_data_collection_rule" "diagnostics" {
  depends_on = [azapi_resource.diagnostics_table]

  name                        = "dcr-aiops-diagnostics-dev"
  resource_group_name         = var.resource_group_name
  location                    = var.location
  data_collection_endpoint_id = azurerm_monitor_data_collection_endpoint.diagnostics.id

  destinations {
    log_analytics {
      workspace_resource_id = azurerm_log_analytics_workspace.this.id
      name                  = "aiops-log-analytics"
    }
  }

  data_flow {
    streams       = ["Custom-AIOpsDiagnostics"]
    destinations  = ["aiops-log-analytics"]
    output_stream = "Custom-AIOpsDiagnostics_CL"
    transform_kql = "source"
  }

  stream_declaration {
    stream_name = "Custom-AIOpsDiagnostics"

    column {
      name = "TimeGenerated"
      type = "datetime"
    }

    column {
      name = "Computer"
      type = "string"
    }

    column {
      name = "Severity"
      type = "string"
    }

    column {
      name = "Component"
      type = "string"
    }

    column {
      name = "DiagnosticAction"
      type = "string"
    }

    column {
      name = "Result"
      type = "string"
    }

    column {
      name = "CorrelationId"
      type = "string"
    }
  }

  tags = var.tags
}