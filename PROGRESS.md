# Ziridium — Planning checkpoint

Mode: `DESIGN_ONLY`

Overall: `NOT_STARTED` (0/22 independently approved; 3 prior user-selected seeds; 1 proposal).

Last valid checkpoint: starter + workflow audit + skill style refactor + portable v3 evidence schema + external skill migration. Next: preflight, then lowest eligible objective.

| ID | Status | Attempts | Revision | ADR | Gate | Reason / next action |
|---|---|---:|---:|---|---|---|
| OBJ-01 | PENDING_REVIEW | 0 | — | — | — | EDBTA; BLOCK-001 |
| OBJ-02 | PENDING_REVIEW | 0 | — | — | — | PDIFC |
| OBJ-03 | PENDING_REVIEW | 0 | — | — | — | CALPE |
| OBJ-04 | PENDING | 0 | — | — | — | CAPIG candidate; BLOCK-002/003 |
| OBJ-05 | PENDING | 0 | — | — | — | — |
| OBJ-06 | PENDING | 0 | — | — | — | — |
| OBJ-07 | PENDING | 0 | — | — | — | — |
| OBJ-08 | PENDING | 0 | — | — | — | — |
| OBJ-09 | PENDING | 0 | — | — | — | — |
| OBJ-10 | PENDING | 0 | — | — | — | — |
| OBJ-11 | PENDING | 0 | — | — | — | — |
| OBJ-12 | PENDING | 0 | — | — | — | — |
| OBJ-13 | PENDING | 0 | — | — | — | — |
| OBJ-14 | PENDING | 0 | — | — | — | — |
| OBJ-15 | PENDING | 0 | — | — | — | — |
| OBJ-16 | PENDING | 0 | — | — | — | — |
| OBJ-17 | PENDING | 0 | — | — | — | — |
| OBJ-18 | PENDING | 0 | — | — | — | — |
| OBJ-19 | PENDING | 0 | — | — | — | — |
| OBJ-20 | PENDING | 0 | — | — | — | — |
| OBJ-21 | PENDING | 0 | — | — | — | — |
| OBJ-22 | PENDING | 0 | — | — | — | — |

## Blockers

| ID | Scope | Severity | Resolution evidence needed | Owner |
|---|---|---|---|---|
| BLOCK-001 | OBJ-01 | Required | Official runner lacks signed proof; resolve user-selected no-fallback design vs unmodified evaluation. | Orchestrator + user |
| BLOCK-002 | OBJ-04 | Required visibility gap | Document scored observable detection and separate optional ingress screening; do not claim original prompt visibility. | Architecture reviewer |
| BLOCK-003 | ML-dependent designs | Conditional | Verify offline packaged model and resource budget, no dependence on runner Ollama. | Research reviewer |
| BLOCK-004 | Objective registry | Informational | OBJ-16–22 order reconstructed; confirm original ordering if available. Requirements coverage still must be verified. | Orchestrator |
| BLOCK-005 | Source versions | Conditional | Supplied PDF and detailed sandbox statement have different round descriptions; resolve administrative discrepancies via official portal. | Requirements reviewer |

## Status vocabulary

`PENDING`, `PENDING_REVIEW`, `IN_PROGRESS`, `APPROVED`, `BLOCKED`, `NEEDS_REVIEW`. See [execution protocol](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/references/execution-protocol.md) for eligibility, revisions, attempts and overall states, and [documentation schema](https://github.com/shanmukhdatta/dattu-skills/blob/4aec94828c0a9a99eb849e185317007f067f5824/skills/objective-to-architecture/references/documentation-schema.md) for required evidence. APPROVED is design-only. Blocked rows need evidence, owner and next action; independent work may continue. Do not mark a blocker resolved before evidence exists.

## Checkpoint journal

- Starter: no broker implementation or benchmark; prior selected seeds preserved.
- Workflow audit: ledger schema, independent evidence and recovery rules hardened. No objective research run or objective approved by this audit.
- Style refactor: added output templates and streamlined stage-specific instructions; no objective attempt begun or approved.
- Portable v3 migration: schema v2 config, project domain profile, checkpoint helper and regression validator added. All objectives remain at their original initial statuses; no objective approval or attempt fabricated.
- Skill migration: external package pinned at 4aec94828c0a9a99eb849e185317007f067f5824; existing planning state and seeds retained. No objective attempt or approval added.
