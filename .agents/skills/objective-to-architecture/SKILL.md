---
name: objective-to-architecture
description: Convert a source-grounded project problem statement and numbered objectives into a reviewed, coherent implementation plan using independent research, architecture integration, verification and persistent checkpoints. Use for objective-by-objective planning, not application implementation.
---

# Objective to architecture

## Mission

Run the repeatable research-to-design loop for every objective in a repository. The main agent orchestrates; subagents investigate and challenge. Research can be parallel; canonical integration is sequential. The objective registry, plan, architecture and progress are repository state, not conversational memory. Read project `AGENTS.md` and source documents first. For Ziridium, the unmodified official Sentinel contract is mandatory. The skill must not write application code or launch implementation.

## Inputs and preflight

1. Locate project root and verify `PROBLEM_STATEMENT.md`, `OBJECTIVES.md`, `PLAN.md`, `ARCHITECTURE.md`, `PROGRESS.md`; locate source originals and references. Check status vocabulary, IDs, existing ADRs and conflicts. Do not invent missing source content. For Ziridium read original PDF, detailed statement, broker/audit contracts, metrics, runner interface, relevant catalogues. Do not query admin or hidden evaluations. Source discrepancies -> blocker.
2. Inspect actual available subagent tools and web access; use native subagents only if supported. Do not pretend to spawn one. If absent, do separate explicit research passes, mark independence gate unmet; do not claim fully independently approved results. If web unavailable, record which claims could not be verified and block affected research. Do not silently substitute memories or snippets for papers.
3. Identify mandatory constraints, threat model skeleton, boundary interfaces, dependency links and cross-cutting blockers before research. Review existing seed decisions without treating them as final or discarding user choices. Work in objective ID order for integration unless a prerequisite requires earlier design; resolve cycles with provisional interfaces and later validation. Preserve order and record deviations. Do not wait on a blocked objective if independent work is available.
4. Read `references/research-protocol.md`, `references/architecture-protocol.md`, `references/verification-protocol.md`, and `references/documentation-schema.md`. Use templates under `templates/`.

## Main loop (one objective at a time)

```
preflight()
while eligible objectives remain and execution budget permits:
    recover/checkpoint state
    select next PENDING/PENDING_REVIEW/NEEDS_REVIEW objective
    mark IN_PROGRESS and record attempt
    requirements = extract official requirement + actual interface + dependencies
    choose 1–3 independent research workstreams by complexity
    launch native researchers in parallel where possible; collect reports
    verify citations, licensing, constraints and candidate comparison
    synthesize one recommended design with alternatives and uncertainty
    request architecture agent to propose an incremental integration delta
    request independent reviewer to challenge requirements, security, fit, tests
    if rejected: revise within budget (2 revisions after first proposal)
    if material blocker unresolved: persist BLOCKED, evidence, next action
    else if all gates pass: persist ADR + plan + architecture + review; APPROVED
    verify canonical files agree; checkpoint after each objective
    continue independent objectives without waiting on blockers
final independent whole-system review()
```

### 1. Requirements analysis

Write objective ID, exact task, official source location, required inputs/outputs, trust boundaries, data visibility, constraints, success and failure criteria. Separate mandatory scope, existing user decisions, inferred design needs and optional enhancements. Identify what previous objectives expose and what later objectives need. Research actual Sandbox contract, not imagined features. No need for extra ML if deterministic engineering suffices.

### 2. Research

Simple established engineering: one researcher. Medium: one or two. Hard/security-critical (injection, exfiltration, trust, cryptography, novel models): two or three independent angles. Provide each a concise isolated brief and source constraints, not another researcher's preferred answer. Compare standards, original papers, open-source code/models and established baselines. Verify paper title/date/venue/section, actual method, assumptions and limits; model/license/version; source code interface; empirical results and dataset context. Record source links, access dates, repo paths, citations and evidence. Only use public sources and authorized data. No fake papers or claims. If implementation feasibility needs an experiment, specify it as a test unless actually run and logged. Do not run arbitrary retrieved code. Use current sources when relevant, but prefer stable mature solutions when better suited.

### 3. Synthesis and architecture

Main agent chooses one coherent candidate, not a stack of every paper. Compare at least one simple baseline and plausible alternatives; justify selection against compatibility, security, latency, resource budget, maintenance, licenses and testability. Explicitly state which portions of each source can be adapted to the broker boundary and which cannot. Architecture subagent returns incremental change to component ownership, interfaces, lifecycle, data flow, trust boundaries, state, failure path and tests. It must consider all accepted designs and highlight conflicts, overlap and new dependencies. No concurrent edits of canonical files. Avoid separate services/models unless justified.

### 4. Independent verification

Spawn a reviewer not responsible for proposing the solution; supply official sources, candidate, architecture delta and objective criteria. Review actual citations and contract, test negative cases, identify attack surfaces and failure paths. Return PASS, REVISE or BLOCK with evidence, not mere agreement. A material mismatch blocks approval. Main agent must assess review and may request revision, but may not override failed mandatory gates without resolving evidence. User-selected designs that conflict with mandatory contract must be reopened explicitly; recommend options and record unresolved human decisions. No silent downgrade, assumption that missing features are supported, or modification of evaluator.

### 5. Persist and continue

Orchestrator alone updates canonical docs. Stage all changes in memory/temp files or working tree, validate, replace with recoverable checkpoint; atomic file replacements are not a cross-file transaction, so update progress last and reconcile on recovery. Save independent reports even on failure; unique paths prevent write conflicts. Record ADR status, cited evidence, rejected options, exact intended build, acceptance tests, assumptions and limitations. Add versioned architecture delta. Update `PROGRESS.md` only after confirming all outputs exist. Use max three attempts per objective. Block and continue independent objectives if unresolved. Never edit prior ADR without supersession. If context/time/tool budget ends, leave accurate checkpoint and explicitly report incomplete, resume later; do not imply background work.

## Final system verification and stopping rule

When no eligible objectives remain, commission independent whole-system review of requirement coverage, trust boundaries, schemas and policy precedence, lifecycle, runtime integration, model budget, failure modes, audit evidence, tests, licenses, unresolved dependencies and benchmark integrity. Reopen affected objectives on defects; do not endless-loop (one global repair pass, then report remaining issues). All 22 objective IDs must have ADR or explicit blocker and traceability. Set `DESIGN_READY_FOR_USER_REVIEW` only if all mandatory objectives approved and no required blockers; otherwise `DESIGN_COMPLETE_WITH_BLOCKERS` if all researched or blocked, or `DESIGN_INCOMPLETE` if pending work exists. User must explicitly approve before implementation. Report counts, sources checked, unresolved blockers, provisional decisions and next action.

## Handoff (not part of this skill's execution)

After user approves design: inspect installed Matt Pocock skills rather than assume exact names, use PRD and vertical-slice issue workflow, create dependency graph, human-review one end-to-end tracer bullet, then run bounded Ralph/AFK TDD if separately authorized. Implement one eligible vertical slice at a time or truly independent slices in isolated worktrees; run unit, integration, regression and security tests, inspect actual outcomes, independently review, commit only on pass. No test deletion, security weakening, false completion, or automatic push. Use official replay, live, audit and Bronze proofs after integration. The skill is an instruction workflow, not an external scheduler or guarantee of uninterrupted autonomy.
