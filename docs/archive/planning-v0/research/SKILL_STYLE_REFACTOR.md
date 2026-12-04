# Skill style refactor — 2026-12-04

Scope: 33 existing tracked files at commit `0b3b39f47ee5565fa2b5fd01d2fe8b5df4a1a2db`, plus six new output templates and this report. This is a documentation/workflow refactor, not objective research or application implementation.

## Design references

Adapted principles from Matt Pocock's actual skills inspected at [e4d08bb](https://github.com/mattpocock/skills/tree/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1): [writing-for-agents](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/productivity/writing-for-agents/SKILL.md) (context pointers, progressive disclosure, checkable completion), [grilling](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/productivity/grilling/SKILL.md) (dependency frontier, fact finding vs user decisions), [research](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/engineering/research/SKILL.md) (fresh context, primary sources), [domain-modeling](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/engineering/domain-modeling/SKILL.md) (precise vocabulary and decisions), [tdd](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/engineering/tdd/SKILL.md) and [to-tickets](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/engineering/to-tickets/SKILL.md) (observable seams and vertical slices). No upstream skill copied verbatim; project-specific adaptation, not a claim of certification.

The master recipe specifies seven stages, each with a concrete action, stage-specific pointer and checkable completion gate. Detailed instructions belong in the relevant reference; output templates specify evidence, not prewritten conclusions. Preserve the single orchestrator, fresh independent roles, bounded retries, immutable review evidence and user-reserved choices. The explicit invocation remains portable across Codex/Antigravity; native skill discovery and tool support must be checked in preflight.

## Per-file report

Paths below under the skill directory are relative to `.agents/skills/objective-to-architecture/`. UPDATED/ADDED means the writing or template structure was refactored; PRESERVED means no useful change was necessary. None means that an objective or its design has been approved.

| File | Disposition | Responsibility |
|---|---|---|
| SKILL.md | UPDATED | Seven-stage recipe, stage pointers, explicit Done criteria. |
| references/execution-protocol.md | UPDATED | Frontier, authority, roles, budget, recovery, overall states. |
| references/research-protocol.md | UPDATED | Independent briefs, source evidence, alternatives and selection. |
| references/architecture-protocol.md | UPDATED | Incremental shared interfaces, budget, observable test seams. |
| references/verification-protocol.md | UPDATED | Eight mandatory gates, counterexamples and final review. |
| references/documentation-schema.md | UPDATED | One evidence schema and exact output/template pointers. |
| templates/preflight.md | ADDED | Source versions, real contract, tools, blockers and ledger checks. |
| templates/requirements.md | ADDED | Requirement-to-behavior/acceptance map and research brief. |
| templates/research-report.md | UPDATED | Claim-level evidence, baseline, license and adaptation. |
| templates/synthesis.md | ADDED | Orchestrator comparison, selection, uncertainty and tradeoffs. |
| templates/architecture-delta.md | ADDED | Shared interfaces, lifecycle, budget, impact and public seams. |
| templates/review.md | UPDATED | Independent reviewer identity, candidate hashes and gate evidence. |
| templates/adr.md | UPDATED | Context, alternatives, decision, consequences, verification. |
| templates/plan-section.md | ADDED | Accepted objective section with implementation and acceptance criteria. |
| templates/final-review.md | ADDED | REQ-01–07 coverage, revision map, integrated review and verdict. |
| AGENTS.md | UPDATED | Slim project rules, authority, phase boundaries and pointers. |
| PROBLEM_STATEMENT.md | UPDATED | Preserve requirement/source index; link project constraints to governing references. |
| OBJECTIVES.md | UPDATED | Clear provenance and frontier pointer; preserve all 22 objective rows. |
| PLAN.md | UPDATED | Accepted behavior only, seed table, plan-section and handoff pointers. |
| ARCHITECTURE.md | UPDATED | Preserve scored diagram and limitations; link delta protocol/template. |
| PROGRESS.md | UPDATED | Preserve all pending states, counters and blockers; document refactor checkpoint. |
| GLOSSARY.md | UPDATED | Clarify authentication, potential exposure and actual effect. |
| README.md | UPDATED | Human setup, document index, launch and next-phase guidance. |
| START_PLANNING.md | UPDATED | One invocation; no duplicated process. |
| research/README.md | UPDATED | Evidence and audit pointers, no approval by filename. |
| decisions/README.md | UPDATED | Immutable seeds, active ADR convention and template. |
| issues/README.md | UPDATED | User-approved seams, frontier, later TDD and tracer-bullet workflow. |
| sources/README.md | UPDATED | Preflight template pointer, no verification by expected hash alone. |
| sandbox/README.md | UPDATED | Actual contract preflight pointer; evaluation belongs to implementation. |
| research/SKILL_STYLE_REFACTOR.md | ADDED | This per-file audit and limitations. |
| .gitignore | PRESERVED | Original source, credential and recovery-journal exclusions. |
| idea.md | PRESERVED | Original vision; already labeled historical. |
| WHAT_TO_BUILD.md | PRESERVED | Plain-language overview; already qualified by authoritative source index. |
| decisions/seed/ZIRIDIUM_DESIGN_DECISIONS.md | PRESERVED | Immutable prior OBJ-01–03 decisions. |
| decisions/seed/OBJ-04-proposal.md | PRESERVED | Unapproved CAPIG candidate. |
| research/WORKFLOW_AUDIT.md | PRESERVED | Historical audit evidence. |
| scripts/check_planning.py | PRESERVED | Existing manifest/ledger validator; schema unchanged. |
| scripts/test_check_planning.py | PRESERVED | Existing synthetic validator tests. |
| src/.gitkeep | PRESERVED | Empty implementation placeholder. |
| tests/.gitkeep | PRESERVED | Empty broker-test placeholder. |

## Checks

The staged tree contains the original 33 paths plus seven new paths (40 total). 23 original files changed; ten retained their original blob hashes; no deletions. The main skill shrank from 6,775 to 4,912 bytes (27.5%). Direct staged-blob checks confirmed OBJ-01–22 in registry and ledger, zero approved objectives, original pending/review states, REQ-01–07 present, seven Done gates and all main-skill file pointers resolved. No manifest schema or validator code change.

The unchanged validator and test files matched their tracked Git blob hashes locally. Re-ran the 11 synthetic unit tests and initial local ledger validation: PASS. The local initial-ledger run is not a run of the agent workflow; staged ledger shape was checked separately. Neither structural checks nor tests prove native independent reviewer behavior or security.

## Remaining gates

All 22 objectives await actual independent review. The signed-only authentication conflict, original prompt visibility, broker-local ML feasibility, provisional tail ordering and source-version discrepancies remain in the ledger. No source original or prior design decision was overwritten, and no scope, license or authentication policy was selected on the user's behalf. No Codex/Antigravity run, broker implementation or official Sentinel evaluation was performed. Run preflight and the skill next; continue with independently supported work or record blockers.
