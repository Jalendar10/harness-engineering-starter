# Ontology record contract

Use Markdown tables or records; JSON/YAML is optional. Preserve these semantics.

## Entities

Required: ID, type, name, meaning/purpose, canonical source locator, trust status,
evidence/reference, last-checked revision/date, and known uncertainty.
IDs are stable lowercase namespaced identifiers (for example `component.orders`).
Renames preserve identity; a new concept gets a new ID. Do not recycle retired IDs.

Types: Concept, Component, API, Operation, DataEntity, Dependency, Role, Resource,
Policy, Requirement, Test, Decision, Team, Event, Workflow, Evidence, Claim,
Infrastructure, OperationalSignal. Add a type only with its meaning and allowed uses.

## Relationships

Required: ID, source entity ID, predicate, target entity ID, source evidence, trust
status, and last-checked revision/date. Both endpoints must exist. An import alone
may establish a dependency but not runtime data access or authorization.

| Predicate | Source types | Target types |
| --- | --- | --- |
| DEPENDS_ON | Component, API, Workflow, Infrastructure | Component, Dependency, Infrastructure, API |
| EXPOSES | API, Component | Operation |
| IMPLEMENTS | Component, Operation, Workflow | Requirement |
| VERIFIES | Test | Requirement, Claim |
| READS | Component, Operation | DataEntity |
| WRITES | Component, Operation | DataEntity |
| CAN_ACCESS | Role | Resource, API, DataEntity |
| CONSTRAINS | Policy | Operation, Component, Workflow |
| TRIGGERS | Event | Workflow |
| JUSTIFIES | Decision | Component, Infrastructure, Policy |
| OWNED_BY | Component, API, DataEntity, Policy, Workflow | Team |
| SUPPORTS | Evidence | Claim, Requirement |

CAN_ACCESS records an observed policy; it does not authorize the agent. Preserve
tenant, role, environment, and conditions; do not flatten conditional access to a grant.

## Trust and validation

Use `observed` for directly inspected source facts, `verified` for a specific claim
checked against current evidence at its required boundary, and `inferred` for hypotheses.
Use `reviewed` for an identified owner's reviewed meaning, `stale` after relevant change,
and `unknown` where evidence is absent. Record reviewer and scope for reviewed facts.
These are evidence states, not numerical probabilities. Passing a syntax check or an
agent's confidence does not certify business meaning or prove runtime behavior.
Conflicting sources remain explicit until resolved by their legitimate owner.

A `verified` record must identify the check, observed result, artifact/revision, and
scope. It is not blanket certification. `stale` means outdated knowledge whose support
may no longer hold. Do not promote observed or inferred business meaning to reviewed
without the identified owner. Confidence is qualitative evidence status; numerical
probabilities require a defined measurement and must not be invented.
