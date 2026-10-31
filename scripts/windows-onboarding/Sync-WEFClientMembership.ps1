
#Requires -Modules ActiveDirectory

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$SearchBase,

    [Parameter(Mandatory = $true)]
    [string]$GroupIdentity
)

$ErrorActionPreference = 'Stop'

Write-Host "=== AIOPS WEF Client Membership Audit ===" -ForegroundColor Cyan
Write-Host "Mode: DRY-RUN (Read Only)"

try {
    $group = Get-ADGroup -Identity $GroupIdentity
    $clients = @(Get-ADComputer -SearchBase $SearchBase -Filter *)

    $members = @(
        Get-ADGroupMember -Identity $group |
        Where-Object ObjectClass -eq 'computer' |
        Select-Object -ExpandProperty DistinguishedName
    )

    foreach ($client in $clients) {
        if ($client.DistinguishedName -in $members) {
            Write-Host "[PASS] $($client.Name) - Already authorized" -ForegroundColor Green
        }
        else {
            Write-Host "[PENDING] $($client.Name) - Would add to WEF group" -ForegroundColor Yellow
        }
    }

    Write-Host "Total clients checked: $($clients.Count)"
}
catch {
    Write-Error "Audit failed: $($_.Exception.Message)"
}
