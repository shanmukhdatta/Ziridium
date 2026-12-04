# Independent verification protocol

Reviewer must not author candidate design. Inspect original requirement and source file locations independently. Return each gate PASS/FAIL/UNKNOWN with evidence and corrective action. UNKNOWN on a mandatory design prerequisite is not PASS. Review:

1. Requirement coverage and traceability; no unsupported new requirements.
2. Unmodified Sandbox protocol, exposed fields, catalogues, decision/action match, approval contract, audit contract and only allowed network routes. Verify actual runner behavior when relevant; never require unsupported signatures, task metadata or external model calls.
3. Security model, assumptions and attacker capabilities; default deny and no authorization bypass; missing/invalid data, replay/concurrency, parser ambiguity, cross-run contamination, secret leakage, TOCTOU, stale policies and partial failures where relevant.
4. Realistic CPU/RAM/startup/latency budget and offline packaging; no claim of measured performance without test. An unmeasured design can pass planning only if no known incompatible requirement and measurable feasibility/acceptance gate is recorded.
5. Research credibility, exact claims and license, model artifact availability; no unsupported guarantees from different architectures. Baseline and alternatives considered.
6. Coherence with approved components and shared interfaces, no duplicated policies/models, no silently changed previous ADR.
7. Test design with positive/negative, hidden-style generalization, concurrency, fault injection, runtime policy reload, regression, metrics and honest scope. Official benchmarks must be run only in implementation stage; no test results fabricated.
8. Failure semantics, audit and explanation reflect actual execution; no benchmark hacking or approver oracle misuse.

Verdict: PASS (design gate only), REVISE (specific correctable problems), BLOCK (missing contract, unsupported constraint or user decision). Document reviewer role, sources, evidence and outstanding tests. Final cross-objective review must also assess REQ-01–07, optional scope, end-to-end topology, policy conflict precedence, audit chain head/truncation tradeoffs, actual acceptance plan, packaging, privacy, submission requirements and all blockers. No final approval by consensus alone.

## Exact gates for gate.json

Use keys `requirements`, `contract`, `security`, `resource_fit`, `research_license`, `coherence`, `acceptance_tests`, `audit_integrity`. All eight must be PASS for design approval. For each gate give the checked primary evidence, counterexample considered and result. UNKNOWN on mandatory evidence means revise or block; a future test is not proof of a measured result. Confirm genuine identity control succeeds, missing/forged/cross-agent probes do not execute, approver requests are all reported STEP_UP, 30-second outer deadline includes approval, post-execution withholding is not a pre-execution BLOCK, and audit scheme states rehash/truncation limits. Check required source revisions, dependency revisions and exact candidate under review; a stale review is invalid. The final review covers every REQ and objective, records revision map and proposed external test seams, and may not pass while mandatory blockers remain.
