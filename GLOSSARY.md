# Ziridium — domain glossary

- **Agent** — requesting autonomous AI runtime, identified by a verified principal rather than its self-description.
- **Broker** — inline MCP enforcement boundary between the agent and enterprise tools.
- **Tool call** — requested tool, arguments and associated verified call context; distinct from the effect that actually executes.
- **Resource** — enterprise data or object acted on by a tool; an egress destination is a sink, not inherently a confidentiality label.
- **Confidentiality** — sensitivity classification of data; independent from source integrity.
- **Source integrity** — confidence in the provenance/trust of content, not its confidentiality or truth guarantee.
- **Exposure** — observed release of information to an agent in a run; not proof that a later payload derives from it.
- **Authentication** — verification of the requesting principal and credential; does not confer permission.
- **Potential exposure** — evidence of previously released information that may influence a later action; distinct from a confirmed source link.
- **Actual effect** — observable upstream operation or change; a proposed or reported decision is not proof of the effect.
- **Authorization** — permission under trusted policy; separate from authentication and final risk-based decision.
- **Step-up** — policy-permitted request for independent approval before execution, recorded as STEP_UP.
- **Decision** — reported enforcement outcome (`ALLOW`, `MONITOR`, `STEP_UP`, `BLOCK`); must agree with actual execution and approval.
- **Run** — task-scoped execution context; opaque identifier does not reveal task intent or attack state.
- **Scored boundary** — interface of the unmodified evaluator; optional demo integrations do not change it.
- **Design approval** — independent review of planned behavior; neither implementation completion nor benchmark success.
