# Ziridium — design workspace

Ziridium will be an inline Zero Trust MCP security broker for the original Sentinel Sandbox. This repository is currently **DESIGN_ONLY**; no broker implementation or official benchmark result is present.

## Run the planning skill

1. Restore the local-only official inputs using [source setup](sources/README.md) and [Sandbox setup](sandbox/README.md). They are intentionally not tracked by Git.
2. Open the repository root in Codex CLI or Antigravity. Check workspace skill discovery, native subagents and web access. If automatic invocation is unavailable, explicitly point the agent at the skill file.
3. Use the one prompt in [START_PLANNING.md](START_PLANNING.md). In Codex, `$objective-to-architecture` is the explicit invocation when supported.
4. Inspect [PROGRESS.md](PROGRESS.md) and `research/`. Resume using the same prompt if interrupted. Check ledger/evidence structure with `python3 scripts/check_planning.py`.
5. Review the final plan, architecture, independent review, proposed public test seams and unresolved decisions. Authorize implementation separately.

## Where to look

| Need | Document |
|---|---|
| Project rules | [AGENTS.md](AGENTS.md) |
| Objective register | [OBJECTIVES.md](OBJECTIVES.md) |
| Official requirements and constraints | [PROBLEM_STATEMENT.md](PROBLEM_STATEMENT.md) |
| Orchestration recipe | [SKILL.md](.agents/skills/objective-to-architecture/SKILL.md) |
| Stage protocols and output templates | [references/](.agents/skills/objective-to-architecture/references/) · [templates/](.agents/skills/objective-to-architecture/templates/) |
| Current state and blockers | [PROGRESS.md](PROGRESS.md) |
| Accepted behavior and system design | [PLAN.md](PLAN.md) · [ARCHITECTURE.md](ARCHITECTURE.md) |
| Shared domain language | [GLOSSARY.md](GLOSSARY.md) |
| Research, review and decisions | [research/](research/) · [decisions/](decisions/) |
| Workflow audits | [original audit](research/WORKFLOW_AUDIT.md) · [style refactor](research/SKILL_STYLE_REFACTOR.md) |

The first three designs are user-selected seeds awaiting independent review. OBJ-04 is a candidate. See the ledger for the authentication, prompt visibility, ML feasibility, objective ordering and administrative-source blockers.

## After design approval

Inspect installed Matt Pocock skills and configured tracker; current upstream uses `to-spec`, `to-tickets`, `implement-spec` and `tdd`. Agree public test seams and blocking edges; begin with a reviewed tracer bullet. Only then run authorized bounded implementation and actual Sentinel evaluation. See [issues/](issues/).

The skill is an instruction workflow, not a deterministic scheduler. A structural validator PASS does not establish source truth, native reviewer independence or security. No local Codex/Antigravity workflow trial is claimed.
