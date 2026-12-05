# Quality

Read only the section relevant to the current task.

## Acceptance

Define observable behavior and relevant negative cases before implementation.
Assign stable IDs in GOAL and name the proof method for each. Criteria should accept
equivalent correct implementations unless a specific representation is contractual.

For UI work identify a real user journey; for data work check output meaning and
access scope; for APIs check response and failure behavior; for documentation check
references and usability. Do not use lines of code, generated files, or confident
prose as proxies for success. Scope changes are deliberate owner decisions, not repair.

## Testing

Discover commands from manifests, CI, and existing docs; record their provenance.
Run focused checks first, followed by required broader checks. Add regression tests
when they capture meaningful behavior, not merely mirror implementation syntax.

Check negative cases and recovery for consequential changes. For a pure documentation
change, link/reference checks may be sufficient. Record skipped/unavailable checks and
why. Separate an environment problem from an implementation failure. Protect test
semantics; a repair must not erase the failing requirement to achieve a green result.

## Code review

Inspect the final change against scope, correctness, architecture, security, and
maintainability. Check for unrelated edits, leaked data, broken interfaces, misleading
tests, and mismatched evidence. Use local examples and quality requirements rather
than imposing generic style preferences.

Report concrete defects with location, impact, and evidence. Distinguish blocking
findings from optional cleanup. Independent review is useful when justified and
authorized; the kit does not automatically spawn reviewers. The implementation owner
still owns integration and resolution of material findings.

## Architecture rules

Discover the project's actual reliability, compatibility, performance, security,
accessibility, operability, and maintainability requirements. Record affected owners
and enforcement in [constraints](../ontology/CONSTRAINTS.md). Do not apply every
possible requirement to every edit or invent thresholds.

Prefer canonical types/APIs and shared primitives over repeated defensive checks.
Make dependency directions and trust boundaries visible. Deterministic rules can be
checked by native lints/tests when the task justifies it. Useful diagnostics state the
invariant, location, repair direction, and rerun command. Proposed architecture and
observed enforcement must remain distinct.

## Definition of done

Complete only when:

- The requested outcome is delivered within scope.
- Every mandatory acceptance criterion has current evidence.
- Applicable required checks and reviews are satisfied.
- Pending operations and partial side effects are accounted for.
- Affected ontology/context records are updated or explicitly marked stale.
- The user can locate the result and understand material limits.

Otherwise report blocked, cancelled, budget_exhausted, or incomplete work explicitly.
A finished implementation with unavailable mandatory verification is not completed.
Final response: outcome, deliverable links, verification, and unresolved limitations.
Publishing, merging, and deploying require their own valid authorization.
