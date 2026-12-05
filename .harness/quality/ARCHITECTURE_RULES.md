# Architecture and nonfunctional requirements

Discover the project's actual reliability, compatibility, performance, security,
accessibility, operability, and maintainability requirements. Record affected owners
and enforcement in [constraints](../ontology/CONSTRAINTS.md). Do not apply every
possible requirement to every edit or invent thresholds.

Prefer canonical types/APIs and shared primitives over repeated defensive checks.
Make dependency directions and trust boundaries visible. Deterministic rules can be
checked by native lints/tests when the task justifies it. Useful diagnostics state the
invariant, location, repair direction, and rerun command. Proposed architecture and
observed enforcement must remain distinct.
