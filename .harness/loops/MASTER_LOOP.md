# Coordinate one authorized task

1. Read GOAL and STATE; recover interrupted operations first.
2. If no goal exists, clarify the outcome before task execution. Define observable
   criteria, scope, authority, and a finite repair limit in the task records.
3. Retrieve the relevant ontology and context. Discover missing facts only as needed.
4. Plan a bounded work unit; implement using existing project tools.
5. Verify its behavior against criteria. If it fails, enter repair within the limit.
6. Review relevant security, architecture, and regressions before accepting the result.
7. Update affected ontology/source records, evidence, state, and handoff.
8. Continue until all mandatory criteria are proven, then report the deliverable and
   limits. Otherwise record blocked, cancelled, or budget_exhausted accurately.

Each phase is a procedure, not a separate agent. Do not require user confirmation
between ordinary authorized steps. Never infer deployment authority from completion.
If no repair limit is supplied, record a provisional maximum of three unsuccessful
repair rounds for the same work unit; host/user limits take precedence. Do not reset
that counter after a context reset or extend it without a deliberate scope/budget decision.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
