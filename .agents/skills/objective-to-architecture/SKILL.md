---
name: objective-to-architecture
description: Research and integrate project objectives into a verified architecture and implementation plan. Use when asked to plan, research, review or resume the objective-by-objective design loop; not for coding features.
---

# Objective to architecture

**Goal:** finish one coherent, evidence-backed design that an implementer can build from, with all required objectives reviewed or explicitly blocked. Work the dependency frontier, not a checklist of independent architectures. Only the orchestrator publishes canonical state. No application code in this phase.

## 1. Preflight

Read `AGENTS.md`, `OBJECTIVES.md`, `PROGRESS.md`, `PROBLEM_STATEMENT.md`, `PLAN.md`, `ARCHITECTURE.md` and `GLOSSARY.md` if present. Follow [execution protocol](references/execution-protocol.md) for source restoration, capabilities, dependency frontier, recovery, decision authority and budgets. Inspect actual required source files and record exact version/locations. Use fresh native subagents if supported. Verify actual web access; do not substitute memory for source research.

**Done when:** `research/PREFLIGHT.md` records verified sources, contract constraints, boundary/threat skeleton, capabilities and blockers, and the existing ledger passes the structural validator (if supplied by the project). If mandatory sources are missing, mark the affected work blocked; continue only genuinely independent work. No claim of independent review if native separation is unavailable.

## 2. Select one eligible objective

Read its registry row, existing seed (if any), relevant approved ADRs/interfaces and open blockers. Use dependency rules in the execution protocol; prefer ascending objective ID among eligible work. Write an objective-specific requirements brief with exact source anchors, visible inputs, expected outputs, hard dependencies, affected shared seams, negative cases and user-reserved decisions. Record a unique attempt before dispatch. An objective already approved against current evidence is not eligible.

**Done when:** the requirements brief identifies each mandatory obligation and its testable acceptance condition, or explicitly records the missing fact. No unsupported requirement is silently assumed.

## 3. Research independently

Follow [research protocol](references/research-protocol.md). Assign 1 researcher for a straightforward objective, 2 for moderate design tradeoffs, 2–3 for critical security or complex ML objectives. Use independent fresh contexts, distinct questions and pointers to the same requirements. Do not feed one researcher's recommendation to another. Each returns one report; parallelize research when supported. Orchestrator verifies pivotal claims against original sources and compares simple baseline, candidate and rejected alternatives.

**Done when:** required reports exist, pivotal claims have verified evidence, alternatives have explicit feasibility/license/security comparisons, and every missing fact is a test obligation or blocker. Do not choose a model just because it is newer or a paper reports high accuracy.

## 4. Integrate the design

Dispatch a fresh architecture agent with pointers to the requirements, research reports, current plan/architecture, glossary and relevant ADRs. Follow [architecture protocol](references/architecture-protocol.md). Main agent synthesizes exactly one recommended design with shared interfaces, policy/failure semantics, resource budget, externally observable acceptance tests and explicit limits. Resolve routine tradeoffs; reserve material user decisions for a decision-ready brief. Record the candidate and architecture delta before review. Prefer reuse and a narrow high-level test seam over speculative modules.

**Done when:** a concrete proposal and delta exist; every affected interface has an owner and contract, upstream/downstream effects and dependency revisions are named, and changes to earlier designs are explicit. No unapproved candidate appears as accepted architecture.

## 5. Independently verify

Dispatch a fresh reviewer who did not author the candidate. Follow [verification protocol](references/verification-protocol.md). Supply pointers to the exact candidate/delta and source evidence, not a request for endorsement. Reviewer independently checks the primary sources, security, contract, failure semantics, license and acceptance tests. Record PASS, REVISE or BLOCK with evidence for every gate. A PASS is a design judgment, never a benchmark claim. Changed candidate or dependency revisions require new review.

**Done when:** the review names the exact attempt and verdict, all mandatory gates are evidenced PASS for approval, or concrete defects/blockers have been recorded. Revise at most twice after first proposal per cycle. No override of failed gates.

## 6. Checkpoint and continue

Follow [documentation schema](references/documentation-schema.md) and execution protocol. Save every attempt, including rejected work. For a PASS, publish reviewed plan section, architecture delta, decision record, gate manifest and glossary changes as applicable; update progress last. For a block, record evidence, owner, next action and dependencies; do not publish an approved design. Validate checkpoint, recover partial writes before resuming, and reopen downstream approvals whose dependency revision changed. Continue with another eligible objective while budget permits. Report real progress from repository state, not conversation memory.

**Done when:** ledger, reports and canonical documents agree and validation passes; or an accurate incomplete checkpoint exists. Never count a partial write as completion.

## 7. Final review and stop

When no objective is eligible, use the verification protocol for a fresh whole-system review and the documentation schema for the final evidence record. Resolve correctable cross-objective defects in at most one global repair pass; report remaining blockers. The full goal is covered only when all required objectives and submission requirements are mapped to verified design evidence and tests, every hard dependency is resolved, and final review passes. If tools/budget end, preserve a resumable checkpoint instead of simulating completion.

Return counts, approved decisions, remaining blockers, source/contract limitations, proposed test seams and next action. Use the overall status rules in the execution protocol. Stop before application implementation. The user must approve the consolidated design and test seams before the implementation phase (inspect installed downstream skills and use `to-spec` / `to-tickets` or their available equivalents). This is a portable instruction workflow, not a deterministic scheduler or guarantee of uninterrupted execution.
