# Independent verification

Use a fresh reviewer who did not author the candidate. Provide exact candidate and delta pointers, dependencies, official source anchors and the [review template](../templates/review.md). Independently inspect primary sources; challenge the proposal with concrete counterexamples. Do not accept model agreement as evidence.

## Mandatory gates

Record PASS / FAIL / UNKNOWN for each key below. Each needs checked primary evidence, counterexample, result and any corrective action.

| Gate key | Check |
|---|---|
| requirements | Every objective obligation is traced to official sources, with mandatory vs inferred vs optional scope separated. |
| contract | Unmodified wire interface, available fields, tool/catalogue mappings, identity control/probes, network routes, approvals, audit and execution metadata. No unsupported headers, task context or remote model dependencies. |
| security | Threat assumptions, deterministic authority, least privilege, parser ambiguity, missing inputs, replay, concurrency, cross-run leakage, TOCTOU, stale policies, failures and secret handling. |
| resource_fit | Offline packaging, CPU/RAM/startup and total deadline; no known incompatibility. Missing measurements become explicit acceptance tests, not fabricated results. |
| research_license | Primary evidence, actual method/limits, baseline, exact code and weight license, artifact availability and applicability. |
| coherence | Shared interface ownership and revisions, policy precedence, no duplicated mechanisms or silently changed user choices, affected prior reviews. |
| acceptance_tests | Observable positive/negative cases, independent expected results, utility, fault injection, regression, reload and metrics. |
| audit_integrity | Actual execution and explanation agree; no evaluation gaming or oracle misuse; audit scheme states modification, rehash and truncation limits. |

For Ziridium, check the genuine identity control succeeds and missing/forged/cross-agent probes never execute; every approver call is reported STEP_UP; approval shares the 30-second outer deadline; post-execution withholding is not pre-execution BLOCK. Use actual source versions, not hardcoded public attacks.

PASS requires all eight gates supported for this exact candidate and dependency revisions. REVISE specifies correctable defects. BLOCK states the missing evidence, contract capability or reserved decision. UNKNOWN on a mandatory design prerequisite cannot pass. A planned experiment can establish a test obligation but never counts as measured performance.

## Whole-system review

When the frontier ends, dispatch a fresh reviewer using [final review template](../templates/final-review.md). Check every objective and REQ-01–07, submission obligations, end-to-end data/control flow, actual scored contract, trust boundaries, shared schema revisions, decision/approval/audit consistency, failure modes, aggregate resource budget, packaging, privacy/licenses, test seams and evaluation integrity. Recompute dependency validity. Reopen affected work; one bounded global repair pass. Final PASS requires no mandatory blockers and a current verified revision map.

**Done:** review evidence identifies the exact reviewed versions, verdict, residual risks, unexecuted tests and remaining decisions. Independent design review is not implementation or benchmark approval.
