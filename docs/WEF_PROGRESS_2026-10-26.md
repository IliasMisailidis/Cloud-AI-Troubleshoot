# Enterprise Agentic AIOps — Windows Event Forwarding Progress (2026-10-26)

## Scope and topology
- Domain: `ad.aiops.test`; domain controller and temporary Windows Event Collector: `TestServer.ad.aiops.test` (TESTSERVER).
- Source Windows 11 workstation: `AIOPS-WIN11.ad.aiops.test` in OU `AIOPS-Workstations`.
- Domain security group: `SG-AIOPS-WEF-Clients` includes `AIOPS-WIN11$`.
- Collector subscription: `AIOPS-Windows-Clients-Events`, source-initiated, destination `ForwardedEvents`.
- Client Subscription Manager policy: `Server=http://TestServer.ad.aiops.test:5985/wsman/SubscriptionManager/WEC,Refresh=60`.

## Verified end-to-end event forwarding
- Source forwarding for Application error/warning/critical, System error/warning/critical, and Security Event ID 4625 was validated.
- Security 4625 created on AIOPS-WIN11 at 18:11:51 was observed in TESTSERVER ForwardedEvents with source MachineName `AIOPS-WIN11.ad.aiops.test`.
- Application 4096, System 10016, and EventForwarder 111 also observed.
- `wecutil gr "AIOPS-Windows-Clients-Events"`: Active, LastError 0, heartbeat observed.
- Do not infer Azure ingestion of ForwardedEvents from these on-prem PASS results; DCR/AMA forwarding of ForwardedEvents remains pending.

## GPO hardening and onboarding prerequisites
1. Backup taken **before** modifying `GPO-AIOPS-Windows-Event-Forwarding`: `C:\AIOPS\GPO-Backups`, backup ID `4ffac984-daec-494d-8dbf-65971a0e6079`.
2. Existing WEF GPO is linked to `AIOPS-Workstations`. The separate `GPO-AIOPS-Workstations-Baseline` was retained unchanged.
3. Group Policy Preferences > Local Users and Groups: built-in `Event Log Readers`, **Update** action; add `NT AUTHORITY\NETWORK SERVICE`, **ADD**; do not delete existing members.
4. Client `gpupdate /target:computer /force` completed; `Get-LocalGroupMember -Group "Event Log Readers"` confirmed `NT AUTHORITY\NETWORK SERVICE` is a member.
5. `gpresult /scope computer /r` showed both `GPO-AIOPS-Windows-Event-Forwarding` and `GPO-AIOPS-Workstations-Baseline` applied from TESTSERVER at 18:57:18, and membership in `SG-AIOPS-WEF-Clients`.
6. **Important evidence limitation:** NETWORK SERVICE had previously been added manually, so its presence alone does not prove GPP created the membership. Validate zero-touch onboarding on a clean second Windows client.
7. Client WinRM listener observed: HTTP 5985, enabled; WinRM service settings showed Basic=false, Kerberos=true, Negotiate=true, AllowUnencrypted=false, CredSSP=false. The WEF source-initiated model does not require inbound WinRM access to each endpoint; avoid unnecessary firewall changes.
8. In GPO > Computer Configuration > Policies > Windows Settings > Security Settings > System Services, configured `Windows Remote Management (WS-Management)` startup to **Automatic**, service permissions **Not Defined**. Screenshot verified policy values.
9. Final client `gpupdate /target:computer /force` and `Get-Service WinRM | Select Name,Status,StartType` reported PASS: WinRM Running / Automatic.

## Security and operations notes
- Keep GPO and WEC source authorization scoped to intended endpoints. AD security-group membership is not automatically created by a computer GPO.
- Avoid enabling Basic authentication, unencrypted WinRM, or broad inbound management firewall rules.
- Back up GPO before future changes and validate with a clean client before declaring enterprise zero-touch onboarding complete.
- No secrets, credentials, internal screenshots, or production tokens are stored in this note.

## Pending — resume at Step 286.164
1. Join a **second clean Windows client** to the OU and validate GPP local group membership, WinRM service startup, and WEF delivery without manual remediation.
2. Decide and implement controlled automatic maintenance of `SG-AIOPS-WEF-Clients` membership (separate from GPO).
3. Extend Azure Monitor AMA/DCR to collect collector `ForwardedEvents`, then validate records in Log Analytics with KQL.
4. Integrate collected telemetry into read-only AI triage workflows and preserve Git history for validated IaC/configuration changes.
5. Synchronize approved documentation to the enterprise repository when its access and path are confirmed.

## Evidence summary
- WEF delivery: **PASS** (including Security 4625).
- WEF GPO application: **PASS**.
- GPP local membership present: **PASS**; new-client zero-touch proof **PENDING**.
- WinRM GPO configured Automatic: **PASS**; final client service check **PASS**.
- Azure ForwardedEvents ingestion: **NOT YET TESTED**.
