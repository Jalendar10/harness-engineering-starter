# Resume without duplicating side effects

Trigger: restart, interruption, cancellation recovery, or ambiguous tool outcome.
Read STATE, HANDOFF, the current goal, and relevant evidence. Inspect actual working
state and owned processes. An interrupted command may have succeeded partly: reconcile
its effects before retrying. Preserve unrelated work and do not kill unrelated processes.
Revalidate authorization and remaining budgets; a new session does not replenish them.
Record what was recovered and what is unknown. Resume the next safe unit only when
state is understood. Cancellation stays cancelled unless the user resumes the task.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
