# Make a coherent change

Trigger: an active goal and a ready work unit.
Read relevant sources and existing examples. Inspect current working state before
writing; preserve unrelated changes. Prefer the existing domain owner and shared
primitives. Apply the smallest coherent change, run focused checks, and inspect the
diff/artifact. Parallelize independent reads where useful; serialize conflicting
writes. Do not add dependencies or infrastructure without a task-grounded reason.
Output a reviewable change and evidence; move to verification rather than declaring
completion because code was generated.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
