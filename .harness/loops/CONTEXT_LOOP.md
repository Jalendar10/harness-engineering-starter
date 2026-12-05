# Retrieve useful context within the available budget

Trigger: each work unit, a missing fact, or context pressure.
Use [retrieval](../context/RETRIEVAL.md): task -> relevant entities -> canonical source
-> specialized guidance. Stop retrieving when the current decision has enough support.
Keep full logs and bulk artifacts out of repeated prompts. Refresh stable constraints
after compaction and recheck drift-prone facts. Preserve goal, authority, limits,
pending operations, evidence pointers, and next action in the handoff. Follow
[context budget](../context/CONTEXT_BUDGET.md); never discard a constraint merely to fit.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
