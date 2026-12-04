# Ziridium — planning starter

This is a planning-only repository starter with an objective orchestration skill, source restoration instructions and prior design seeds. No broker code is implemented. It can be merged into your existing repository without overwriting existing files blindly. Keep official materials local where redistribution is not established.

## Start

1. Clone this repository. Restore the local-only source snapshots and original sandbox from the planning starter ZIP, or obtain the official files using `sources/README.md` and `sandbox/README.md`. Include hidden `.agents/` files. Do not alter the sandbox for scoring. The official originals are intentionally excluded from Git; preflight must stop or flag missing sources.
2. Open the project directory in Codex CLI or Antigravity. Confirm the platform detects the workspace skill; inspect its available subagent and web tools. Skill discovery/invocation can differ by version. If automatic discovery fails, explicitly instruct the agent to read `.agents/skills/objective-to-architecture/SKILL.md` and references. No separate agent application is required.
3. Give the single prompt in `START_PLANNING.md`. For Codex, `$objective-to-architecture` is the explicit invocation when available. For Antigravity, use the skill name or file reference. Do not request implementation at the same time.
4. Review `PROGRESS.md` and `research/` as it runs. Run `python3 scripts/check_planning.py` to check ledger/evidence structure (not semantic correctness). Read `research/WORKFLOW_AUDIT.md` for the static workflow audit. If interrupted, use the same prompt with “resume from the last valid checkpoint.” It will attempt remaining objectives while tools and run budget permit; it is not a deterministic scheduler or background service.
5. Read final plan, architecture, ADRs, final review and blockers. Only approve implementation when required blockers are resolved. Use installed Matt Pocock skills after separate approval; current upstream uses `to-spec`, `to-tickets`, `implement-spec` and `tdd`, but inspect your installed version. Confirm test seams and ticket breakdown before implementation.

## Documents

`AGENTS.md`: project instructions. `PROBLEM_STATEMENT.md`: official requirements index and source links. `OBJECTIVES.md`: 22 team objectives. `PLAN.md` and `ARCHITECTURE.md`: canonical design targets. `PROGRESS.md`: resumable status. `GLOSSARY.md`: shared domain vocabulary. `research/`: preflight, per-attempt research and verification reports. `scripts/check_planning.py`: structural checkpoint validator. `decisions/`: ADRs and read-only prior seeds. `issues/`: future vertical slices. `src/` and `tests/`: intentionally empty placeholders. `sources/`: original statement and Sandbox document snapshots. `sandbox/`: unmodified local evaluation environment. `.agents/skills/`: reusable orchestration skill.

## Important review blockers

The single enhanced authentication design (OBJ-01) requires proof the official bearer-only runner does not supply; the detailed problem statement explicitly states unmodified evaluation. No unsigned fallback was approved; do not silently change it. Resolve or block. Direct user prompts are not visible at the scored MCP boundary; Gemma on the runner is not broker-accessible by default. First three prior decisions are user-selected but require new independent review. OBJ-04 is only a proposal. OBJ-16–22 ordering is reconstructed and must be checked if the exact prior list is available. The official PDF and detailed bundled statement differ in competition format; confirm with the official portal. No official benchmark, native subagent orchestration or local platform skill installation has been tested by this starter.
