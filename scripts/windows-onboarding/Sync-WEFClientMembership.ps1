
#Requires -Modules ActiveDirectory

[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'High')]
param(
    [Parameter(Mandatory = $true)]
    [string]$SearchBase,

    [Parameter(Mandatory = $true)]
    [string]$GroupIdentity,

    [switch]$Apply,

    [string]$LogPath
)

$ErrorActionPreference = 'Stop'

function Write-Audit {
    param([string]$Message)

    $entry = "{0} {1}" -f (Get-Date -Format 'o'), $Message
    Write-Host $entry

    if ($LogPath) {
        Add-Content -LiteralPath $LogPath -Value $entry
    }
}

Write-Audit "=== AIOPS WEF Membership Sync ==="
Write-Audit "Mode: $(if ($Apply) { 'APPLY' } else { 'DRY-RUN' })"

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
            Write-Audit "[PASS] $($client.Name) - Already authorized"
            continue
        }

        if (-not $Apply) {
            Write-Audit "[DRY-RUN] $($client.Name) - Would add"
            continue
        }

        if ($PSCmdlet.ShouldProcess(
            $client.Name,
            "Add computer to $($group.Name)"
        )) {
            Add-ADGroupMember -Identity $group -Members $client
            Write-Audit "[ADDED] $($client.Name)"
        }
    }

    Write-Audit "Total clients checked: $($clients.Count)"
}
catch {
    Write-Audit "[ERROR] $($_.Exception.Message)"
    throw
}
