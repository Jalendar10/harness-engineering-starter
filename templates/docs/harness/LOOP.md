# Goal-driven loop

## Contract
A goal contains an outcome and stable acceptance criteria identified as A1, A2, etc.
Split large work into small units in HANDOFF.md; do not expand the user's scope.
The runner performs sequential worker -> verification -> repair iterations.
It starts a new worker process per iteration and supplies a compact handoff.
An adapter must use a fresh session if fresh model context is required.

## States
ready -> running -> completed | blocked | failed | budget_exhausted | cancelled
A prior running state after a crash is ambiguous. Inspect logs and pending side
effects, then use --resume-reconciled only after reconciliation.

## Boundaries
Each run has iteration, per-command, total-time, log-size, and injected-context
limits. Consecutive unsuccessful rounds trip a circuit breaker. They do not
increase automatically. Nonzero worker exit or timeout stops for reconciliation;
a verification failure can feed a repair iteration. External writes must be
idempotent or inspected before retry. Ctrl-C cancels the owned process group on POSIX.

## Completion
All configured checks must exit zero and collectively cover every goal criterion.
A check author must ensure that each check actually tests its claimed criteria.
The runner validates coverage identifiers, not the semantic adequacy of tests.
The worker's final prose and edited checklist cannot independently grant success.
No automatic commit, push, publish, deployment, or dependency installation occurs.

## Resume
Inspect .harness/state.json and the last run logs. Update HANDOFF.md with verified
facts and unresolved effects. Rerunning creates a new bounded run; prior runs remain.
If a running lock survives a crash, confirm the old process is dead before removing it.
