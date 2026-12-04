# Ziridium — Consolidated implementation plan

**State:** DESIGN_ONLY / not implementation-ready. Canonical approved sections are intentionally empty. Objective review is separate from user approval and implementation. Use exact `## OBJ-XX — ...` headings for accepted designs and link the active revision and gate manifest from `PROGRESS.md`. The three user-selected seeds and one proposed approach must be independently re-reviewed; they are not missing work and must not be silently replaced.

## Goal and success definition

Deliver a reproducible offline inline MCP broker satisfying REQ-01–07 and the official unmodified Sentinel tests, with strong enforcement and legitimate utility. See `PROBLEM_STATEMENT.md` and `OBJECTIVES.md`.

## Prior design inputs (not accepted by the new review gate)

| Objective | Starting point | Design status |
|---|---|---|
| OBJ-01 | EDBTA: signed timestamps, nonce, Ed25519, bearer token. | User-selected; **blocking mismatch:** official runner sends only bearer credentials; evaluation uses unmodified release. See seed, contract and BLOCK-001. |
| OBJ-02 | PDIFC: catalogue + content inspection + confidentiality/integrity lattice + observable provenance. | User-selected; re-review detection, uncertain flow, CPU, unknown resources. |
| OBJ-03 | CALPE: task-aware ABAC, OPA/Rego, YAML, default deny, approved step-up. | User-selected; re-review trusted task visibility, hot reload, OPA and approval semantics. |
| OBJ-04 | CAPIG: proposed PIGuard, structural and action consistency signals. | Not selected; benchmark candidates and distinguish prompt input vs tool effects. See seed note. |

## Approved objective designs

<!-- Orchestrator inserts reviewed sections in stable OBJ order. Each must link its ADR, research, verification report, interfaces, proposed public test seams, acceptance scenarios and limitations. Do not copy speculative findings here as approved. -->

## Shared interfaces and components

<!-- Populate during architecture integration; synchronize with ARCHITECTURE.md. -->

## Cross-objective requirements and acceptance matrix

<!-- Map REQ IDs to objective sections, vertical slices (later), official and independent tests, expected measurable outcomes and evidence. -->

## Implementation sequencing (later)

After separate user approval of design and test seams: inspect installed skills (current upstream uses `to-spec`, `to-tickets`, `implement-spec`, `tdd`; older versions differ) -> dependency-aware vertical slices approved by user -> one human-reviewed tracer bullet -> bounded TDD implementation -> independent code review -> official replay/live and audit tests. Do not create or implement tickets before final design gate unless explicitly asked.
