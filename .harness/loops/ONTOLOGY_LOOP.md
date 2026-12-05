# Build and refresh the relevant semantic map

Trigger: discovery or a change to a recorded concept, relationship, or source.
Read [SCHEMA](../ontology/SCHEMA.md), then inspect relevant entity and edge records.
Resolve their current sources, preserve identity, and update only affected records.
Check endpoint types, conditions, source evidence, and trust status. Mark conflicts
and uncertain business meaning explicitly. Use [maintenance](../ontology/MAINTENANCE.md)
for retirement and drift. Stop when the affected graph is usable for the task;
do not claim all possible dependencies have been found.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
