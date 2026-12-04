# Architecture integration

Dispatch a fresh architect with the requirements brief, synthesis, current plan and architecture, glossary, official contract and relevant decisions. The architect proposes an incremental [architecture delta](../templates/architecture-delta.md); the orchestrator alone publishes approved changes.

## Design the interface

- Reuse existing capabilities. Justify each new module, model, dependency or service by a meaningful tradeoff.
- Define owner, consumers, version, input/output schema, trusted source and unknown state, errors, ordering, side effects and lifecycle. Keep shared evidence records with provenance and reason IDs; avoid redundant trust scores.
- Specify actual observable pre-call and post-call behavior, policy precedence and release restrictions. AI provides evidence, never authority. Hard denies cannot be overturned by a model, trust score or approval.
- Preserve the unmodified Sentinel wire contract and scored boundary. Separate optional ingress/agent integrations, runtime, control plane and development workflow. No assumed access to hidden prompts, reasoning, agent variables or runner-side Gemma.
- Allocate CPU, RAM, startup and total call budget. Include approval and upstream work within the outer deadline; see project source index for exact constraints. Before dispatch prevent unauthorized side effects; after dispatch log uncertain effects and avoid blind retries of non-idempotent actions.
- Address race/replay, run and tenant isolation, stale policy/atomic reload, new agent onboarding, bounded state, secret minimization, audit causality and per-tool failure behavior.

## Test the seam

Define behavior at the highest observable boundary: MCP request/result, actual upstream effect, approval and audit record. Include positive, negative and fault scenarios with independently derived expected outcomes; specify internal tests only where the public seam cannot establish the required invariant. Check all four decisions against actual execution.

## Return the delta

Record component/interface changes, accepted dependency revisions, compatibility constraints, resource budget, proposed public test seams, acceptance scenarios and prior decisions that must be reopened. Preserve previous reviewed designs unless the reviewer identifies an evidence-backed conflict; use the authority rule for user-selected decisions.

**Done:** a single coherent delta exists with explicit contracts, failure paths, tests and invalidation impact. No change to canonical files by the architect.
