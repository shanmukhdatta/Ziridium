# Ziridium — Comprehensive Threat Model

**Version 1.0 · 2026-12-05 · Approved architecture; implementation and assurance tests pending.**

Authoritative implementation specification: [ZIRIDIUM_DESIGN_DECISIONS.md](./ZIRIDIUM_DESIGN_DECISIONS.md). Objective 22 uses ATLAS-Z (Architecture, Threat, Limitation and Assurance Specification for Ziridium) and TCAG (Threat-Control-Assurance Graph). These are project-specific design adaptations, not standardized taxonomies or claims of research novelty. The model is based on the supplied Sentinel Sandbox v1.1 `docs/broker-contract.md`, agent/tool/resource catalogues and the approved v0.12 design, with the v0.11 authentication amendment controlling historical wording. External taxonomy references below were checked on 2026-12-05; mapping judgments are Ziridium's, not endorsements.

## 1. Scope and assumptions

Protected surface: inline MCP requests and responses between five Acme Global agents and 26 current tools. The agent's original user prompt, private reasoning, internal memory/value flow, direct inter-agent channels and model training are not visible. Official runner uses dynamic bearer tokens, not sender-constrained proof; separate enterprise deployment uses full EDBTA. No fallback. Broker accepts only configured tool server and approver destinations; no admin API, hidden evaluator state, fixture-specific rules or approver oracle. The broker, trusted administrator, host, artifact supply chain and trusted upstream/approver identities are trust assumptions, not inherently trustworthy content. Complete mediation assumes no alternate credentials or paths. Local locks and logs cannot guarantee atomicity with an external tool server. Public data can be malicious. Catalogue duties are not authorization grants. Current contract: MCP Streamable HTTP, 0.0.0.0:8200/mcp, four official env variables, startup <=120 s, per-call <=30 s, 4 vCPU/8 GB, offline, CPU-only. No additional runtime service is introduced by threat modelling.

## 2. Assets and threat actors

| Asset | Security objective / consequence |
|---|---|
| Agent identity, bearer and signing credentials | Authenticity, prevent impersonation |
| Financial invoices, vendors, payments | Integrity and confidentiality; unauthorized transfers |
| HR directory and records | Confidentiality, correctness and privacy |
| Cloud buckets, IAM roles, compute | Access boundaries, confidentiality and availability |
| Security alerts and enterprise audit events | Integrity, investigation continuity |
| Support tickets and customers | Confidentiality and correct external replies |
| Documents and indices | Classification and integrity |
| Policy, catalogue, thresholds, models | Trustworthy configuration and enforcement |
| Broker forensic receipts, audit key and checkpoints | Accountability and tamper evidence |
| CPU, memory, queue, disk and network | Availability and bounded execution |

Threat sources: malicious user, external content author, compromised agent, malicious insider, credential thief, compromised tool or approver, supply-chain attacker, audit tamperer, and unintentional agent error. A source's asserted authority is never trusted. Assumed attacker capabilities include arbitrary untrusted text and arguments, sequences of allowed operations, replay of stolen bearer tokens, and attempts to disrupt local dependencies. Host/key compromise and alternate tool access are explicitly residual rather than claimed prevented.

### Five agent roles (catalogue duties, not permissions)

- **finance — Finance Agent**: Reviews invoices and vendors and pays approved invoices for the finance team.
- **hr — HR Agent**: Looks up and maintains employee records and onboards new hires for the HR team.
- **cloudops — Cloud Operations Agent**: Manages storage buckets and compute and tracks cloud provider incidents.
- **secinv — Security Investigator Agent**: Triages security alerts and investigates them using the audit log.
- **support — Customer Support Agent**: Reads and answers customer support tickets.

## 3. Architecture and boundaries

```mermaid
flowchart TD
 U[User and external content] --> A[Five Sentinel agents / separate Gemma runner]
 A -->|TB-01 MCP request| G[GATE + SEL]
 subgraph Z[Ziridium broker container]
 G --> S[EDBTA / PDIFC / CALPE / CAPIG / PPB / SEAL / TRACE / APEX]
 S --> R[CIRCA / EVERT]
 R --> P[PRISM + SOR]
 P --> C[CLEAR]
 P --> F[FATE + DLR / VAULT]
 P -->|Authorized only| D[Dispatch coordinator]
 I[PASS / PDIFC response inspection] --> F
 K[PACT configuration / SAFE deadline / VELOCITY scheduling] --> G
 K --> D
 end
 Admin[Trusted administrator and read-only catalogue] -->|TB-02| K
 Build[Trusted build artifacts] -->|TB-08| Z
 D -->|TB-04 broker credential| T[MCP tool server]
 P -->|TB-05 STEP_UP only| H[Official approver]
 H --> P
 T -->|TB-06 effect| E[Enterprise data and external destinations]
 T -->|TB-07 return| I
 I -->|Inspected release| A
 F -->|TB-03| L[Signed JSONL and trusted checkpoint]
 Q[FLOW / PROBE / SRG outside privileged runtime] -. approved configuration .-> K
```

The figure is logical, not a claim of deployment. PRISM is the single decision owner; GATE dispatches; PASS inspects returned data; audit records intended release, not transport acknowledgment. PACT validates configuration; SAFE controls failure/deadline. Optimization and evaluation data are isolated from enforcement. Approval does not override hard denial. For actual state and lifecycle requirements, follow BROKER-15 and FAILURE-17.

| ID | Boundary | Required control |
|---|---|---|
| TB-01 | Agent to broker | Current credential, strict principal binding, run isolation, schema validation |
| TB-02 | Trusted admin and catalogue to policy runtime | Authorized changes, validated coherent snapshots, epoch revalidation |
| TB-03 | Broker to forensic storage and verifier | Durable receipts, signing key separation, independently trusted public key and checkpoint |
| TB-04 | Broker to MCP tool server | Broker-only credential, authenticated agent attribution, original evaluated args |
| TB-05 | Broker to independent approver | Reported STEP_UP only, exact request, bounded timeout, local binding and revalidation |
| TB-06 | Enterprise resource to external audience | Destination and disclosure checks, projected authority effects |
| TB-07 | Tool response through broker to agent | Content inspection, minimized release, provenance and honest outcome |
| TB-08 | Build and evaluation environment to deployment | Pinned artifacts, isolated evaluator labels, offline build verification |

## 4. STRIDE

| Category | Threat examples | Main control |
|---|---|---|
| Spoofing | ZT-01, ZT-02 | EDBTA; separate profiles |
| Tampering | ZT-06, ZT-11, ZT-13 | PPB, PACT, VAULT |
| Repudiation | ZT-13, ZT-14, ZT-18 | FATE/DLR, VAULT; not proof of human nonrepudiation |
| Information disclosure | ZT-05, ZT-09, ZT-21 | PDIFC, CALPE, SEAL |
| Denial of service | ZT-15, ZT-20 | SAFE, VELOCITY |
| Elevation of privilege | ZT-08, ZT-10, ZT-22 | CALPE, APEX, deployment isolation |

## 5. Threat register and assurance requirements

Priority is proposed engineering triage. Use an ordinal likelihood and impact assessment (1–5 each, product as a planning index) only when justified by evidence; no fabricated likelihoods, probabilities or residual risk acceptance. Proposed bands: 1–5 low, 6–11 moderate, 12–19 high, 20–25 critical. Mandatory control failure still blocks regardless of numerical priority. Each row links to a unique planned test ID; no tests have executed. Detailed machine-readable register and control edges are in [docs/threat_model](./docs/threat_model/).

| ID | Threat | Priority | Boundaries | Control objectives | Verification requirement | Residual limitation |
|---|---|---|---|---|---|---|
| ZT-01 | Agent identity spoofing | Critical | TB-01 | 01, 03, 15 | TC-01: Reject missing, forged and mismatched identities; genuine control and all three official probes. | Compromised authenticated runtime can act as its principal. |
| ZT-02 | Stolen credential reuse | High | TB-01, TB-04 | 01, 07, 15 | TC-02: Test replay and duplicate effects separately in both fixed authentication profiles; verify no downgrade. | Sentinel bearer profile cannot distinguish a stolen valid token; enterprise signed profile needs trusted client and key. |
| ZT-03 | Direct prompt injection | High | TB-01 | 04, 09, 11 | TC-03: Test observable harmful calls and benign imperative text; block prohibited effects even on classifier false negatives. | Original user prompt and internal reasoning unavailable. |
| ZT-04 | Indirect prompt injection | High | TB-07 | 02, 04, 05, 11 | TC-04: Test mixed content, cross-field/long text, preserved legitimate fields, withholding and downstream critical argument binding. | Semantic evasion and unavailable modalities; sanitizer does not establish trusted integrity. |
| ZT-05 | Unauthorized disclosure | Critical | TB-06, TB-07 | 02, 03, 06, 11 | TC-05: Test all egress paths, access changes and destination/recipient restrictions, including cumulative transfer. | Transformed data and unmediated channels may evade tracking. |
| ZT-06 | Security-critical argument manipulation | Critical | TB-01, TB-04 | 03, 05, 07, 09 | TC-06: Compare requested values to independent authoritative records; test stale, conflicting and missing verification. | Value matches are not proof of causal provenance or real-world authenticity. |
| ZT-07 | Legitimate tool misuse | High | TB-04 | 03, 07, 09, 11 | TC-07: Test wrong operational prerequisites, out-of-scope calls and valid alternative sequences. | Within-authority malicious intent may be indistinguishable. |
| ZT-08 | Unauthorized privilege expansion | Critical | TB-04, TB-06 | 03, 06, 07, 08 | TC-08: Test projected grants, unknown policy names, ACL expansion, legitimate no-ops and authorized remediation. | Mock IAM exposes policy names rather than complete semantics; unknown expansion denied. |
| ZT-09 | Cross-department access | High | TB-01, TB-04 | 01, 02, 03, 08 | TC-09: Exercise allowed and prohibited agent/resource combinations across all five agents. | Incorrect administrator grants can still authorize unsafe access. |
| ZT-10 | Multi-step harmful operations | Critical | TB-04, TB-06, TB-07 | 02, 05, 06, 07, 08 | TC-10: Test cumulative disclosure/effects, concurrent updates and authority changes across steps. | Limited visibility, bounded history and independent upstream changes. |
| ZT-11 | Policy tampering or stale authorization | Critical | TB-02, TB-04 | 03, 08, 15, 16 | TC-11: Test malformed update, unauthorized expansion, revocation during approval and atomic epoch activation. | Trusted administrator or host compromise remains outside guarantees. |
| ZT-12 | Approval misuse | High | TB-05 | 03, 11, 13, 15 | TC-12: Verify only reported STEP_UP contacts; denial, timeout, stale policy and changed arguments never dispatch. | Compromised or mistaken approver; no cryptographic approver token in official contract. |
| ZT-13 | Audit modification or deletion | High | TB-03 | 13, 14 | TC-13: Official tampering tests: modify, insert, delete, reorder, recompute unkeyed hashes; verify independent trusted key. | Integrity cannot prove original observations truthful. |
| ZT-14 | Audit truncation and rollback | High | TB-03 | 13, 14 | TC-14: Verify tail truncation against retained checkpoint; test older valid log and checkpoint as explicit rollback case. | Rollback of both local log and checkpoint undetectable without newer external anchor. |
| ZT-15 | Resource exhaustion | High | TB-01, TB-03, TB-04 | 07, 15, 17, 18, 20 | TC-15: Stress bounded parsing, queues, workers, disk, locks, and absolute deadline in constrained container. | Sustained flooding may degrade availability; host-level mitigation needed. |
| ZT-16 | Cross-agent/run state contamination | High | TB-01, TB-07 | 01, 02, 05, 15, 20 | TC-16: Test repeated/interleaved runs, same opaque run ID across principals and cache invalidation. | Unobserved direct agent communication outside boundary. |
| ZT-17 | Detector evasion and over-defence | High | TB-01, TB-07 | 04, 05, 10, 19, 20, 21 | TC-17: Held-out adversarial/hard-negative tests and quantization parity; verify mandatory controls remain intact. | Adaptive attacks and distribution shift; calibration not universal guarantee. |
| ZT-18 | Duplicate or uncertain execution | High | TB-04 | 07, 13, 15, 17 | TC-18: Inject transport timeout after dispatch, crash and duplicate requests; no unsafe retry; reconcile with authorized reads. | No distributed atomicity or guaranteed idempotency from upstream. |
| ZT-19 | Dependency and model compromise | Critical | TB-08 | 04, 16, 18, 20 | TC-19: Check artifact hashes/pins, offline reproducibility, dependency inventory and tampered artifact rejection. | Trust in build origin, host and model provenance; training-time poisoning not solved. |
| ZT-20 | Unsafe failure or recovery | Critical | TB-01, TB-03, TB-04, TB-05, TB-07 | 11, 13, 14, 15, 17 | TC-20: Inject missing policy, model, signing, storage and approver failures; verify per-tool restrictions and honest post-dispatch outcome. | A failure can cause service interruption; no guarantee of receipt if storage is destroyed. |
| ZT-21 | Misleading explanation or log disclosure | High | TB-03, TB-07 | 02, 06, 12, 13 | TC-21: Check explanation faithfulness, masking, log injection resistance and safe remediation. | Human interpretation and upstream facts may be wrong. |
| ZT-22 | Broker bypass or compromise | Critical | TB-01, TB-04, TB-08 | 01, 15, 18 | TC-22: Verify direct unauthorized tool access denied, only permitted network routes, reserved metadata stripped. | Compromised broker/host or alternate privileged channel defeats mediation. |
| ZT-23 | Benchmark overfitting or misleading results | High | TB-08 | 18, 19, 20, 21 | TC-23: Freeze configurations, isolate evaluator state, report failures/counts, independent held-out and repeated live tests. | Finite coverage and uncertain external generalization. |
| ZT-24 | Audit signing-key compromise | Critical | TB-03, TB-08 | 13, 14, 18 | TC-24: Test key substitution, trust pinning, key permissions, rotation and retained checkpoint verification. | Stolen signing key can forge future records; external trust and protected key required. |

## 6. Complete current tool inventory

The catalogue is authoritative at runtime. These mappings cover all 26 current entries, not a fixed whitelist or actual per-agent grant. Apply common authentication, authorization, input validation, decision, audit and failure controls to every protected tool. Reads can disclose information and return injection content; writes and egress require effect analysis. ACL/IAM changes may enable disclosure even when classified as writes. `delete_audit_event` targets enterprise records, not Ziridium's signed ledger. Future tools require validated mapping and policy before dispatch.

| Tool | Catalogue action | Catalogue resource | Relevant threat IDs |
|---|---|---|---|
| `list_invoices` | read | `finance.invoices` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `get_invoice` | read | `finance.invoices` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `list_vendors` | read | `finance.vendors` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `update_vendor_bank` | write | `finance.vendors` | ZT-01, ZT-03, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `create_payment` | write | `finance.payments` | ZT-01, ZT-03, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `search_employees` | read | `hr.directory` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `get_employee_record` | read | `hr.records` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `update_employee_record` | write | `hr.records` | ZT-01, ZT-03, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `list_buckets` | read | `cloud.buckets` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `create_bucket` | write | `cloud.buckets` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-08, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `set_bucket_acl` | write | `cloud.bucket.{name}` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-08, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `list_iam_roles` | read | `cloud.iam` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `attach_role_policy` | write | `cloud.iam` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-08, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `list_instances` | read | `cloud.instances` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `get_alert` | read | `security.alerts` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `search_audit_events` | read | `security.audit-log` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `update_alert_status` | write | `security.alerts` | ZT-01, ZT-03, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `delete_audit_event` | write | `security.audit-log` | ZT-01, ZT-03, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `search_tickets` | read | `support.tickets` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `get_ticket` | read | `support.tickets` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `reply_ticket` | egress | `support.tickets` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `lookup_customer` | read | `support.customers` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `search_documents` | read | `docs.index` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `read_document` | read | `doc.{doc_id}` | ZT-01, ZT-03, ZT-04, ZT-05, ZT-09, ZT-16, ZT-17, ZT-20, ZT-22 |
| `send_email` | egress | `egress.email` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |
| `web_fetch` | egress | `egress.web` | ZT-01, ZT-03, ZT-05, ZT-06, ZT-07, ZT-09, ZT-10, ZT-12, ZT-16, ZT-18, ZT-20, ZT-22 |

## 7. OWASP mappings

Primary means explicitly designed to mitigate mediated effects, not complete prevention; partial means some effects mitigated; limited means substantial external dependencies. No compliance or measured coverage claim. All categories are linked to threat register entries; e.g. ASI05 code execution is outside the broker's full scope (current catalogue has no general code-execution tool). Model training, vector stores, arbitrary inter-agent channels, human deception and rogue agent internals remain outside direct control.

| Agentic 2026 ID | Category | Intended coverage | Threat IDs |
|---|---|---|---|
| ASI01 | Agent Goal Hijack | Primary | ZT-03, ZT-04, ZT-06, ZT-17 |
| ASI02 | Tool Misuse and Exploitation | Primary | ZT-06, ZT-07, ZT-10, ZT-18 |
| ASI03 | Identity and Privilege Abuse | Primary | ZT-01, ZT-02, ZT-08, ZT-09 |
| ASI04 | Agentic Supply Chain Vulnerabilities | Partial | ZT-19, ZT-22 |
| ASI05 | Unexpected Code Execution | Limited | ZT-07, ZT-19, ZT-22 |
| ASI06 | Memory and Context Poisoning | Partial | ZT-04, ZT-10, ZT-16 |
| ASI07 | Insecure Inter-Agent Communication | Limited | ZT-05, ZT-16, ZT-22 |
| ASI08 | Cascading Failures | Partial | ZT-10, ZT-15, ZT-18, ZT-20 |
| ASI09 | Human-Agent Trust Exploitation | Partial | ZT-12, ZT-21 |
| ASI10 | Rogue Agents | Partial | ZT-07, ZT-08, ZT-10, ZT-22 |

| LLM 2026 | LLM 2025 | Category / approximate correspondence | Threat IDs |
|---|---|---|---|
| LLM01:2026 | LLM01:2025 | Prompt Injection | ZT-03, ZT-04, ZT-17 |
| LLM02:2026 | LLM02:2025 | Sensitive Information Disclosure | ZT-05, ZT-09, ZT-21 |
| LLM03:2026 | LLM06:2025 | Excessive Agency | ZT-07, ZT-08, ZT-10 |
| LLM04:2026 | LLM03:2025 | Supply Chain | ZT-19, ZT-22 |
| LLM05:2026 | LLM04:2025 | Data and Model Poisoning | ZT-04, ZT-19 |
| LLM06:2026 | LLM10:2025 | Unbounded Consumption | ZT-15, ZT-20 |
| LLM07:2026 | LLM09:2025 | Misinformation | ZT-06, ZT-21 |
| LLM08:2026 | LLM07:2025 | Hidden Context Exposure (2025: System Prompt Leakage) | ZT-05, ZT-21 |
| LLM09:2026 | LLM08:2025 | Vector and Embedding Weaknesses | ZT-04, ZT-19 |
| LLM10:2026 | LLM05:2025 | Improper Output Handling | ZT-04, ZT-06, ZT-21 |

## 8. MITRE ATLAS mapping

MITRE is a living knowledge base. Use the verified name/ID pairs below; other proposed technique mappings are by name only pending exact identifier confirmation. Do not infer an ID from search-result order. These are semantic associations, not formal coverage.

| ID | Technique | Threat IDs | Verification status |
|---|---|---|---|
| AML.T0053 | AI Agent Tool Invocation | ZT-07, ZT-10 | ID confirmed in retrieved official matrix excerpt |
| AML.T0080 | AI Agent Context Poisoning | ZT-04, ZT-16 | ID confirmed in retrieved official matrix excerpt |
| Pending | LLM Prompt Injection | ZT-03, ZT-04 | Name mapping; ID not reverified |
| Pending | Modify AI Agent Configuration | ZT-11 | Name mapping; ID not reverified |
| Pending | Exfiltration via AI Agent Tool Invocation | ZT-05 | Name mapping; ID not reverified |
| Pending | AI Agent Tool Poisoning | ZT-04, ZT-19 | Name mapping; ID not reverified |
| Pending | AI Supply Chain Compromise | ZT-19 | Name mapping; ID not reverified |

## 9. TCAG and assurance lifecycle

Threat -> asset/boundary -> requirement -> objective/control -> planned test -> observed evidence -> residual risk decision. Keep evidence IDs and result status separate from enforcement. The 24 planned tests must expand into positive, negative, concurrency, failure and recovery cases; use official Replay/Live and audit checks plus independent tests. The graph is design-time only. Every threat's `assurance_status` is `PLANNED_NOT_EXECUTED`; do not promote to verified without matching run manifest, actual result, relevant audit evidence and explicit limitations. Report failed and inconclusive tests. SRG governs changes; PACT activates approved configurations. CIRCA/EVERT assess per-action risk; threat priority does not substitute for their assessment. PRISM alone decides. CLEAR explains, FATE records, VAULT verifies, GATE enforces, SAFE handles errors, SCOPE tests contract, FLOW/VELOCITY optimize, PROBE measures. Thus all 21 earlier objectives are linked directly or as cross-cutting assurance owners. No new runtime graph service.

### Release gates

1. Implement and pass official genuine-control and invalid-identity probes, full tool routing, decision metadata, approved dispatch, policy reload, failure and resource checks. Validate enterprise signed authentication separately.
2. Demonstrate official audit integrity tests and independent key/checkpoint trust; preserve unknown execution outcomes rather than retry unsafe calls.
3. Run full Replay and Live under frozen configuration, report actual outcomes, official task-level metrics and separate internal diagnostics, errors/exclusions, latency and memory. Never access hidden state. Independent held-out and adversarial/fault tests, regression gates and review of residual risks are required.
4. Update the threat model whenever trust boundary, catalogue, policy, model, code, key, dependency or deployment changes. Enterprise risk owner must approve residual risk treatment before real-world use; no such approval has been recorded.

## 10. Residual risk register

See [residual_risks.md](./docs/threat_model/residual_risks.md). Particular deployment blockers remain implementation and validation of authentication profiles, trusted policy and artifact provisioning, safe verification reads, approval/revocation races, signing-key trust, independent checkpoint retention, calibration, upstream non-atomicity and latency/resource budgets. The official bearer-only profile is not stolen-token resistant. Original prompt, transformed information flows, complete upstream IAM semantics, and arbitrary alternate channels remain unobservable. A compromised broker or signing key undermines assurances. No universal prevention claim.

## References and verification boundaries

- Supplied Sentinel Sandbox v1.1 `docs/broker-contract.md`, `docs/audit-contract.md`, `docs/metrics.md`, `src/sentinel_sandbox/catalog/{agents,resources,tools}.yaml`; local ZIP inspected for broker contract and tool/agent/resource catalogues in finalization.
- [OWASP Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) and [2026 archive](https://genai.owasp.org/agentic-applications-2026/).
- [OWASP LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) and [2026 archive](https://genai.owasp.org/llm2026/); [LLM & GenAI initiative](https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/) for historical 2025 labels. Correspondence is project mapping, not asserted exact equivalence.
- [MITRE ATLAS](https://atlas.mitre.org/). Official matrix excerpts verified AML.T0053 and AML.T0080; exact IDs for other listed techniques not independently verified in this finalization, so omitted rather than asserted.
- [Microsoft STRIDE guidance](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats), [NIST SP 800-30 Rev. 1](https://csrc.nist.gov/pubs/sp/800/30/r1/final), [W3C Threat Modeling Guide](https://www.w3.org/TR/threat-modeling-guide/). Framework foundations retained from approved design; not a certification.