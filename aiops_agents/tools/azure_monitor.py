
import os
from datetime import timedelta

from azure.identity import AzureCliCredential
from azure.monitor.query import LogsQueryClient, LogsQueryStatus


def get_recent_diagnostics(limit=5):
    """Retrieve recent diagnostic events from Azure Log Analytics."""

    workspace_id = os.environ["AIOPS_LOG_WORKSPACE_ID"]

    query = f"""
    AIOpsDiagnostics_CL
    | top {int(limit)} by TimeGenerated desc
    | project TimeGenerated, Computer, Severity,
              Component, DiagnosticAction, Result, CorrelationId
    """

    with AzureCliCredential() as credential:
        with LogsQueryClient(credential) as client:
            response = client.query_workspace(
                workspace_id=workspace_id,
                query=query,
                timespan=timedelta(days=7),
            )

    if response.status != LogsQueryStatus.SUCCESS:
        raise RuntimeError("Azure Monitor query did not complete successfully")

    events = []

    for table in response.tables:
        columns = list(table.columns)

        for row in table.rows:
            events.append(dict(zip(columns, row)))

    return events
