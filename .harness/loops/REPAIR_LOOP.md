# Correct a diagnosed failure within bounds

Trigger: a failed check, review finding, or observed mismatch.
Reproduce or inspect the exact failure and identify the earliest responsible owner.
Choose one hypothesis and a bounded fix. Increment the unsuccessful repair counter
in STATE when a round fails; retain it across handoffs. Rerun affected checks and
required regressions. Read logs selectively, preserving full evidence by reference.
Do not weaken tests, acceptance, or permissions to pass. Repeated identical failures
without new evidence require a different diagnosis or a blocker. Stop at the recorded
limit; preserve the last known state and what would unblock progress.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
