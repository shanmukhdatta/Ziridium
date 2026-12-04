# Ziridium — implementation preparation

Read [ZIRIDIUM_DESIGN_DECISIONS.md](ZIRIDIUM_DESIGN_DECISIONS.md) (approved v1.0, 22 objectives) and [THREAT_MODEL.md](THREAT_MODEL.md). The original organizer requirements and unmodified Sentinel Sandbox contract take precedence over summaries; restore local originals per sources/README.md and sandbox/README.md. Historical planning files are archived, not current instructions. The existing glossary and idea are starting inputs to reconcile against v1.0.

## Phase boundary

Current mode: **SETUP_ONLY**. Load the vendored official Matt Pocock skills; run setup interactively, then grill-with-docs (or grill-me) using the approved design. Ask only unresolved implementation questions; do not reopen approved decisions without a documented conflict and user approval. Do not implement broker code, generate tickets prematurely, run autonomous implementation, modify the evaluator, access secrets or deploy without explicit user instruction.

When implementation is authorized, use to-spec → to-tickets → triage → implement/implement-spec and TDD on an integration branch. Each vertical slice needs observable acceptance tests, security invariants, honest decision reporting and required regression checks before commit. Never claim passing tests without execution. No direct main commits, force pushes or merging without review. Keep original local archives, credentials, evaluator-only state and secrets out of version control.

## Skill source

Official Matt Pocock skills, pinned at 72188b29f453b07d5759c56e303e1542cb1cea92. Editable copies and MIT license are under .agents/skills/. Run setup-matt-pocock-skills once to choose tracker, triage labels and domain-doc layout; do not duplicate skills via a plugin. The setup skill will add the Agent skills configuration after your choices.
