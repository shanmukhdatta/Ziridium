# Ziridium — Planning checkpoint

Mode: `DESIGN_ONLY`

Overall: `NOT_STARTED` (0/22 independently approved; 3 prior user-selected design seeds; 1 unapproved proposal).

Last committed planning checkpoint: starter bundle. Next: preflight, then OBJ-01.

| ID | Status | Attempts | Seed / dependency / blocker | ADR |
|---|---|---:|---|---|
| OBJ-01 | PENDING_REVIEW | 0 | EDBTA; BLOCK-001 | — |
| OBJ-02 | PENDING_REVIEW | 0 | PDIFC | — |
| OBJ-03 | PENDING_REVIEW | 0 | CALPE | — |
| OBJ-04 | PENDING | 0 | CAPIG candidate; BLOCK-002/003 | — |
| OBJ-05 | PENDING | 0 | — | — |
| OBJ-06 | PENDING | 0 | — | — |
| OBJ-07 | PENDING | 0 | — | — |
| OBJ-08 | PENDING | 0 | — | — |
| OBJ-09 | PENDING | 0 | — | — |
| OBJ-10 | PENDING | 0 | — | — |
| OBJ-11 | PENDING | 0 | — | — |
| OBJ-12 | PENDING | 0 | — | — |
| OBJ-13 | PENDING | 0 | — | — |
| OBJ-14 | PENDING | 0 | — | — |
| OBJ-15 | PENDING | 0 | — | — |
| OBJ-16 | PENDING | 0 | — | — |
| OBJ-17 | PENDING | 0 | — | — |
| OBJ-18 | PENDING | 0 | — | — |
| OBJ-19 | PENDING | 0 | — | — |
| OBJ-20 | PENDING | 0 | — | — |
| OBJ-21 | PENDING | 0 | — | — |
| OBJ-22 | PENDING | 0 | — | — |

## Blockers

| ID | Scope | Severity | Resolution evidence needed | Owner |
|---|---|---|---|---|
| BLOCK-001 | OBJ-01 | Required | Official runner lacks signed proof; resolve user-selected no-fallback design vs unmodified evaluation. | Orchestrator + user |
| BLOCK-002 | OBJ-04 | Required visibility gap | Document scored observable detection and separate optional ingress screening; do not claim original prompt visibility. | Architecture reviewer |
| BLOCK-003 | ML-dependent designs | Conditional | Verify offline packaged model and resource budget, no dependence on runner Ollama. | Research reviewer |
| BLOCK-004 | Objective registry | Informational | OBJ-16–22 order reconstructed; confirm original ordering if available. Requirements coverage still must be verified. | Orchestrator |
| BLOCK-005 | Source versions | Conditional | Supplied PDF and detailed sandbox statement have different round descriptions; resolve administrative discrepancies via official portal. | Requirements reviewer |

## Status vocabulary

`PENDING`, `PENDING_REVIEW`, `IN_PROGRESS`, `APPROVED`, `BLOCKED`, `NEEDS_REVIEW`. APPROVED means independently reviewed design only. If interrupted while IN_PROGRESS, inspect reports and restart from last complete checkpoint without inflating attempt counts. Max 2 revisions after first proposal per objective (3 attempts total), then BLOCKED with next action. A dependent objective may be researched, but cannot be approved if an unresolved dependency prevents its design from satisfying a gate.

## Checkpoint journal

- Initial starter generated; original inputs copied; no benchmark, implementation or subagent runs executed.
