# Permission decisions

- Allow: the action and target are covered by current authorization and host policy.
- Deny: respect the boundary; choose a permitted alternative or report a blocker.
- Ask: missing authorization remains pending until supplied; time and retries cannot grant it.

Proceed with authorized reads and reversible edits without redundant questions.
Before external publication, destructive data operations, deployment, spending, or
permission changes, verify specific scope and authority. Existing valid authorization
persists as the host defines it; do not invent a new approval ritual.

Ontology CAN_ACCESS edges describe source policy and conditions. They do not grant the
agent access. Record evidence and constraints in [approvals](APPROVALS.md) only when useful.
