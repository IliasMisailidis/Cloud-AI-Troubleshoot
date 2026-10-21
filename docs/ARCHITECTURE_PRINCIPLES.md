# Enterprise Architecture Principles — Mandatory Project-Wide Rules

These rules apply to **every existing and future VM, container, service, Azure resource, AI agent, MCP tool, workflow and deployment** in Azure Hybrid Agentic AIOps. A design principle is not considered implemented until validated with evidence.

## Non-negotiable requirements

1. **Scalability:** Add clients, servers, incidents, agent workers and diagnostic modules without redesign; define capacity, concurrency, backpressure and scale tests.
2. **Portability:** No hard-coded IPs, DNS names, FQDNs, gateways, endpoints, tenant/subscription IDs or environment-specific assumptions. Use validated parameters, configuration profiles, environment-specific tfvars and separate secrets. Support migration from university Azure to an authorized company subscription.
3. **Modularity:** Clearly separated observability, ingestion, orchestration, AI, MCP, runners, diagnostics and reporting modules with documented interfaces, versioned contracts and independent tests.
4. **Infrastructure as Code / Reproducibility:** Terraform-first Azure provisioning; appropriate Helm/manifests, Docker Compose and scripts for workloads; version control and reproducible rebuilds.
5. **Security by Design:** Least privilege, RBAC, Managed Identity, secure outbound hybrid connections, allowlisted read-only diagnostic tools, audit logs, no public inbound admin interfaces, separate credentials and Key Vault where appropriate.
6. **Resilience / High Availability:** Fault isolation, timeouts, retries, idempotency, safe rollback, backups and restoration; HA only where justified and explicitly tested, not claimed merely because it is planned.
7. **Observability:** Metrics, logs, traces, alerting and correlation IDs across modules; retain incident evidence and tool outputs securely.
8. **Maintainability / Extensibility:** Small testable modules, clean configuration structure, runbooks, semantic versioning, CI checks and documented extension points.
9. **Cost Optimization:** University Azure for initial authorized learning; verify service eligibility, quotas and credit limits. On-demand deployments, cost estimates, budgets, teardown, durable state isolation; budget alerts are not hard caps.
10. **Evidence-based Agent Quality:** Adaptive extensive diagnostics (not arbitrary command execution), actual outputs, proven vs hypothesized findings, confidence/uncertainty, permission-aware escalation, detailed L2/L3 investigation reports.

## Mandatory engineering workflow

**Backup → Existing-state review → Change plan → Safe implementation → Functional tests → PASS evidence → Git commit / synchronization → Documentation.**

- Existing Monitoring VM portability/scalability work **must be preserved and reviewed**, never restarted from scratch.
- Before changing any **existing VM**, audit existing configs, take appropriate backups, refactor only what is needed for portability, validate and document. Future VMs must be portable from the start.
- Keep deployment configuration separate from persistent application data, backups, secrets and credentials.
- Never commit private keys, passwords, tokens, raw Terraform state, sensitive internal identifiers or confidential infrastructure details.
- Maintain both personal and authorized corporate repositories for shared Monitoring VM changes after validation, without assuming all cloud lab work belongs in the corporate repository.
- Use **PASS/FAIL** gates with recorded test results; do not present architectural intentions as verified implementation.
- Every new cloud module must be rebuildable in a new environment without editing source code to replace local addresses or secrets.

## Delivery context

- Existing Windows Server 2025: inspect safely, then AD DS/DNS/GPO.
- Windows 11 client: build and domain-join.
- Existing Linux Server: retain as a Linux server demonstration and troubleshooting target.
- Existing Monitoring VM: retain as secondary/fallback; detailed configuration to be documented after its separate final validation.
- Next: Azure foundation, observability, AKS/MCP where useful, Foundry agents and end-to-end L2/L3 demonstrations.
- The organization may consider financing based on progress; funding and promotion are possibilities, **not commitments**. Preserve environment separation and licensing/usage permissions.
