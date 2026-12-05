# Project quality requirements

The goal says what must change. This file records the project's reusable definition
of acceptable work. Populate from real project requirements and owner decisions.
Do not adopt every row as a mandatory gate for every task. Unknown requirements
need inspection or clarification, not invented thresholds.

| Concern | Requirement to determine | Existing owner / enforcement | Proof |
| --- | --- | --- | --- |
| Reliability | Timeout, cancellation, bounded retry, duplicate-write behavior | Unknown | Failure/recovery scenarios |
| Security and privacy | Auth, input trust, least privilege, data handling | Unknown | Boundary and negative tests |
| Compatibility | Supported clients, formats, API/schema migration behavior | Unknown | Compatibility cases |
| Performance | Workload, latency and resource thresholds | Unknown | Representative measurement |
| Maintainability | Module ownership, dependency directions, shared primitives | Unknown | Architecture/lint checks and review |
| Observability | Diagnostic logs, health checks, redaction, useful errors | Unknown | Inspect failure and recovery output |
| Accessibility and usability | Relevant journeys, keyboard access, error feedback | Unknown | Real interaction and focused review |
| Delivery and operations | Artifact identity, smoke checks, rollback, runbooks | Unknown | Evidence for the artifact being delivered |

Prefer one shared implementation for a repeated invariant. Encode deterministic
requirements in types, tests, or lint rules when justified. Keep subjective judgment
in a documented rubric with examples. Scope guidance by affected domain; do not
start every task with every specialist's entire checklist.

A helpful failure diagnostic identifies the offending location, violated invariant,
its canonical owner/example, a concrete repair direction, and the command to rerun.
Avoid prescribing an incidental implementation unless it is part of the contract.
