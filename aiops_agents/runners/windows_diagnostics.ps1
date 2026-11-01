
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("Get-NetworkAdapters")]
    [string]$Action,

    [string]$CorrelationId = [guid]::NewGuid().ToString()
)

$ErrorActionPreference = "Stop"

try {
    switch ($Action) {
        "Get-NetworkAdapters" {
            $adapters = @(
                Get-NetAdapter | Select-Object `
                    Name,
                    InterfaceDescription,
                    Status,
                    LinkSpeed,
                    MacAddress
            )

            $result = [PSCustomObject]@{
                CorrelationId = $CorrelationId
                ComputerName  = $env:COMPUTERNAME
                Action        = $Action
                Status        = "Success"
                TimestampUtc  = (Get-Date).ToUniversalTime().ToString("o")
                AdapterCount  = $adapters.Count
                Data          = $adapters
            }
        }
    }

    $result | ConvertTo-Json -Depth 5 -Compress
}
catch {
    [PSCustomObject]@{
        CorrelationId = $CorrelationId
        ComputerName  = $env:COMPUTERNAME
        Action        = $Action
        Status        = "Failed"
        Error         = $_.Exception.Message
        TimestampUtc  = (Get-Date).ToUniversalTime().ToString("o")
    } | ConvertTo-Json -Compress

    exit 1
}
