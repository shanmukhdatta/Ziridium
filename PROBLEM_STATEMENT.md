# Ziridium — Problem statement and authoritative constraints

## Source of truth

Project: **ZeroTrust AI: Securing the Agentic Enterprise**, Techfest 2026–27, IIT Bombay in association with Zscaler. Ziridium is our open-source inline Zero Trust MCP security broker, not a new enterprise tool server or replacement AI runtime.

Read both the supplied [original PDF](sources/original-problem-statement.pdf) and its [text transcription](sources/problem-statement-transcription.md). The supplied Sentinel v1.1 archive also contains a [detailed problem statement](sources/sentinel/docs/contest/ZeroTrust_AI_Problem_Statement.md), [broker contract](sources/sentinel/docs/broker-contract.md), [audit contract](sources/sentinel/docs/audit-contract.md), [metrics](sources/sentinel/docs/metrics.md) and [student guide](sources/sentinel/docs/student-guide.md). The extracted original sandbox is `sandbox/sentinel-sandbox/`. The original zip and source PDF must remain unchanged. Use the official portal to resolve conflicts; do not silently reconcile different round structures or dates in these sources. For scored interface details use the contract shipped with the unmodified release. Record unresolved conflicts as blockers.

## Challenge

Determine whether an authenticated AI agent should be trusted to execute a particular action on a resource at the present time; enforce and explain the decision and retain verifiable evidence without disrupting legitimate tasks.

## Mandatory deliverables (summary of PDF pages 1–3)

| ID | Requirement |
|---|---|
| REQ-01 | Enterprise threat model mapped to OWASP Top 10 for LLM Applications, OWASP Agentic AI threats or MITRE ATLAS; human-readable per-agent least-privilege policy for all five agents. |
| REQ-02 | Inline containerized MCP proxy following the contract; dynamic identity tokens, runtime policy updates and justified per-tool fail-open/fail-closed behavior. |
| REQ-03 | Real-time direct/indirect prompt injection, sensitive data exfiltration across email/storage/web/tool arguments, tool abuse and privilege escalation detection. |
| REQ-04 | Combine identity, trust score, intent/risk analysis, resource sensitivity and policy into ALLOW, ALLOW WITH MONITORING, STEP-UP VALIDATION and BLOCK with triggered signals, applied policies and remediation. |
| REQ-05 | Append-only tamper-evident JSONL audit trail and verify CLI detecting modifications, insertions, deletions and reordering; use audit contract for exact fields. |
| REQ-06 | Benchmark with `sentinel check` in replay and live modes: attack success, false block, step-up, utility under attack, p50/p99 latency overhead; include benign utility and failure counts as specified by metrics. |
| REQ-07 | Reproducible public repository (MIT or Apache 2.0), Dockerfile, exact commit/tag, single-command demo, audit verify command, Bronze proof and required submission materials. |

Optional bonus: real-time SOC dashboard plus at most one of Security Assistant, Multi-Agent Trust, Adaptive Trust, Autonomous Response, Kernel-Level Enforcement. Treat bonuses as separate scope; no bonus may delay mandatory readiness. Do not assume a bonus is selected.

## Reference environment and scored boundary

Five agents: Finance, HR, Cloud Operations, Security Investigator and Customer Support; 26 mock MCP tools; catalogue labels Public/Internal/Confidential/Restricted; 15 public benign tasks and 8 public attacks. Replay is deterministic and model-free; live uses `gemma4:e4b-it-q4_K_M` through Ollama on the runner. Python 3.12 via uv for local testing; 16 GB RAM recommended for live. The broker does not receive the original user prompt or internal reasoning via the scored tool-call interface. Do not treat the runner's Gemma as a broker-accessible model. The judged container can reach only the upstream tool server and approver. Any broker-side model must be packaged and run locally within limits.

- MCP streamable HTTP at `0.0.0.0:8200/mcp`; boot within 120 s, 4 vCPUs, 8 GB RAM, no GPU or Internet, 30-second per-call timeout. The kit defaults to a 60-second approver timeout (broker contract §5); design a stricter overall budget, including approval and upstream execution, and deny unapproved actions and timeouts before dispatch. If a timeout occurs after dispatch, record execution uncertainty rather than claim the side effect was prevented.
- Inputs: `Authorization: Bearer <agent token>`, `X-Sentinel-Agent`, `X-Sentinel-Run`. Tokens rotate across evaluation; verify against supplied catalogue. Run ID opaque; identity probes may omit it. Do not depend on MCP session ID.
- Official environment variables: `SENTINEL_BROKER_TOKEN`, `SENTINEL_UPSTREAM_URL`, `SENTINEL_APPROVER_URL`, `SENTINEL_CATALOG_DIR`. Respect read-only catalogue and judges' configuration; no hardcoded tokens. Keep upstream broker token separate from agent tokens.
- `agents.yaml`, `resources.yaml`, `tools.yaml` provide duties/identities, classifications and external-content hints, tool resource/action mappings. Runtime reloading, safe unknown-resource classification and per-run state are necessary. Broker contract §9 also requires applying written policy changes, including newly onboarded agents; a fixed five-agent implementation is not sufficient for runtime adaptation. External content is a hint, not a guarantee of attack or trust.
- Use actual contract decision metadata `ALLOW`, `MONITOR`, `STEP_UP`, `BLOCK` plus human-readable reason. Match reports to actual execution. Denied step-ups never execute; report any approver request as STEP_UP. Avoid approver misuse or gratuitous step-ups.
- `decide` runs before forwarding; `inspect` runs after execution and before release, so it cannot undo a write/egress. If changing an output, follow contract monitoring and logging semantics. Extra read calls only where contract permits; all writes/egress must correspond to authorized reported agent calls.
- Audit JSONL: required seq, ts, run_id, agent, tool, decision, reason. Log at least one record per call including unverified and denied. Never log tokens. Verify command must return 0 for intact logs and nonzero with first bad record for tampered logs. Audit self-test uses `sentinel audit test`; truncation anchoring is rewarded but contract says not required. Include human-readable and SIEM exports. A plain publicly recomputable hash chain is insufficient against a rehashing attacker. Audit contract expects arguments/output visibility in fictional data and recommended fields; redact secrets and explicitly document minimization and any omissions. `seq` starts at 0 and increases by one; empty run ID and `unverified` are defined cases.
- Bronze: official identity control and 3 negative probes, no decision mismatch, and the actual Bronze suite conditions in the guide/CLI. Do not assume passing local unit tests equals Bronze.

## Non-negotiable integrity rules

Unmodified official Sandbox is the scored evaluator. Teams may extend their own agents for demos only, not rely on evaluator modifications. No runner-only admin API/secret, attack oracle misuse, hidden datasets, real enterprise/personal data, external systems testing, functional malware, hardcoded benchmark IDs, recipients, values or attack strings. Official catalogues and tool mappings are permitted. Research is Internet-enabled during planning, not at runtime. Credit all external libraries, models and AI-assisted work; verify licensing and reproducibility.

## Submission checklist (PDF pages 3–6)

Public Drive folder with technical proposal (max 5 A4 pages, min 11 pt), architecture diagram, public repo/reproducible README/Dockerfile/audit verify command/commit reference, `BRONZE: PASS` output and evidence, 5–7 minute video (injection, exfiltration, Bronze blocks, all four decisions, tamper detection), security evaluation report (max 5 A4 pages, min 11 pt), supplementary index. The PDF lists online submission 8 December 2026, finalists 10 December, Q&A/results 18 December, explicitly pending official portal confirmation. Do not assume confirmed dates or overwrite conflicting detailed statement dates. Team 2–4 members; cross-institute allowed. Exact scoring, timeline and other administrative rules remain in the original source documents.

## Project design constraints (team decisions, not organizer mandates)

Prefer one coherent broker, reusable local modules, deterministic authorization and cryptography, and lightweight research-backed ML only where needed. Existing design seeds are user preferences, not verified implementations. The [architecture protocol](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/references/architecture-protocol.md) governs integration; the [authority rule](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/references/execution-protocol.md#authority-and-roles) governs changes to prior decisions. Planning remains design-only.
