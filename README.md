# Azure Hybrid Agentic AIOps

**Azure-first | Terraform-driven | On-demand Hybrid AI L2/L3 Troubleshooting Lab**

> **Status (21 Oct 2026):** Architecture and delivery plan agreed. Azure cloud components are planned, not yet deployed. GitHub repository slug remains `Cloud-AI-Troubleshoot`; the project title is Azure Hybrid Agentic AIOps.

## Project Goal

Create a realistic enterprise lab to demonstrate Senior Cloud AI Engineering skills across Azure infrastructure, native monitoring, Terraform, AKS, AI agents, orchestration, MCP, security, hybrid connectivity and evidence-based L2/L3 troubleshooting.

**Initial release:** Automatically triggered AI investigations using extensive, adaptive, authorized **read-only** diagnostics. Agents propose fixes and escalate privileged changes; they do **not** make admin-level configuration changes automatically. **Long-term:** Evaluate controlled, human-approved Agentic remediation.

## On-Prem Lab: Next Build Session (22 Oct 2026)

| Component | Planned role | Current understanding / next action |
|---|---|---|
| Hyper-V | Virtualization host | Existing and available |
| Windows Server 2025 | Domain Controller, AD DS, DNS, GPO; server-side troubleshooting target | Existing VM; verify OS, backups, networking and role readiness, then configure isolated lab domain |
| Windows 11 Client | Primary L2/L3 endpoint troubleshooting target | Create VM, domain join, validate GPO and telemetry |
| Existing Linux Server | Linux server troubleshooting target and demonstration workload | Existing server; preserve and validate services/telemetry |
| Existing Monitoring VM | Previous monitoring baseline / fallback | Preserve unchanged for now; do **not** document its detailed configuration until separately finalized |

**Next sequence:** Windows Server checks and AD DS/DNS → Windows 11 client and domain join → Linux Server readiness validation → Azure cloud build. No new Linux Server or replacement Windows Server is needed. This is a **production-like isolated testbed**, not live production.

**WS readiness gates:** Backup/checkpoint strategy, isolated virtual network, static IP/DNS design, server role compatibility, domain naming, promotion verification, client join, GPO tests and PASS documentation. Do not assume the server is already a Domain Controller.

## Azure-first Architecture Layers

| Layer | Location | Planned technologies | Responsibility |
|---|---|---|---|
| Enterprise testbed | Existing Hyper-V | Windows Server 2025, AD DS, DNS, GPO, Windows 11 client, Linux Server | Reproducible enterprise incidents |
| Hybrid onboarding | Azure + on-prem | Azure Arc, Azure Monitor Agent, Data Collection Rules, secure outbound connectivity | Server management and telemetry |
| Primary observability | Azure | Azure Monitor, Log Analytics, KQL, Alerts, Workbooks; Application Insights where relevant | Cloud monitoring and incident detection |
| Kubernetes learning | Azure | AKS, Kubernetes, Helm, container registry where useful | Container orchestration and scaling |
| AI tool gateway | Azure | Azure-hosted MCP Server on Container Apps or AKS | Authenticated, allowlisted diagnostic tools |
| Diagnostic runner | On-prem | PowerShell/Python, restricted permissions | Safe read-only execution against servers/client |
| AI agents | Azure | Microsoft Foundry and selected models | Observability, Windows L2, L3 root cause, reporting |
| Orchestration | Azure | Microsoft Agent Framework, Logic Apps, Functions if needed | Event-driven agent execution |
| Security | Azure + on-prem | Entra ID, RBAC, Managed Identity, Key Vault, audit logs | Least privilege and governance |
| IaC & delivery | GitHub + Azure | Terraform, GitHub Actions, Kubernetes manifests/Helm | Repeatable deployment and teardown |
| Cost management | Azure | Budgets, alerts, tags, resource lifecycle policies | Limit idle spend |

## Incident Workflow

```text
Windows 11 / Windows Server / Linux incident
                  |
        Azure Monitor / Logs / Alert
                  |
          Logic App / Orchestrator
                  |
         Specialized Azure AI Agents
                  |
           Azure-hosted MCP Server
                  |
       Secure on-prem diagnostic runner
                  |
       Adaptive read-only PS/Linux checks
                  |
    Evidence correlation / Root Cause Analysis
                  |
  Recommended Fix + Privilege Requirements + Escalation
                  |
             Human Engineer
```

The agent may execute many diagnostics (even hundreds if justified), but **selects them adaptively** based on evidence, with timeouts, rate limits, access controls, audit trails and cost limits. It must never infer root cause without evidence. Azure Arc alone is not an unrestricted remote-command runner.

## Mandatory Incident Investigation Report

Each incident must record:

1. Incident identifier, severity, affected assets, timestamps and impact.
2. Detection source, trigger, full investigation timeline.
3. Every diagnostic tool/script/command executed, with time, target, exit status and retained raw output.
4. Relevant Azure Monitor/KQL results, Windows Events, Linux logs, network tests and metrics.
5. PASS/FAIL findings, ruled-out hypotheses, evidence references and missing information.
6. Root cause: **confirmed vs suspected**, confidence and supporting evidence.
7. Proposed remediation: exact steps, prerequisites, permissions, risk, rollback and post-fix verification.
8. Escalation: required admin rights, responsible technical team, action needed and priority.
9. Final status: diagnostic complete, pending human action, escalated or inconclusive (not falsely 'resolved').
10. Engineer-friendly summary plus full technical evidence annex; Markdown/HTML/PDF export as implementation targets.

**Permission model:** Read-only tools run automatically under restricted identities. Changes requiring admin/delegated elevated rights are **recommended and escalated**, not executed in the initial release.

## Terraform-first and AKS

Use Terraform wherever supported for Azure infrastructure and AKS. Use Kubernetes manifests/Helm for workloads. Deploy MCP on AKS for Kubernetes learning where useful; use Container Apps scale-to-zero for a cheaper operational baseline. Keep configuration and state separated; never commit secrets or state to Git.

## On-Demand Operating Model and Cost

**No 24/7 cloud infrastructure during months of development.** Keep resources active for as long as needed during implementation, validation and demonstrations, including multi-day tests; then safely stop/delete ephemeral resources.

```text
Build locally → Terraform plan/apply → Deploy → Test → PASS
            → Save evidence/state → Safe teardown
            → Rebuild → Demo
```

- Persistent minimum: source control, safely retained Terraform state, necessary artifacts and selected metadata.
- Ephemeral: AKS nodes/clusters, compute, test-only networking, MCP hosting where applicable.
- Azure Monitor ingestion, retained logs, disks, public IPs, gateways and managed services may still incur charges even if workloads are stopped.
- Use Azure Budgets, alerts, selective DCR collection, service cost reviews and safe teardown. **Budget alerts are not hard spending caps.**
- Verify Terraform state isolation and backups before destroying resources. Never destroy shared or persistent foundation inadvertently.
- Incident-triggered agents run automatically **when the required monitoring, trigger and execution services are available**; a deleted AKS cluster does not self-start.

## Delivery Roadmap

1. **Next: Windows Server 2025 lab setup** — AD DS, DNS, GPO and isolated domain.
2. **Windows 11 Client** — VM creation, domain join, test incidents and diagnostics.
3. **Linux Server** — Confirm existing server as a Linux troubleshooting/demo target.
4. **Azure Foundation** — Terraform, security, cost management and hybrid onboarding.
5. **Azure Monitoring** — Arc, AMA, DCR, Log Analytics, KQL, Alerts and Workbooks.
6. **AKS and MCP** — Kubernetes experiments and secure tool interfaces.
7. **AI Agents and Orchestration** — Foundry, Agent Framework, Logic Apps and incident automation.
8. **End-to-end L2/L3 validation** — Evidence-based reports, escalations and demonstrations.
9. **Future Agentic AIOps** — Separate safety-gated research into remediation.

## Engineering Quality Gates

- Backup → Audit → Approved Change → Validation → PASS → Git commit.
- No secrets, internal IPs, tokens, private keys or confidential configurations in the repo.
- Separate verified facts from AI hypotheses.
- Read-only, allowlisted diagnostics, least privilege, full execution trace.
- Cloud resources and role configurations are **planned until tested**.
- Detailed Monitoring VM implementation remains intentionally out of scope for this initial README.
