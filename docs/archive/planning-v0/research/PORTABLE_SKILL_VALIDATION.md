# Portable skill v3 — repair and regression report

## Input and scope

Based on the supplied Antigravity pilot report for commit `c53f2c35fd7c1a912702df74645880d6c16a1d1d`. The report describes 12 genuine native subagent dispatches, successful frontier progression and reviewer challenges; it identifies six structural defects and portability failures. The prior native-agent logs were not independently inspected. The original PDF and Sentinel archive are available locally and their SHA-256 values matched the documented hashes in this repair session. This is a tooling/workflow repair, not application code, a native-agent rerun, or objective approval.

| Reproduced pilot issue | Repair | Regression coverage |
|---|---|---|
| Preflight changed after approval | Bind preflight, registry, config and configured review inputs by exact file hashes and review evidence map | stale preflight, stale project input |
| Accepted section body changed | Per-objective section digests in manifest AND reviewer report; section parser ignores fenced examples and separator newlines | changed plan, changed architecture, independent section append, fenced heading |
| BLOCKED with no attempt/evidence | Reserved attempt with requirements, blocker report, block manifest with matching ledger reason/owner/action, hashes | missing attempt, missing artifact, valid block, attempt count mismatch |
| Reviewer/manifest contradiction or self-review | Structured verdict, gate map, reviewer/author refs, proposal/ADR/section/evidence hashes and dependency map cross-checked | contradictory verdict even rehashed, same author/reviewer, contradictory gate map |
| Prose-only journal | Executable overlay validation, journal, advisory lock, atomic per-file replacement, ledger last, recovery/rollback/conflict checks | valid publication, invalid stage, crash rollback, real process exit, last-write completion, external edit preserved, new attempt rollback, immutable historical evidence |
| Terminal blockers without final review | Both terminal states require current final review and manifest; coverage, revisions, blockers and exact terminal ledger bound | missing blocked final review, valid blocked final, valid ready, changed terminal ledger |
| Fixed project assumptions | Dynamic registry IDs/count, configuration and project-defined domain gates/requirements, initializer, self-contained bundled scripts; Sentinel details moved to domain profile | 1, 3 noncontiguous, 27 objective synthetic projects; custom privacy gate; no domain gate; reinitialize preserves |

## Results

Executed `python3 -m unittest discover -s scripts -p 'test_check_planning.py' -v` in the local repair directory: **40/40 PASS**. This includes synthetic positive and negative controls and a subprocess terminated using `os._exit(71)` after a live file replacement. Checked all skill Markdown file pointers and template JSON syntax; no broken links. Scanned reusable instructions and scripts for Ziridium/Sentinel names, REQ-01–07 and old fixed range: none. Ran the validator on a local saved Ziridium document snapshot with a test idea and new config/profile: **0/22 approved, PASS**; this was a snapshot migration test, not the full remote repository checkout. The remote branch has no accepted objectives to migrate. No original source files or prior decision seeds changed.

## Operational decisions and limits

- Conservatively hash whole preflight/config/registry/review-input files; a change requires re-review of affected approvals, even if harmless. Exact objective-section hashes allow unrelated objective additions. Shared non-objective architecture edits and completeness of declared dependencies still require semantic review.
- Use a standardized schema v2 rather than auto-upgrade v1 approvals. Existing v1 evidence must be preserved and re-reviewed. The current repository's ledger starts at zero independently approved objectives.
- Recovery is journaled per-file publication, not a database transaction. Cooperating writers are serialized; external concurrent edits stop recovery. No claim of malicious-writer resistance, hard power-loss durability on all filesystems, or Windows runtime testing. A source change already made outside the helper may require manual reconciliation.
- Native Codex/Antigravity execution of this new schema has not been rerun here; no native launcher is exposed. No full 22-objective or Sentinel benchmark run. Actual agent identity/semantic approval cannot be established by strings or hashes. Perform a short native regression pilot before unattended runs.
- Project-specific blockers remain, especially the user-selected signed-only authentication incompatibility. Nothing in this refactor overrides user choices, selects a license or claims broker readiness.
