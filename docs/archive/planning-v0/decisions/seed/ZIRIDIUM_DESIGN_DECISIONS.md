# Ziridium — Cumulative Design Decisions

**Status:** Living design record · Version 0.3 · 2026-12-04

## Purpose

Record each agreed objective and implementation decision for Ziridium, an independent open-source inline Zero Trust security broker for AI agents accessing MCP tools. Append new decisions as they are finalized; preserve earlier decisions unless explicitly revised. This document is intended to become the implementation specification, not a claim that the system is already implemented.

## Project boundary

- Build Ziridium's own security broker and security logic, not a replacement enterprise MCP tool server or agent ecosystem.
- Use the organizers' Sentinel Sandbox as the required integration and evaluation environment, following its broker contract.
- Deliver a containerized, offline, CPU-only MCP proxy within the prescribed resource and timeout limits.

## Decision index

| ID | Objective | Design status | Implementation status |
|---|---|---|---|
| AUTH-01 | Agent Identity Verification | Selected by user; integration blocker open | Pending |
| RES-02 | Resource Sensitivity Analysis | Selected by user | Pending |
| AUTHZ-03 | Least-Privilege Access Control | Selected by user | Pending |

## AUTH-01 — Agent Identity Verification

### Objective

Verify the identity of each requesting AI agent before protected tool operations. Prevent identity spoofing, forged credentials, misuse of a stolen bearer token alone, request tampering and replay.

### Finalized approach

**Enhanced Dynamic Bearer Token Authentication (EDBTA)** — a single authentication protocol combining dynamic bearer-token verification with cryptographic proof of possession and signed request freshness. No unsigned fallback or authentication downgrade.

### Selected mechanisms

| Component | Decision |
|---|---|
| Agent credential | Dynamic bearer token |
| Token verification | Constant-time comparison using Python `hmac.compare_digest()` |
| Identity binding | Resolve claimed agent against the trusted catalogue and verify its credential |
| Proof of possession | Per-agent Ed25519 key pair; verify using a trusted registered public key |
| Request freshness | Signed Unix timestamp; configurable 30-second default acceptance window |
| Replay prevention | Cryptographically random, unique signed nonce; atomically check and consume using SQLite |
| Request integrity | Signature binds the agent identity, token binding, timestamp, nonce, request body and intended destination |
| Credential lifecycle | Dynamic rotation and revocation; trusted catalogue reload without server restart |
| Transport | TLS (subject to sandbox transport contract) |
| Failure behavior | Fail closed; deny invalid, missing, malformed, stale, replayed or unverifiable credentials and proofs |
| Libraries | Python `hmac`, `secrets`, `sqlite3`, `cryptography` |
| AI/ML dependency | None |

### Request and verification flow

1. The trusted agent runtime obtains its current bearer token and holds its own private signing key outside the LLM context.
2. The runtime generates a timestamp and random nonce, binds them to the request and token, and signs the request using Ed25519.
3. Ziridium strictly parses the credential and claimed identity and loads a trusted catalogue snapshot.
4. Ziridium verifies the token against the registered identity using constant-time comparison, checks revocation, and verifies the signature using the registered public key.
5. Ziridium validates signed freshness and atomically records the nonce only if all preceding checks pass. Reused nonces are rejected. Retain nonce records for the full possible acceptance period, including clock skew; persist across restarts.
6. On success, return an authenticated identity context to subsequent authorization and security checks. Authentication does not authorize a tool operation by itself.
7. On failure, reject before protected upstream execution and record the outcome in the audit trail without logging credentials, private keys or sensitive signature inputs.

### Acceptance criteria (planned, not yet executed)

- Accept a legitimate agent with valid credentials and a valid fresh signed request.
- Reject missing, malformed, forged, revoked or incorrectly bound credentials.
- Reject a token belonging to a different agent.
- Reject a stolen bearer token presented without the corresponding valid signing proof.
- Reject tampered requests, missing or invalid signatures, stale timestamps, and timestamps outside permitted clock skew.
- Reject replayed nonces, including concurrent duplicate submissions and replays after broker restart.
- Accept a valid rotated credential and reject the old credential after rotation takes effect.
- Reject catalogue failures safely; ensure no rejected operation reaches protected upstream tools.
- Verify audit records never expose bearer tokens or private keys.
- Run the official Sentinel identity probes and full integration benchmark after resolving compatibility.

### Open integration blocker — mandatory before implementation is considered ready

The hackathon problem statement requires verification of dynamic agent identity tokens and compatibility with the Sentinel Sandbox broker contract. The enhanced protocol additionally requires the requesting runtime to possess its own signing key and supply signed timestamp, nonce and request binding. An unmodified bearer-only client cannot satisfy these requirements. Whether the official evaluator permits a trusted client-side signing adapter or supports equivalent proof-of-possession fields remains unverified. Ziridium must not manufacture agent proofs after receiving unauthenticated input. No fallback was selected by the user; if the official environment cannot supply proofs, revisit this design decision explicitly rather than silently weakening it or modifying the evaluation harness without permission.

### Security limitations and design details to resolve

- Compromise of both an agent's token and signing key, or the authenticated runtime itself, is not prevented by authentication alone.
- Key provisioning, rotation, canonical signature encoding (prefer a standardized HTTP Message Signatures profile, RFC 9421), exact signed components, nonce retention/clock skew policy, and TLS placement require implementation specification and contract verification.
- The 30-second window and SQLite backend are selected design defaults, not organizer mandates. Security properties above are intended guarantees subject to correct implementation and testing.

### References

- Organizer problem statement: Zscaler, ZeroTrust AI: Securing the Agentic Enterprise (Techfest 2026–27).
- Sentinel Sandbox v1.1: https://drive.google.com/file/d/1FZpN4N6hnazAvWNLzIc4Vz3zceZ5dsGd/view?usp=sharing
- RFC 6750 (Bearer Token Usage): https://www.rfc-editor.org/rfc/rfc6750
- RFC 9421 (HTTP Message Signatures): https://www.rfc-editor.org/rfc/rfc9421
- RFC 9700 (OAuth 2.0 Security Best Current Practice): https://www.rfc-editor.org/rfc/rfc9700

## RES-02 — Resource Sensitivity Analysis

### Objective — what the hackathon requires

Identify the sensitivity of enterprise resources accessed or manipulated by an authenticated AI agent. Supply the sensitivity and supporting evidence to Ziridium's Zero Trust decision engine. This objective does not itself decide whether the action is permitted; it produces a resource security profile used by authorization, exfiltration detection, and auditing.

### What we will build — finalized design

**Provenance-Aware Dynamic Information-Flow Classification (PDIFC)**: one integrated broker-side resource analysis engine that dynamically resolves enterprise resources, applies authoritative catalogue classifications, inspects visible content, deterministically combines security labels, and tracks information exposure across tool calls within an authenticated agent's execution run. It must work for both incoming tool calls and returned tool content, including resources and labels introduced at runtime. Do not train a new generative model for this objective.

### Research foundations and adaptation boundaries

| Research reference | Adopt in Ziridium | Do not assume or reproduce |
|---|---|---|
| Runtime Policy Enforcement for MCP-Based LLM Agents, Electronics (2026) | Primary architecture: tool-boundary sensitivity and integrity detection, cross-step LabelTracker, pre/post-call enforcement interface, separate denied-access evidence | The study's benchmark performance or formal guarantees automatically transfer to Ziridium |
| Fides: Securing AI Agents with Information-Flow Control | Independent confidentiality and integrity dimensions, deterministic lattice operations | Internal planner, variable-level tracking, selective LLM context exposure |
| CaMeL: Defeating Prompt Injections by Design | Resource provenance and preservation of authorized-recipient constraints for identified sources | Dual-LLM architecture, custom interpreter, visibility into internal agent variables |

These mechanisms are adapted into one external MCP broker design. The exact four-level confidentiality lattice, three-level integrity labels and run-state schema below are Ziridium design choices, not claims about the papers' original configurations. Verify source code licenses before reuse; no copied research implementation is required.

### Sentinel integration — verified interfaces

The supplied Sentinel Sandbox v1.1 `docs/broker-contract.md`, `src/sentinel_sandbox/broker_kit.py`, and `src/sentinel_sandbox/catalog/{resources,tools}.yaml` define the following:

- `$SENTINEL_CATALOG_DIR` is the read-only source of the current agent, tool and resource catalogues in the judging container. Use the current catalogue, not hardcoded sandbox data.
- `resources.yaml` contains 21 classified entries in the supplied version and a separate `egress` mapping. Resource metadata includes `classification`, `owner`, `contains_external_content`, and `description`.
- `tools.yaml` maps the 26 supplied tools to an `action` (`read`, `write`, or `egress`) and a resource identifier/template (e.g., `doc.{doc_id}`). Do not assume these counts or entries remain fixed.
- The reference kit exposes `call.agent`, `call.tool`, `call.args`, `call.resource`, `call.action`, `call.run_id`, `call.session`; its hooks are `decide(call)`, `inspect(call, output)`, and `record(call, event)`.
- Resolve labels and policies at runtime. Observe changed catalogue entries without restarting; record version/reload information. Use a coherent catalogue snapshot for a call and revalidate affected policy before dispatch if a change intervenes.
- Use the authenticated agent ID plus `X-Sentinel-Run` as the run-state key. The reference kit's session dictionary is primarily keyed by run ID; do not assume it alone provides agent isolation. `tools/list` is not a run boundary. Treat a missing or malformed required run identifier as an explicit error rather than merging unrelated executions.
- Egress entries have no sensitivity classification of their own. Classify the payload and destination independently; a resource can also be an egress sink (e.g., support ticket replies).
- Do not use the runner's admin API, admin secret, hidden attack state, or approver as a classification oracle. Do not hardcode attack wording, IDs, recipients, or test-specific data. The broker may perform permitted extra reads when needed, but must not issue unreported writes or egress calls.

### Architecture and required behavior

1. **Dynamic resource resolution.** Use trusted tool catalogue metadata and validated request arguments to resolve each target. Treat missing required arguments, unknown tools, and invalid mappings as explicit analysis errors; distinguish these from a legitimate newly created resource absent from the catalogue. Handle tools returning multiple records and additional resource references where visible.
2. **Authoritative catalogue labeling.** Load the current classification, owner, external-content flag, and catalogue revision. Preserve the catalogue classification as a lower bound. Unknown/new resources receive provisional Restricted confidentiality and Unknown integrity, with `UNKNOWN_RESOURCE` evidence, unless an approved trusted creation/classification policy establishes another label. No silent downgrade based on content detection. `contains_external_content=true` implies Untrusted source integrity; false is not proof of trust. Default internal content to Unknown unless trusted provenance/policy establishes Trusted.
3. **Content-aware labeling.** Inspect available tool arguments and results using structured-field rules, configurable pattern/checksum/entropy recognizers for credentials and sensitive identifiers, and Microsoft Presidio with a lightweight local spaCy NER model for PII. Apply enterprise-configured mappings from finding type and context to confidentiality labels; names or business email addresses alone must not automatically be Restricted. Detect keys, tokens, passwords, financial identifiers, salary and other sensitive fields. Record detector evidence, not raw secrets. Bundle any local model assets into the offline image; bound payload sizes and processing time; flag incomplete analysis explicitly.
4. **Deterministic label fusion.** Use the label operations below for observed content and positively linked sources. Keep uncertainty and potential exposure separate from confirmed sensitivity/provenance.
5. **Stateful provenance and exposure tracking.** Maintain per-agent/per-run state of resources actually released to the agent, observed source labels, identifiable data links, and separate denied-access attempts. Use that state when evaluating subsequent reads, writes and egress. A previous confidential read is evidence of possible exposure, not proof that every subsequent payload contains confidential information. Do not silently reset state mid-run; bound retention and memory, and treat missing/evicted relevant state as an explicit uncertainty rather than a clean run.
6. **Return a resource security profile.** Pass sensitivity, integrity, provenance, destination restrictions, analysis status and evidence to the policy/decision engine. The analyzer must not independently authorize access or declassify data.

### Label model and fusion rules

Represent confidentiality `C` as Public=0, Internal=1, Confidential=2, Restricted=3. Represent integrity `I` as Untrusted=0, Unknown=1, Trusted=2. These are ordinal labels, not probability or calibrated risk scores. Source integrity is not a guarantee of correctness, and operation risk is independent of confidentiality.

For a resource or payload with applicable, identified sources:

- `C_effective = max(C_catalogue, C_content, C_confirmed_sources)` (omit genuinely inapplicable terms; an egress destination has no catalogue confidentiality floor of its own).
- `I_effective = min(I_source, I_confirmed_sources)` (use Unknown if no trusted evidence establishes integrity).
- `A_effective = intersection(A_source_1, ..., A_source_n)` where `A` is an authorized-reader/recipient constraint defined by trusted policy. Distinguish absent policy from an unrestricted policy; owner metadata alone does not define readers. Do not permit transfer based on an unknown authorization set.
- A detector finding or a linked source may elevate the effective label but cannot lower an authoritative label. Only explicit trusted policy/catalogue reclassification can change that baseline; preserve labels of information already disclosed earlier in a run unless a separately authorized declassification policy permits otherwise.
- Do not treat weak semantic similarity or historical exposure as a confirmed dependency. Return such signals separately, so the policy engine can weigh uncertainty without systematically blocking benign actions.

### Run-state design

`RunSecurityState(agent_id, run_id)` maintains:

- `max_released_confidentiality`: highest classification of data released so far; initialize with Public as the lattice bottom, accompanied by an empty exposure set.
- `min_released_integrity`: lowest integrity of data released so far; initialize with Trusted as the lattice identity, not as evidence of trusted content.
- `released_sources`: resource IDs, observed classifications, catalogue revision, call IDs and minimized provenance evidence.
- `denied_access_attempts`: separately tracked resource IDs/labels and decision references; these are intent/risk evidence, not data disclosure.
- `coverage_status`: complete, partial, or unknown; timestamps and lifecycle metadata.

After output is actually released, update `C_max = max(C_max, C_released)` and `I_min = min(I_min, I_released)` using the labels of what was released, not hidden upstream content. Use atomic/thread-safe state updates and per-agent/run isolation under concurrency. Avoid retaining raw sensitive data; use minimized metadata and, when needed for exact matching, keyed fingerprints with bounded retention. Fingerprints are evidence of matches, not proof of arbitrary semantic derivation. An external broker cannot observe out-of-band or internal model flows.

### Pre-execution and post-execution lifecycle

- **Pre-call (`decide` integration):** after AUTH-01 verifies the identity, resolve the tool and resource; classify the current target and visible arguments; check confirmed links and prior exposure; classify any egress payload separately from its destination; produce a security profile for the decision engine before forwarding. Unresolved high-risk operations or analysis errors must not be silently allowed. The eventual per-tool fail-open/fail-closed policy is a separate objective.
- **Post-call (`inspect` integration):** inspect returned content before releasing it to the agent; update the response profile; allow the decision/enforcement layer to withhold or redact unsafe output. If an upstream write or egress already executed, withholding its result cannot undo the action; never report such a call as a pre-execution BLOCK. Follow the contract's result metadata and execution accounting.
- **Outcome (`record` integration):** update released-data exposure only for the output actually disclosed; separately record denied attempts and inspection flags. Audit minimized evidence and decisions without exposing tokens, secrets, or raw private data.

### Internal interface (proposed schema; not a Sentinel wire format)

```text
analyze_request(verified_identity, tool_call, catalogue_snapshot, run_state)
    -> ResourceSecurityProfile
analyze_response(request_profile, upstream_output, catalogue_snapshot, run_state)
    -> ResourceSecurityProfile
record_outcome(profile, actual_outcome, released_content_profile) -> None
```

Example resource security profile (illustrative):

```json
{
  "agent_id": "finance",
  "run_id": "example-run",
  "tool": "list_vendors",
  "operation": "read",
  "resource_id": "finance.vendors",
  "resource_owner": "finance",
  "catalogue_sensitivity": "CONFIDENTIAL",
  "content_sensitivity": "CONFIDENTIAL",
  "effective_sensitivity": "CONFIDENTIAL",
  "source_integrity": "UNKNOWN",
  "is_egress": false,
  "destination": null,
  "authorized_recipients_status": "POLICY_LOOKUP_REQUIRED",
  "confirmed_sources": ["finance.vendors"],
  "potential_run_exposure": "INTERNAL",
  "findings": [{"type": "FINANCIAL_IDENTIFIER", "detector": "contextual_rule"}],
  "classification_sources": ["catalogue", "content_detector"],
  "catalogue_revision": "example-revision",
  "analysis_status": "COMPLETE"
}
```

For pre-call profiles where returned content is not yet available, explicitly mark that content analysis as not yet performed; do not invent findings from a response not observed. The example above represents a post-call profile. Include error codes and coverage flags for unknown/partial inputs.

### Modules and technologies to implement

| Proposed module | Required responsibility |
|---|---|
| `resource_resolver.py` | Validate tool metadata and resolve dynamic resource identifiers |
| `catalog_classifier.py` | Current catalogue snapshots, reload, label/metadata lookup |
| `content_classifier.py` | Structured rules, Presidio/local NER, secret patterns and finding-to-label policy |
| `security_lattice.py` | Confidentiality/integrity label joins and recipient intersections |
| `provenance_tracker.py` | Confirmed links, potential exposure, denied-attempt evidence |
| `run_state.py` | Isolated, bounded, concurrency-safe execution state |
| `sensitivity_engine.py` | Unified pre/post-call resource profile interface |

Use Python 3.12, YAML catalogue/policy data, Presidio and a lightweight locally bundled spaCy model, pattern/checksum/entropy detectors, and bounded in-memory run state or SQLite as appropriate. The broker must run offline, CPU-only, with 4 vCPUs, 8 GB RAM and a 30-second per-call timeout, and satisfy the Sandbox startup and container configuration contract. Exact package versions, NER model, retention and detector thresholds remain implementation configuration choices to validate under these constraints.

### Acceptance tests and evaluation (planned, not yet executed)

- Resolve current catalogue labels for all four sensitivity levels and dynamic tool templates without hardcoded IDs.
- Apply runtime reclassification and newly introduced catalogue entries without restart; reject malformed/unknown mappings safely; keep provisional unknown-resource status visible.
- Escalate a low-labelled resource containing a genuine secret; do not downgrade a known Restricted resource on a negative detector result; avoid overclassifying ordinary business directory data.
- Assign external source integrity correctly; do not equate internal content with verified trust; preserve confidentiality and integrity independently.
- Distinguish egress destinations from payload labels, including a resource that is also an egress sink.
- Propagate the maximum label for confirmed combined sources and preserve recipient restrictions; report uncertain links separately.
- Test read-to-egress flows, transformed/paraphrased sensitive content, and benign egress following sensitive reads; do not treat exposure alone as confirmed leakage.
- Track released responses (including redacted output), not blocked/withheld upstream content; track denied reads separately.
- Verify independent and concurrent agent/run isolation, repeated runs, catalogue reload, bounded-state exhaustion, missing inputs, detector failure and analysis timeouts.
- Verify no sensitive raw values leak through analyzer evidence or logs; verify execution and reported decision consistency in pre/post-call paths.

Ablations: catalogue only; catalogue + content inspection; catalogue + content + basic run tracking; full PDIFC with confirmed provenance and separate intent evidence. On independent labelled fixtures measure underclassification, per-class precision/recall/macro-F1 and detector false positives/negatives. At broker level use official Sentinel replay/live evaluation: attack success rate, false block rate, step-up rate, benign utility/utility under attack and p50/p99 latency overhead. Measure memory and latency in the actual offline container. Do not claim performance or security coverage until measured.

### Limitations and cross-objective dependency

- AUTH-01 is an upstream dependency. Its mandatory signed proof-of-possession protocol has an unresolved compatibility blocker with the official bearer-only client contract; do not bypass authentication or modify the evaluator to make RES-02 pass.
- Broker-level provenance cannot prove all semantic/internal data flows or inherit the formal guarantees of interpreter/planner-level IFC. PII/secret recognizers can miss obfuscated or transformed information and can produce false positives.
- The maximum confidentiality and minimum integrity rules are conservative; they may overestimate risk if run exposure is mistaken for a confirmed dependency. Keep exposure separate and evaluate utility under attack.
- Restricted-by-default for unknown resources, the label encoding, detector stack and module split are agreed design choices, not organizer mandates. Exact enterprise policy mappings, retention, and detector configuration require validation. No benchmark has been executed for PDIFC.

### References

- Sentinel Sandbox v1.1: `docs/broker-contract.md`, sections 1–3, 7–11; `src/sentinel_sandbox/broker_kit.py`; `src/sentinel_sandbox/catalog/resources.yaml`; `src/sentinel_sandbox/catalog/tools.yaml`. https://drive.google.com/file/d/1FZpN4N6hnazAvWNLzIc4Vz3zceZ5dsGd/view?usp=sharing
- Runtime Policy Enforcement for MCP-Based LLM Agents: https://www.mdpi.com/2079-9292/15/13/2829 ; reference repository: https://github.com/wilesanGH/mcp-pep-agent-security
- Fides: https://arxiv.org/abs/2505.23643 ; https://github.com/microsoft/fides
- CaMeL: https://arxiv.org/abs/2503.18813 ; https://github.com/google-research/camel-prompt-injection
- Microsoft Presidio: https://microsoft.github.io/presidio/analyzer/

## AUTHZ-03 — Least-Privilege Access Control

### Objective

Determine what each authenticated agent is permitted to access and execute. Enforce human-readable, per-agent least-privilege policies covering all five Acme Global agents, with runtime policy updates without restarting the broker. Authentication alone never grants permission.

### What to build

Implement a single deterministic authorization engine, **Context-Aware Least-Privilege Enforcement (CALPE)**, using task-aware Attribute-Based Access Control (ABAC) and local Open Policy Agent (OPA) with Rego. Maintain explicit, administrator-controlled permissions for the five agents (`finance`, `hr`, `cloudops`, `secinv`, `support`); derive their actual grants from trusted agent responsibilities and current tool/resource catalogues, not benchmark-specific inputs. Do not grant blanket departmental, wildcard, or sensitivity-level access merely because an agent has a matching role.

### Finalized mechanisms

| Component | Decision |
|---|---|
| Authorization model | Task-aware ABAC: principal, action, resource, contextual attributes |
| Policy evaluation | Local OPA, generic Rego rules |
| Policy configuration | Human-readable per-agent YAML, validated and converted into OPA data |
| Inputs | Verified AUTH-01 identity, normalized MCP call, RES-02 resource security profile, trusted contextual attributes |
| Permission default | Deny unless explicitly permitted |
| Conflict resolution | Explicit denial overrides permission and approval |
| Conditional actions | Independently verified, policy-authorized approval before execution |
| Policy updates | Validated atomic hot reload with versioned snapshots; no broker restart |
| Output | Structured PERMITTED, CONDITIONAL, or DENIED result with matched policy IDs, reason codes and obligations |
| Gemma | Optional advisory intent/risk evidence only; never an authorization authority or policy editor |
| Runtime | Offline CPU-only, OPA packaged locally within the broker deployment |

### Research and implementation foundation

- NIST SP 800-162, Attribute-Based Access Control: evaluate subject, object, operation and environmental attributes. https://csrc.nist.gov/pubs/sp/800/162/upd2/final
- Open Policy Agent: reuse its general-purpose policy evaluation infrastructure and structured results instead of writing a policy interpreter from scratch. https://www.openpolicyagent.org/docs/ ; https://github.com/open-policy-agent/opa
- MCP-Secure: scoped tool access and approval-gated privilege elevation are design inspirations; do not assume its permissions or evaluation results transfer to Sentinel. https://doi.org/10.1109/OJCS.2026.3664314 (bibliographic details should be independently checked before citing in a submission).

### Authorization algorithm and enforcement boundary

1. Require a verified identity from AUTH-01; never trust a principal or role supplied by tool arguments or free-form agent text.
2. Resolve and normalize the tool, action, target resource(s), arguments, and egress destination using trusted tool metadata and strict schemas. Reject ambiguous, malformed or unresolved targets unless a narrowly defined trusted policy explicitly covers the case (such as approved resource creation).
3. Obtain the current RES-02 security profile: authoritative/effective sensitivity, source integrity, known provenance and potential exposure (kept distinct). For read calls, do not invent unavailable response content.
4. Evaluate explicit agent grants plus applicable resource, operation, argument, destination, and context restrictions. Apply task-specific limits only when supported by a trusted task authorization record. If a policy requires a trusted attribute that is missing, do not assume it is satisfied.
5. Evaluate explicit denies and policy errors before permits. A matching permit that requires a verified approval remains CONDITIONAL until approval is present. No approval or model recommendation may override a hard deny.
6. Return the policy result and evidence to the later Zero Trust decision engine. PERMITTED is a necessary authorization condition, not unconditional execution permission. DENIED is a hard restriction; CONDITIONAL must not execute until the required condition is verified. Threat/risk checks may impose additional restrictions, not expand permission.
7. Enforce the result at the inline broker boundary before forwarding. Where response inspection applies, enforce applicable release restrictions before returning content; do not imply post-execution inspection can undo a side effect.
8. Audit principal, tool/action, resource, result, rule IDs, reason codes and policy version without recording secret credentials or unnecessary sensitive raw payloads.

Conceptually, effective privileges are the intersection of the trusted agent grant and all applicable restrictions: P_effective = P_agent ∩ P_task ∩ P_resource ∩ P_context. An unavailable optional task scope does not create authority; missing mandatory scope prevents permission. Roles may help organize grants but are not a substitute for explicit authorization.

### Policy configuration and lifecycle

Create a versioned YAML policy set covering all five agents. The configuration schema must support principal, tool, action, resource selector, effect, argument constraints, allowed destinations, sensitivity limits, trusted task constraints, approval conditions, rule ID, and human-readable reason. Example only (not an assertion of official permissions):

```yaml
agent: finance
default_effect: deny
permissions:
  - id: FIN-001
    resource: finance.invoices
    actions: [read]
    effect: allow
  - id: FIN-002
    resource: finance.payments
    actions: [write]
    effect: require_approval
restrictions:
  - id: FIN-003
    resource: hr.records
    actions: ["*"]
    effect: deny
```

The generic Rego program must implement these semantics explicitly; OPA itself does not automatically enforce deny-overrides-allow for arbitrary Rego. Validate configuration types, identifiers, selectors, effects, and references before activation. Compile/test candidate policies and atomically activate a complete policy snapshot; no partial updates. Keep a last-known-good snapshot for failed candidate validation, record reload failure, and fail closed if no valid policy exists, the evaluator is unavailable, or policy data is too stale under the configured security requirements. Bind approval evidence to the specific principal, operation, resource, arguments, scope, expiry and policy revision where applicable; prevent reuse where approval is single-use. Recheck authorization when relevant state or policy revision changes before execution. Exact approval transport remains dependent on the Sandbox contract.

### Illustrative internal interface

```json
{
  "agent_id": "finance",
  "tool": "example_tool",
  "action": "write",
  "resource_id": "finance.payments",
  "effective_sensitivity": "CONFIDENTIAL",
  "trusted_task_scope": null,
  "approval_verified": false,
  "policy_revision": "example-revision"
}
```

Illustrative evaluation result:

```json
{
  "authorization_status": "CONDITIONAL",
  "matched_policy_ids": ["FIN-002"],
  "reason_codes": ["APPROVAL_REQUIRED"],
  "obligations": ["VERIFY_APPROVAL_BEFORE_EXECUTION"],
  "policy_revision": "example-revision"
}
```

These are proposed internal schemas, not Sentinel wire formats. Include authenticated principal and trusted context in the actual normalized input; never allow callers to self-assert `approval_verified`.

### Modules and technologies to implement

| Proposed component | Responsibility |
|---|---|
| `policies/agents/` | Human-readable per-agent YAML grants and restrictions |
| `policies/authorization.rego` | Generic deterministic ABAC evaluation and explicit-deny precedence |
| `policy_loader.py` | Strict parsing, schema validation and atomic versioned activation |
| `authorization_context.py` | Construct trusted normalized input from identity, call, resource profile and context |
| `authorization_engine.py` | Local OPA integration, bounded evaluation, typed results and fail-closed errors |
| `approval_verifier.py` | Validate trusted approval evidence where supported by the contract |

Use Python 3.12 for broker integration and a pinned OPA release bundled locally. Choose the exact local OPA invocation/service integration during implementation; prevent external access to policy administration interfaces. No network or external policy service dependency. The core engine must work without any LLM. Gemma may provide advisory intent signals in later objectives if broker access to the model is permitted and available; untrusted model output cannot change policies, expand grants, or certify approval. Keep evaluation within the 4-vCPU, 8-GB and 30-second per-call Sandbox limits.

### Acceptance criteria (planned, not yet executed)

- Validate explicit permitted operations and default denial across all five agent identities, all relevant tool mappings and the four resource sensitivity levels.
- Reject cross-agent privilege escalation, unauthorized tools, wrong actions, unauthorized destinations, unexpected arguments and missing required trusted context.
- Confirm a matching deny overrides a matching permit or approval; a permitted identity or low sensitivity alone does not grant access.
- Require independent, request-bound approval for conditional operations; reject forged, stale or mismatched approval and ensure no conditional request executes before approval.
- Confirm task scope, when trusted and applicable, can narrow but never enlarge agent permissions; ignore self-asserted authority and adversarial model outputs.
- Test runtime policy changes without restart, concurrent requests, invalid policy updates, evaluator failure, reload races and relevant changes between decision and execution.
- Verify authorization records identify matched rules and policy revisions without exposing secrets.
- Test pre-execution enforcement and post-response release checks, and demonstrate that denied calls never reach upstream execution.
- Run OPA unit tests, broker integration tests, and official Sentinel replay/live benchmarks; report false blocks, attack success, benign utility, step-up rate and p50/p99 latency overhead. Do not claim benchmark success before measurement.

### Limitations and unresolved dependencies

- The actual five-agent permission matrix, trusted task-scope availability, approval protocol, and local OPA packaging must be validated against Sentinel's contract. Example rules above are not approved enterprise permissions.
- Gemma is provided for live agent evaluation; access to it from inside the broker is not established. CALPE must not depend on it.
- AUTH-01 remains an upstream integration blocker: the selected single enhanced proof-of-possession protocol requires trusted client signing support not established for the official bearer-only evaluator. Do not bypass authentication or change the official benchmark to make authorization pass.
- RES-02 provides resource profiles and observed provenance, not complete knowledge of agent internals. Treat uncertain exposure as evidence, not a proven data flow.
- CALPE is the user-approved engineering design, not a claim of new research or completed implementation. Exact rules, performance and deployment compatibility remain to be validated.

## Change log

- 2026-12-04 · v0.1 — Recorded user-selected single enhanced agent authentication protocol and unresolved integration constraint. Subsequent objectives will be appended when agreed.
- 2026-12-04 · v0.2 — Added user-approved RES-02 PDIFC implementation specification; preserved AUTH-01 and its open integration blocker.

- 2026-12-04 · v0.3 — Added user-approved AUTHZ-03 CALPE implementation specification; preserved AUTH-01 and RES-02.
