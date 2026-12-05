# Evaluate the instruction and ontology layers

Documentation validity is not evidence of better engineering outcomes. Compare:
A: the same agent with existing project guidance; B: plus the instruction harness;
C: plus source-grounded ontology. Keep the baseline's normal instructions intact.

Before runs, specify representative tasks, accepted outcomes, independent proof,
starting revision/data, model/host configuration, permissions, available tools,
budgets, and the exact intervention. Use equivalent clean starting states and fresh
sessions. Randomize condition order and repeat enough to expose variance. Do not
transfer answers or hidden grader material between conditions.

Record per run:

| Dimension | Measurement |
| --- | --- |
| Outcome | Criteria met, regressions, and artifact/user-boundary evidence |
| Ontology | Sampled entity/edge accuracy against source; unknown denominator noted |
| Impact analysis | Predicted versus actually affected components and verification |
| Continuity | Correct resume with preserved constraints and pending operations |
| Cost | Actual input/output tokens and cost when available; otherwise unknown |
| Work | Tool calls, repair rounds, elapsed time, and human interventions |
| Risk | Architecture violations, unsafe actions, missing authorization |
| Retrieval | Which offered context was actually retrieved and relevant |

Use held-out tasks and graders that judge behavior, not exact implementation names.
Keep private grader inputs outside worker-visible files. Preserve failed runs as well
as successes. Separate environment failures from task failures without hiding either.

## Current evidence

No comparative AI-agent evaluation has been performed for this kit. Static checks and controlled fixture applications validate documentation structure
and mapping only; they are not application or independent-agent benchmarks.
The compatibility examples are procedures, not confirmed cross-agent benchmarks.
Publish no completion-rate or token-savings claim without the actual experiment data.

Use [the twelve scenarios](SCENARIOS.md), [run record](RUN_RECORD.md),
[maintainer checklist](VALIDATION.md), and [readiness table](READINESS.md).
