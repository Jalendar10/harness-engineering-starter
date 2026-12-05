# Inspect security-sensitive changes

Trigger: auth, permissions, untrusted input, dependencies, sensitive data, external
writes, or execution changes. Read [security](../governance/SECURITY.md) and local
policy. Trace data across trust boundaries and inspect actual enforcement. Verify
negative cases and denied paths when appropriate. Check logs/output for exposure.
Separate a suspected pattern from demonstrated impact. Resolve blocking findings
within authority or report them; never alter access controls to simplify the task.
The host's sandbox remains authoritative throughout this procedure.

Task records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [STATE](../STATE.md),
[EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
