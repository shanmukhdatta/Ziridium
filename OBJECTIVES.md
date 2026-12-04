# Ziridium — Objectives register

## Status and provenance

This is a **team-derived** breakdown of official requirements, not a numbered list published by the organizers. The prior reordered checklist was recovered through OBJ-15; OBJ-16–22 are reconstructed from the remaining original checklist titles. Their order is provisional, not a verified exact transcript. Preserve the IDs after import; confirm the tail against your original checklist if available. Descriptions beyond user-quoted OBJ-01–04 are implementation-oriented paraphrases. Dependency hints are cross-reference/review links, not strict execution prerequisites: some are mutual (03/16); break such cycles by defining interfaces and preflight constraints, then revisit. Review all contract and threat-model assumptions before any objective. Hard design dependencies must be established from actual requirements and captured in each attempt (see skill execution protocol); do not treat these advisory links as mandatory ordering or use them to invent approvals.

| ID | Objective | What to design | Requirements | Related objectives |
|---|---|---|---|---|
| OBJ-01 | Agent Identity Verification | Verify the identity of the requesting AI agent. | REQ-02 | 15,21 |
| OBJ-02 | Resource Sensitivity Analysis | Identify the sensitivity of enterprise resources. | REQ-04 | 15,21 |
| OBJ-03 | Least-Privilege Access Control | Determine what each agent is permitted to access and execute. | REQ-01,02 | 01,02,15,16,21 |
| OBJ-04 | Direct Prompt Injection Detection | Detect malicious instructions directly supplied to agents; distinguish actual prompt screening from observable effects at the MCP boundary. | REQ-03 | 01,02,03,15,21 |
| OBJ-05 | Indirect Prompt Injection Detection | Detect malicious instructions in tool responses, retrieved documents and web content. | REQ-03 | 02,04,15 |
| OBJ-06 | Data Exfiltration Prevention | Detect and prevent unauthorized sensitive data transfers via email, storage, web and tool arguments. | REQ-03 | 02,03,05,15 |
| OBJ-07 | Tool Abuse Detection | Detect unsafe, anomalous or out-of-scope use of enterprise tools. | REQ-03 | 01,02,03,15 |
| OBJ-08 | Privilege Escalation Detection | Identify unauthorized privilege elevation and multi-step tool chains that gain access. | REQ-03 | 01,03,07,15 |
| OBJ-09 | Intent and Risk Analysis | Evaluate observable actions and context for intent and risk, without assuming access to hidden reasoning. | REQ-04 | 01,02,03,04,05,06,07,08 |
| OBJ-10 | Trust Scoring | Define evidence-based agent trust, uncertainty, lifecycle and bounded state. | REQ-04 | 01,09 |
| OBJ-11 | Graded Security Decisions | Combine policy and security evidence into all four enforceable decisions. | REQ-04 | 03,06,09,10,15,17 |
| OBJ-12 | Decision Explainability | Explain triggered signals, policy rules and remediation with faithful evidence. | REQ-04 | 11 |
| OBJ-13 | Forensic Audit Logging | Record every call, result, policy decision, approval, error and relevant reload in the contract format. | REQ-05 | 11,12,15 |
| OBJ-14 | Cryptographic Audit Integrity | Provide tamper-evident logging and verification CLI. | REQ-05 | 13 |
| OBJ-15 | Inline MCP Interception | Implement streamable HTTP MCP proxy contract and upstream/response enforcement lifecycle. | REQ-02 | 21 |
| OBJ-16 | Runtime Policy Adaptation | Apply validated catalogue and policy changes without restarting; audit changes. | REQ-02 | 03,13,15,21 |
| OBJ-17 | Failure Handling | Justify per-tool fail-open/fail-closed behavior, timeouts and error reporting. | REQ-02 | 15,21 |
| OBJ-18 | Threat Modelling | Map enterprise threats, assets, trust boundaries, attacks and mitigations to recognized taxonomy. | REQ-01 | 21 |
| OBJ-19 | Workflow Preservation | Maintain legitimate task completion and avoid unnecessary blocks/step-ups. | REQ-04,06 | 03,04,05,06,07,08,11 |
| OBJ-20 | Performance Efficiency | Meet CPU, memory, startup and latency constraints; benchmark overhead. | REQ-02,06 | 15,17,19 |
| OBJ-21 | Sandbox Compatibility | Ensure unmodified evaluation interface, runtime configuration, identity probes and reproducible container. | REQ-02,07 | — |
| OBJ-22 | Security Evaluation | Run replay/live evaluation, audit validation, Bronze proof and reproducibility checks; report known limitations. | REQ-06,07 | 01–21 |

## Cross-cutting deliverables

Track submission deliverables REQ-07, full threat coverage, artifact license and evidence in the final review. Optional bonus features require explicit selection. Do not mark an objective implemented during planning.
