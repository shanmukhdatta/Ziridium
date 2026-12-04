# Ziridium — Canonical architecture

**Status:** Initial scored-boundary sketch; no accepted detailed architecture. See [PROGRESS.md](PROGRESS.md) for active revisions.

## Scored system context

```mermaid
flowchart LR
  U[Sentinel runner and five agents] -->|MCP streamable HTTP, agent token and headers| Z[Ziridium broker]
  Z -->|MCP, broker token and verified identity| T[Acme Global tool server]
  T -->|Tool result| Z
  Z -->|Decision and inspected result| U
  C[Read-only trusted catalogues] --> Z
  P[Team policy configuration] --> Z
  Z -->|Reported STEP_UP only| H[Approver]
  Z --> A[Audit JSONL and verifier]
```

Trust boundaries: agent/runtime -> broker -> upstream tools; privileged configuration and audit keys; untrusted resource content; approver; management/control plane. Scored broker has no other network routes. The runner has Gemma in live mode; do not draw it inside the broker as an available remote service. Do not add agent-side protocol requirements to scored deployment without official support.

## Initial candidate responsibilities (subject to review)

- MCP adapter / contract, verified identity, run lifecycle and validated request normalization.
- Resource/security labeling and observable provenance; per-run state.
- Deterministic authorization, injection/exfiltration/tool-abuse/escalation signals, intent/risk and trust assessment.
- Policy-constrained decision engine; approval and upstream forwarding; output inspection and response metadata.
- Explanation and tamper-evident audit; validated hot reload and failure handling; performance and evaluation.

These are responsibilities, not mandated separate services. Favor shared interfaces and one deployable broker unless evidence justifies more. Use the [architecture delta template](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/templates/architecture-delta.md) for every candidate and the [architecture protocol](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/references/architecture-protocol.md) for integration rules. No final language/framework/module boundaries beyond contract are locked by this sketch. Add reviewed component contracts, schemas, sequence diagrams, trust boundaries, ownership, policy precedence, concurrency/atomicity, storage/retention, resource budgets, failure paths and versioned ADR links incrementally. Maintain a single consistent architecture; do not redraw it from scratch for every objective. Each accepted objective has a `## OBJ-XX — ...` delta/reference with explicit shared interface revision, consumers, dependencies, and impacted prior approvals. Keep candidate deltas under research until accepted. Allocate a 30-second total call budget, including the approver whose kit timeout is 60 seconds; avoid dispatching writes/egress without enough budget; a timeout after dispatch does not prove a side effect was prevented. Record uncertain outcomes and prohibit blind retries of non-idempotent actions.

## Accepted architecture revisions

<!-- Orchestrator applies only independently reviewed deltas. -->

## Integration blockers

- BLOCK-001: OBJ-01 user-selected signed request protocol conflicts with the official bearer-only client. Rejecting unsigned calls would fail the genuine identity control. No fallback is approved by the user; do not silently weaken or fabricate proofs. Recommend a documented resolution and request decision if needed.
- BLOCK-002: Original direct user prompt is not delivered to the MCP broker; distinguish detection of observed injection evidence/effects from actual ingress screening. Any optional ingress interface is outside scored boundary.
- BLOCK-003: Runner-side Gemma not a network dependency available to judged broker. If adding ML, prove packaged offline runtime/resource fit.
