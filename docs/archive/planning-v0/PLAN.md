# Ziridium — Consolidated implementation plan

State and active revisions: [PROGRESS.md](PROGRESS.md). This is the canonical accepted behavior, not the research scratchpad or implementation status.

## Goal

Deliver the reproducible offline inline MCP broker required by [REQ-01–07](PROBLEM_STATEMENT.md), with security enforcement, explainable decisions, verifiable audit and legitimate utility. The [objective register](OBJECTIVES.md) decomposes those obligations.

## Prior design inputs (awaiting independent review)

| Objective | Seed | Decision status |
|---|---|---|
| OBJ-01 | EDBTA — bearer + signed freshness and proof of possession | User-selected; BLOCK-001 |
| OBJ-02 | PDIFC — catalogue, content, confidentiality/integrity and observable provenance | User-selected |
| OBJ-03 | CALPE — task-aware ABAC, OPA/Rego and YAML | User-selected |
| OBJ-04 | CAPIG — candidate guardrail with structural and action-consistency signals | Proposal only; BLOCK-002/003 |

Read the [original design seeds](decisions/seed/) when those objectives are selected. Re-review, preserve prior user commitments and record conflicts under the skill's authority rule.

## Approved objective designs

<!-- Initially empty. For each accepted revision use the installed objective-to-architecture skill's templates/plan-section.md; exact H2 heading and active links are checked by the validator. -->

## Cross-objective requirements and acceptance matrix

<!-- During integration, map each official requirement to accepted objectives, public test seams, expected outcomes, resource targets and planned evidence. Record gaps honestly. -->

## Handoff

Shared interfaces live in [ARCHITECTURE.md](ARCHITECTURE.md). The final review is the design exit gate, followed by user approval. Implementation workflow: see [issues/README.md](issues/README.md).
