# Context

Read only the section relevant to the current task.

## Retrieval

1. Name the question preventing the next bounded action.
2. Match the user's term to domain definitions and stable entity IDs.
3. Follow only relevant dependency, requirement, constraint, and proof edges.
4. Check trust state and source freshness; inspect the actual source for consequential
   or uncertain claims. Conflicting definitions need a legitimate owner.
5. Load the specialized procedure only when its trigger applies.
6. Stop when the decision is supported; record unresolved coverage rather than scanning
   everything. An absent edge cannot prove no impact.

Use repository search and scoped file reads. Never retrieve credentials or unrelated
private logs as context. Record sources actually used, not every document available.

## Budget

Use progressive loading: small entrypoint -> active task -> relevant ontology/context
-> specialized guidance -> selected raw evidence. Keep permanent instructions stable.

Before sustained work, note host/user context, time, token, and cost limits in STATE.
If actual usage is unavailable, say unknown; character counts are not billing metrics.
Keep enough context for tool results, recovery, and delivery. At phase boundaries,
compact stale discussion into a short handoff with evidence references. Preserve goal,
constraints, acceptance, remaining limits, pending side effects, and next action.

A fresh session or compaction is a host capability, not something this Markdown kit
executes. Choose based on observed behavior. Avoid universal token thresholds or model
claims. Do not trade away security instructions or mandatory criteria to reduce size.

## Durable knowledge

Stable project facts belong with their canonical source and ontology record. Decisions
belong in DECISIONS; current work belongs in GOAL/STATE/HANDOFF; results in EVIDENCE.
Avoid copying the same fact into all four places. Keep this file an index, not a diary.

When the user authorizes durable project knowledge, record provenance, date/revision,
scope, owner, and when it should be rechecked. Do not store secrets or raw transcripts.
Project knowledge does not authorize writing global/personal memory. Stale knowledge
is a hypothesis until refreshed. Accepted lessons may link to [learning](../learning/FEEDBACK.md#accepted-lessons)
when that optional module is installed.
