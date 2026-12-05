# Task state

- Goal ID: unassigned
- Status: idle
- Current work ID: none
- Repair rounds used / maximum: 0 / unset
- Deadline or other host/user limits: unspecified
- Actual tokens/cost: unknown
- Pending operations / uncertain side effects: none recorded
- Last verified artifact/revision: none
- Blocker and required resolution: none recorded
- Next action: define a real task or complete project discovery

States: idle, active, verifying, repairing, blocked, budget_exhausted, cancelled,
completed. This is an agent-maintained record, not a runtime state machine.
See [master loop](loops/WORKFLOWS.md#master) and [recovery](loops/WORKFLOWS.md#recovery-and-handoff).
