# Cloud AI Troubleshoot

**Hybrid Enterprise AI-Assisted L2/L3 Troubleshooting Platform**

> **Status:** Architecture and roadmap baseline. The Azure AI components are planned, not yet deployed.

## 1. Project Purpose

Build an enterprise-style troubleshooting platform using a local Hyper-V test environment and an **Azure-hosted AI architecture**. The platform will investigate Windows endpoint and infrastructure incidents, run authorized L2/L3 diagnostics, correlate evidence, recommend solutions, and produce comprehensive escalation reports for human engineers.

**Initial goal:** AI-assisted diagnostics and recommendations, **not automatic remediation**.

**Long-term vision:** Governed Agentic AIOps after diagnostic accuracy, safety, and operational reliability have been demonstrated.

## 2. Architecture Layers & Technologies

| Layer | Location | Technologies | Purpose |
|---|---|---|---|
| 1. Enterprise Infrastructure | On-prem Hyper-V | Windows Server 2025, AD DS, DNS, GPO, Windows 11 Client, Linux Server | Simulate an enterprise and reproduce incidents |
| 2. Observability & Telemetry | On-prem | Prometheus, Grafana, Loki, Alloy, Alertmanager, Node/Windows Exporters, Blackbox Exporter | Collect and inspect monitoring signals |
| 3. Hybrid Integration | Azure + on-prem | Azure Arc, Azure Monitor Agent, Azure Monitor, Log Analytics, secure outbound connectivity | Connect selected systems and securely transfer evidence |
| 4. Diagnostic Execution | On-prem controlled runner | PowerShell, Python, approved diagnostic scripts | Execute only allowlisted read-only diagnostics |
| 5. AI Tool Access | Azure | **Azure-hosted MCP Server**, proposed Azure Container Apps hosting | Authenticated diagnostic tools and auditing |
| 6. AI Agents | Azure | Microsoft Foundry, suitable Azure-hosted AI models | Observability investigation, Windows L2 diagnostics, L3 root-cause assessment, technical reporting |
| 7. Orchestration | Azure | Microsoft Agent Framework | Governed multi-agent coordination, routing, decision gates |
| 8. Workflow & Automation | Azure | Azure Logic Apps, Azure Functions (as appropriate) | Incident triggers, controlled workflows and escalation |
| 9. Security & Governance | Azure + on-prem | Microsoft Entra ID, Managed Identity, RBAC, Key Vault, audit logs, least privilege | Security boundaries, secrets, traceability and oversight |
| 10. IaC & DevOps | GitHub + Azure | Git, GitHub, Terraform, CI validation | Portable, reproducible, version-controlled deployment |

**Scope boundary:** These are proposed target technologies, not a claim that they are all installed. Detailed Monitoring VM configuration and implementation status will be added only after the pending configuration and verification are completed.

## 3. Logical Workflow

```text
Enterprise Endpoint Incident / Alert
               |
               v
    Observability and Incident Intake
               |
               v
       Azure Workflow / Orchestrator
               |
               v
    Specialized AI Diagnostic Agents
               |
               v
       Azure-hosted MCP Server
               |
               v
 Secure Hybrid Connector / Diagnostic Runner
               |
               v
 Read-only On-Prem Endpoint Diagnostics
               |
               v
 Evidence Correlation / Root Cause Assessment
               |
               v
 Recommended Solutions + Escalation Report
               |
               v
        Human Engineer Decision
```

Azure Arc alone is not a general remote command execution mechanism. A separately controlled runner or approved integration is required for secure on-prem diagnostics.

## 4. Initial Diagnostic Use Cases

- Windows 11 endpoint OS, services, Event Logs, application crashes and update failures.
- Domain authentication, AD connectivity, GPO processing and DNS.
- TCP connectivity, routes and service dependencies.
- CPU, memory, disk and performance incidents.
- Windows Server and Linux service dependencies.
- Incident timelines and cross-source correlation.

## 5. Expected L2/L3 Escalation Package

1. Incident ID, system, timestamps and impact.
2. Executed diagnostic checks with actual outputs.
3. Relevant alerts, metrics, logs and evidence.
4. Verified findings clearly separated from hypotheses.
5. Root-cause assessment, uncertainty and missing checks.
6. Recommended solutions with risks, validation steps and rollback considerations.
7. Escalation owner and next engineering actions.

**No changes or autonomous remediation in the first release.**

## 6. Delivery Roadmap

| Phase | Objective | Exit Criteria |
|---|---|---|
| **1 — Monitoring Readiness** | Finish validation, portability, scalability, backup/security review and Git synchronization | Configuration review and PASS checks |
| **2 — Enterprise Lab** | Configure AD DS/DNS on Windows Server 2025; build and domain-join Windows 11 Client | DNS, domain join, GPO and monitoring PASS |
| **3 — Azure Foundation** | Terraform, resource organization, budget alerts, identities, secure hybrid integration | Deployment and connectivity PASS |
| **4 — Cloud AI Architecture** | Azure-hosted MCP, Foundry agents, orchestrator, workflows and diagnostic tooling | Controlled read-only end-to-end tool execution PASS |
| **5 — L2/L3 Validation** | Reproduce incidents; evaluate investigations, recommendations and escalation reports | Repeatable cases, evidence quality and human review PASS |
| **6 — Agentic AIOps (future)** | Explore approval-gated remediation, verification and rollback | Separate safety review and approval |

## 7. Engineering Principles

- **Cloud-first intelligence:** Agents, orchestrators, MCP, workflows and AI reporting in Azure.
- **On-prem execution:** Enterprise workloads, telemetry sources and restricted diagnostic runners in Hyper-V.
- **Read-only by design:** No arbitrary shell access, restarts, configuration edits or autonomous remediation.
- **Evidence before conclusions:** Unknown root causes and missing evidence must be explicitly stated.
- **Production portability and scalability:** Externalize environment-specific values; reproducible deployments; keep secrets out of Git.
- **Security and audit:** Least privilege, identity-based permissions, logging, no public inbound RDP/WinRM/SSH.
- **Controlled changes:** Backup → Audit → Change → Validate → PASS → Git.
- **Cost discipline:** Azure budgets, selective log ingestion and controlled AI usage.

## 8. Next Documentation Milestone

This initial README includes **project purpose, architectural layers, technologies, target workflow, deliverables and roadmap only**. Detailed Monitoring VM changes, validated configurations and implementation notes will be added **after the current Monitoring VM work has been completed**.

---
**Current milestone:** Read-only AI L2/L3 Diagnostics, Recommendations and Escalation  
**Future milestone:** Governed Agentic AIOps
