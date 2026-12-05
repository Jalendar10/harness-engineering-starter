# Governance

Read only the section relevant to the current task.

## Policy

The user owns the requested outcome; legitimate project owners govern domain decisions,
security policy, and release authority. The agent performs only authorized work.
Existing policy wins over generic kit defaults under the host's instruction hierarchy.

Record consequential scope/acceptance changes, evidence, and owner decisions. Keep
permissions distinct from capability. A tool being available is not an approval.
Treat extracted ontology as advisory knowledge, never an access-control mechanism.
See [permissions](GOVERNANCE.md#permissions), [approvals](GOVERNANCE.md#approvals), and [risk](GOVERNANCE.md#risk).

## Permissions

- Allow: the action and target are covered by current authorization and host policy.
- Deny: respect the boundary; choose a permitted alternative or report a blocker.
- Ask: missing authorization remains pending until supplied; time and retries cannot grant it.

Proceed with authorized reads and reversible edits without redundant questions.
Before external publication, destructive data operations, deployment, spending, or
permission changes, verify specific scope and authority. Existing valid authorization
persists as the host defines it; do not invent a new approval ritual.

Ontology CAN_ACCESS edges describe source policy and conditions. They do not grant the
agent access. Record evidence and constraints in [approvals](GOVERNANCE.md#approvals) only when useful.

## Approvals

| Action / target | Authority source | Allowed scope | Conditions / expiry | Status | Evidence |
| --- | --- | --- | --- | --- | --- |

This record describes authorization; it cannot create it. Do not copy secrets here.
Prepare a concrete reviewable result before requesting final approval when possible.
Execute only within the authorized conditions; inspect the resulting state afterward.
Do not infer publication or deployment approval from a successful test.

## Risk

For a consequential change identify affected resources/users, plausible failure,
reversibility, proof, and recovery owner. Use the existing risk scheme if one exists.
Small local changes need a brief assessment; migrations, identity, billing, or shared
infrastructure may need staged verification and explicit rollback/compensation.

Do not promise rollback for irreversible actions. Unknown write outcomes require
reconciliation before retry. Risk labels do not replace authorization. Record material
residual risk in the final response rather than presenting a checklist as assurance.

## Compliance

Identify applicable organization requirements, data classifications, retention rules,
and responsible reviewers when the task touches them. Do not invent universal legal
requirements or assert that this kit certifies compliance.

| Requirement / scope | Authoritative policy | Responsible owner | Evidence needed | Unknowns |
| --- | --- | --- | --- | --- |

Keep private evidence in approved locations and use safe references. Ask the responsible
owner when unresolved requirements materially affect the task; continue independent
permitted work. A generated policy document is not evidence that a control operates.
