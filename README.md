# Azure Hybrid Agentic AIOps

**Azure-first | Terraform-driven | On-demand Hybrid AI L2/L3 Troubleshooting Lab**

> Architecture target and learning roadmap. Cloud resources are not yet deployed. This repository currently retains the name `Cloud-AI-Troubleshoot` until its GitHub repository name is changed.

## Purpose

Build a realistic, cost-controlled enterprise troubleshooting platform and gain hands-on experience with Azure architecture, infrastructure as code, Kubernetes, observability, security, AI engineering, MCP and agent orchestration.

**Phase-one outcome:** Evidence-based, read-only L2/L3 diagnostics, root-cause hypotheses, actionable recommendations and engineer-ready escalation reports. **No autonomous remediation.**

**Long-term outcome:** Evaluated, human-governed Agentic AIOps.

## Architecture Layers

| Layer | Location | Planned technologies | Responsibility |
|---|---|---|---|
| Enterprise testbed | Existing Hyper-V | Windows Server 2025, AD DS, DNS, GPO, Windows 11 client, Linux Server | Simulated production-like incidents |
| Hybrid onboarding | Azure + on-prem | Azure Arc, Azure Monitor Agent, Data Collection Rules, secure outbound connector | Inventory and telemetry ingestion |
| Cloud observability | Azure | Azure Monitor, Log Analytics, KQL, Alerts, Workbooks, Application Insights when needed | **Primary** monitoring and incident evidence |
| Kubernetes learning | Azure | AKS, Kubernetes, Helm, container registry as required | Deploy selected cloud-native diagnostic/AI workloads |
| Tool execution | Azure + on-prem | Azure-hosted MCP Server, Azure Container Apps or AKS, allowlisted on-prem runner | Authenticated read-only diagnostic tools |
| AI intelligence | Azure | Microsoft Foundry, AI models, specialized agents | L2/L3 analysis and technical reporting |
| Orchestration | Azure | Microsoft Agent Framework, Logic Apps, Functions as appropriate | Route incidents, invoke tools, manage approvals |
| Security | Azure | Entra ID, RBAC, Managed Identity, Key Vault, logging | Least privilege and auditable operations |
| IaC and delivery | GitHub + Azure | Terraform, GitHub Actions, Kubernetes manifests/Helm | Reproducible deployments and teardown |
| Cost control | Azure + Terraform | Cost Management Budgets, alerts, tagging, short-lived environments | Minimize idle resources and spending |

The existing on-prem Prometheus/Grafana/Loki stack is retained as a **fallback/comparison baseline**, not the primary future observability platform. Its detailed configuration is intentionally excluded until the separate Monitoring VM validation work is complete.

## Target Incident Workflow

```text
Windows 11 / Windows Server / Linux incident
                 |
          Azure Monitor / Logs
                 |
           Alert / Logic App
                 |
       Azure AI Orchestrator
                 |
       Specialized AI Agents
                 |
         Azure-hosted MCP
                 |
   Secure on-prem diagnostic runner
                 |
      Allowlisted read-only checks
                 |
    Evidence / RCA / Recommendations
                 |
       L2/L3 Escalation Report
                 |
          Human Engineer
```

Azure Arc alone does not provide unrestricted remote diagnostic command execution. Use a separately authorized connector/runner. Never expose public inbound RDP, WinRM or SSH for this workflow.

## Terraform-first, AKS where valuable

- Use Terraform for Azure resource groups, networking, identities/role assignments where supported, monitoring resources, DCRs, AKS and supporting infrastructure.
- Use AKS for hands-on Kubernetes learning and selected containerized services **when orchestration, scaling, deployment or networking behavior is part of the exercise**.
- Prefer scale-to-zero Azure Container Apps for an inexpensive MCP baseline when AKS is unnecessary.
- Keep reproducible manifests/Helm configurations and avoid manual configuration drift.
- Use separate state and lifecycle boundaries for durable foundation and temporary experiments; do not commit state files or secrets.

## On-demand cost strategy

**Not 24/7.** Provision → deploy → test → collect reports → validate → teardown.

1. **Persistent minimum:** GitHub source, safely stored Terraform state, necessary retained logs/artifacts, and selected identities/metadata. These may still have charges.
2. **Ephemeral test environment:** AKS node pools/cluster, MCP hosting, optional managed dashboards and temporary compute. Create with Terraform when needed; delete after testing.
3. **Usage-based services:** Consumption AI model calls and Logic Apps where applicable; enforce test limits.
4. **Telemetry controls:** Filter Windows/Linux events through DCRs; set ingestion/retention policy; avoid noisy logs.
5. **Cost safeguards:** Azure Budget alerts, cost estimates, tags, daily cost review and teardown checklist. Budget alerts **do not hard-stop charges**.
6. **Avoid idle fixed-cost services:** Do not leave VPN/NAT gateways, AKS nodes, dedicated model capacity or managed dashboards active without a reason.
7. **Destroy safely:** Back up important evidence first; review Terraform plan; never destroy shared/persistent foundation unintentionally.

**Caveat:** Stopping a workload is not the same as stopping every charge. Storage, retained logs, IPs, network gateways and some managed resources can still cost money. AKS Free tier does not make VM nodes free.

## Project Phases

1. **On-prem enterprise readiness:** Complete AD DS/DNS/GPO on existing Windows Server 2025; create and domain-join Windows 11 client. Preserve existing Monitoring VM baseline.
2. **Azure foundation:** Terraform, resource groups, network design, identities, cost alerts, secure hybrid onboarding.
3. **Azure-native observability:** Azure Arc/AMA/DCR, Log Analytics, KQL, Azure Monitor Alerts and Workbooks.
4. **AKS learning lab:** Cluster provisioning with Terraform; deploy, observe, scale and delete a containerized service.
5. **Cloud AI platform:** Microsoft Foundry agents, Azure-hosted MCP, Agent Framework, workflows, restricted on-prem diagnostic runner.
6. **End-to-end troubleshooting:** Reproduce incidents; collect evidence; validate AI findings and escalation reports.
7. **Future Agentic AIOps:** Evaluate human-approved remediation, rollback and safety controls only after demonstrated reliability.

## Engineering Quality Gates

- Backup → audit → Terraform plan → approved apply → diagnostics → PASS checks → version-controlled change.
- No passwords, tokens, private keys, internal identifiers or persistent app data in Git.
- Separate verified facts from hypotheses in every AI report.
- All initial diagnostic tools are read-only, allowlisted, logged and least-privileged.
- Do not mark planned services as deployed without real validation.

## Scope Note

This README documents **purpose, target layers, technologies, roadmap and cost-control approach**. The existing Monitoring VM configuration and implementation history will be documented later, after its configuration and validation are complete.
