# Workflow audit — 2026-12-04

**Scope:** static review of all 28 tracked paths at Ziridium commit `c542115288417dd8827afec9ac79219071f1d50e` against the requested objective-to-architecture loop. The original Sandbox and problem statement are local-only inputs; no application code or objective research loop was run. Three user-selected design seeds remain pending independent review and OBJ-04 remains a candidate. This is not an independent subagent approval of any objective.

## Upstream skill study

Matt Pocock's skills at commit [`e4d08bb`](https://github.com/mattpocock/skills/tree/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1) were inspected directly. Relevant paths: `skills/productivity/grill-me/SKILL.md` (alias to grilling), `grilling/SKILL.md` (dependency frontier; discover facts, reserve decisions for user), `writing-for-agents/SKILL.md` and `SKILL-MECHANICS.md` (progressive disclosure, single source of truth, checkable completion), `handoff/SKILL.md` (pointers rather than duplicated context); `skills/engineering/research/SKILL.md` (fresh context, original-source evidence), `domain-modeling/SKILL.md` (glossary, sparing ADRs), `to-spec/SKILL.md`, `to-tickets/SKILL.md`, `implement-spec/SKILL.md`, `tdd/SKILL.md` (seams, frontier, vertical slices, fresh implementer per ticket); `skills/in-progress/loop-me/SKILL.md` (trigger/checkpoints/done). Adapt principles, not an imitation of a user-interview workflow. User delegates routine design decisions; explicit user commitments and material changes remain reserved. Installed skill versions may differ from upstream.

## Per-file findings and dispositions

| Original path | Disposition and finding |
|---|---|
| AGENTS.md | Tightened always-loaded authority, write ownership and pointers; no application changes. |
| .agents/skills/objective-to-architecture/SKILL.md | Rewritten as seven ordered stages with checkable completion gates; branch-specific details disclosed. |
| references/research-protocol.md (within skill) | Independent briefs, primary-source evidence and code/weight licensing checks clarified. |
| references/architecture-protocol.md (within skill) | Interface ownership/revision, test seams, timeout budget and invalidation added. |
| references/verification-protocol.md (within skill) | Exact gate keys, source-grounded counterexamples and stale-review checks. |
| references/documentation-schema.md (within skill) | Attempt directories, immutable revision records, hashes, status and final manifest schemas. |
| templates/adr.md (within skill) | Revision-specific decision record and test seams. |
| templates/research-report.md (within skill) | Explicit provenance, comparisons and uncertainty. |
| templates/review.md (within skill) | Gate keys, exact candidate and revision review. |
| PROBLEM_STATEMENT.md | Preserved requirement index; clarify budget, onboarding, audit details against original contracts. |
| OBJECTIVES.md | Preserve 22 IDs; distinguish advisory related links from real hard dependencies; last seven titles/order remain provisional. |
| PLAN.md | Keep approved sections empty; make acceptance seams, active revision and downstream handoff explicit. |
| ARCHITECTURE.md | Preserve scored boundary and blockers; define versioned deltas and timeout/side-effect uncertainty. |
| PROGRESS.md | Canonical ledger with revision and gate paths; still 0/22 reviewed. |
| START_PLANNING.md | Short launch pointer, no repeated protocol. |
| README.md | Setup, validator, current upstream skill names and explicit phase boundaries. |
| .gitignore | Preserve source/secret exclusions; ignore local recovery journal. |
| WHAT_TO_BUILD.md | Keep original plain-English explanation; clarify authority, tamper-evident not tamper-proof and provisional date. |
| idea.md | Keep original vision; identify it as historical context rather than binding technology decisions. |
| sources/README.md | Verify restored originals and extracted code against archive. |
| sandbox/README.md | Clarify local restoration and unmodified evaluator. |
| decisions/README.md | Align decision record revisions with ledger. |
| decisions/seed/ZIRIDIUM_DESIGN_DECISIONS.md | Preserve verbatim. Contains known incompatible signed-only auth and other unverified design assumptions; not reviewed/approved by this audit. |
| decisions/seed/OBJ-04-proposal.md | Preserve verbatim; candidate only. |
| research/README.md | Specify per-attempt evidence and preflight structure. |
| issues/README.md | Confirm seams and blocking edges; no implementation tickets yet. |
| src/.gitkeep | Preserve empty placeholder. |
| tests/.gitkeep | Preserve empty placeholder. |

New files: skill `references/execution-protocol.md` (frontier, user authority, budgets, recoverable publication), `GLOSSARY.md`, `scripts/check_planning.py`, `scripts/test_check_planning.py`, this audit report. Validator is development-only, standard library, read-only. It checks ledger, approved evidence hashes, dependency revisions/cycles and final review evidence; it cannot establish true independence, source truth, semantic correctness, completeness of declared dependencies, or successful broker integration.

## Source check and real blockers

The local PDF and archive SHA-256 match `sources/README.md`. ZIP CRC check passed; six relevant extracted files matched archive bytes (broker/audit/metrics contracts, detailed contest statement, runner and broker kit). Relevant actual source anchors: broker contract §§1–3 (identity, call metadata, actual execution), §4 (step-up), §5 (30 s call vs 60 s kit approver), §6 (genuine control + 3 probes), §§8–11 (deployment, reload, network limits, catalogue); audit contract Format and Verification command; detailed statement reference-environment paragraph mandating unmodified evaluation and §Technology Stack for 4 vCPU/8 GB/runner-side Gemma. `runner.py` identity probe and run calls send bearer credentials, claimed agent, and run ID for actual tasks; they do not send signed request proof or original prompt. `broker_kit.py` uses `decide` and `inspect` before/after execution. Important blockers remain BLOCK-001 (user-selected signed-only auth), BLOCK-002 (original prompt visibility), BLOCK-003 (broker-local ML feasibility), BLOCK-004 (tail objective ordering), BLOCK-005 (administrative differences in organizer documents). These are not resolved by improving the skill. No license decision, bonus scope, or auth downgrade made without the user.

## Validation and limits

- Initial ledger: `python3 scripts/check_planning.py` -> `PLANNING STRUCTURE: PASS (0/22 approved; not a semantic review)`.
- `python3 -m unittest discover -s scripts -p 'test_check_planning.py' -v` -> 11 synthetic tests pass (missing evidence, duplicate rows, stale hash/dependency, cycle, blocked reason, premature readiness, invalid accepted headings, valid evidence and final gate). Synthetic fixtures are not project approvals or benchmark results.
- Review exact native skill loading, subagent availability, web access, and actual recovery during preflight. Markdown instructions and structural tests do not guarantee the model obeys or automatically persists for 22 iterations. No Codex/Antigravity runtime trial, official Sentinel benchmark, application code, or native subagent orchestration executed in this audit. Full design readiness requires actual independent reviews and subsequent user approval. Preserve unmodified original evaluator and do not push from future planning runs without permission.
