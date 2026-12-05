# AI governance

## Ownership
The requester owns scope and acceptance. The project maintainer owns architecture,
policy, and release decisions. The implementer owns changes and handoff. The verifier
owns evidence. One person may fill several roles; report where independence is absent.
Delegation requires authorization from the user or applicable instructions.

## Approval and risk
Proceed with authorized reversible work. Confirm missing authorization for production
deployment, destructive data operations, permission changes, publication, or spending.
Record the action, target, authorization source, conditions, and expiry where applicable.
A policy document is not itself approval, and an allowlist is not an OS access control.

## Change control
Version project rules and check definitions. Do not weaken acceptance criteria in a
repair loop. Scope or criteria changes require a deliberate new/revised goal by the owner.
Use DECISIONS.md for consequential tradeoffs and link to evidence. Protect policy and
verification files through repository review and CI when stronger enforcement is needed.

## Accountability
Keep goal IDs, configuration snapshots, iteration numbers, exit codes, timestamps,
and evidence paths. Set log retention, access, and redaction rules for the project.
No compliance certification is implied by using this starter. Apply organization-specific
privacy, legal, and regulatory requirements through the actual responsible owners.

## Maintenance
Review recurring failures and documentation drift. Turn repeated errors into focused
checks. Remove obsolete rules. Do not add always-on automation without a clear owner.
