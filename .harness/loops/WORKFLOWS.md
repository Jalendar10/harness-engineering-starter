# Agent-executed workflows

These are logical procedures for the existing coding agent, not services or agents.
Read the shared contract and only the section for the current phase. Retrieve the
relevant ontology subgraph, not the entire ontology, for every phase.

## Shared contract

Canonical records: [GOAL](../GOAL.md), [PLAN](../PLAN.md), [QA plan](../QA_PLAN.md),
[STATE](../STATE.md), [EVIDENCE](../EVIDENCE.md), and [HANDOFF](../HANDOFF.md).
The host's hierarchy and [rules](../RULES.md) apply throughout.

Before execution, record host/user limits. If no repair limit is provided, use a
provisional cap of three unsuccessful repair rounds for the same work unit. It is
an explicit workflow default, not a vendor recommendation or enforced token budget.
Counters persist across phases, replans, and sessions. Only a deliberate new scope
or budget decision can extend them. A successful phase is not permission to reset
an unfinished unit's failed-round counter.

Shared stops: cancellation, exhausted budget/deadline, required missing authority,
unavailable mandatory verification, or unreconciled consequential side effects.
Record blocked, cancelled, or budget_exhausted with evidence and next action. Do not
stop ordinary authorized work merely to ask the user to say continue. Do not weaken
criteria or protection to manufacture success. Target-native tools do the work;
Markdown neither runs commands nor enforces security.

## Routing

- [Master](#master)
- [Discovery](#discovery)
- [Ontology generation](#ontology-generation)
- [Context retrieval](#context-retrieval)
- [Goal definition](#goal-definition)
- [Planning](#planning)
- [Implementation](#implementation)
- [Verification](#verification)
- [Diagnosis and repair](#diagnosis-and-repair)
- [Security review](#security-review)
- [Architecture and quality review](#architecture-and-quality-review)
- [Feedback and improvement](#feedback-and-improvement)
- [Ontology synchronization](#ontology-synchronization)
- [Recovery and handoff](#recovery-and-handoff)

## Master

**Trigger:** An authorized task is ready to start or resume.

**Inputs:** Goal, state, handoff, relevant ontology subgraph, and known host limits.

**Steps:** Recover uncertain operations; define missing criteria; retrieve facts; plan and implement; verify and repair; review; synchronize knowledge; deliver evidence.

**Expected outputs:** A verified outcome or an explicit incomplete state; updated affected entity IDs and evidence.

**Verification:** Every mandatory criterion has current proof; changed knowledge points to the checked sources.

**Iteration limits:** One pass per work unit; failed rounds consume the shared repair budget.

**Stop conditions:** Complete only after proof and closure; otherwise shared stops apply.

## Discovery

**Trigger:** Setup or missing project facts block a decision.

**Inputs:** Authorized target, instructions, manifests, architecture, interfaces, tests, and current ontology.

**Steps:** Inspect a bounded domain; identify native commands and sources; extract supported facts; record unknowns; trace one representative journey.

**Expected outputs:** Project map, coverage boundaries, candidate entities/edges, and source locators.

**Verification:** Inspect representative cited files; distinguish commands read from commands executed and facts from hypotheses.

**Iteration limits:** One scoped inspection pass, with at most the recorded shared correction rounds.

**Stop conditions:** Stop when enough evidence supports the next task; report missing access instead of broadening scope.

## Ontology generation

**Trigger:** Initial graph is absent or a newly affected domain is unmapped.

**Inputs:** Discovery evidence, current schema, entity/edge registers, business-owner definitions when available.

**Steps:** Reuse stable IDs; add typed entities and supported edges; preserve conditions; record lineage; flag contradictions and inferred meanings.

**Expected outputs:** A bounded source-grounded graph with trust/validation states and explicit unanswered questions.

**Verification:** Check unique IDs, resolvable typed endpoints, source freshness, and representative claims against actual sources.

**Iteration limits:** One affected-domain generation pass; corrections share the repair budget.

**Stop conditions:** Stop on sufficient coverage; do not fabricate missing relationships or certify ambiguous business meaning.

## Context retrieval

**Trigger:** The next action lacks a specific fact or the context is too large.

**Inputs:** Current decision, goal/limits, relevant entity IDs, index, and source/trust metadata.

**Steps:** Name the question; retrieve relevant concepts and neighboring edges; inspect current source for uncertain claims; load only applicable guidance; preserve constraints in handoff.

**Expected outputs:** A focused fact set and evidence pointers; unresolved questions remain visible.

**Verification:** Explain why each retrieved item matters and whether stale/inferred facts were checked.

**Iteration limits:** One bounded retrieval pass per decision; repeated failed searches use the shared correction allowance.

**Stop conditions:** Stop when supported, unavailable, or budget-limited; lack of an edge never proves lack of impact.

## Goal definition

**Trigger:** A user supplies a new outcome or explicitly revises scope.

**Inputs:** User request, existing goal, project capabilities, affected requirements/entities, and authority.

**Steps:** Translate outcome into stable criterion IDs; define exclusions and proof; record limits; archive prior task records only when replacing a goal deliberately.

**Expected outputs:** Canonical GOAL and fresh QA plan; state and handoff refer to the same goal ID.

**Verification:** Criteria are observable and preserve the request; no accidental features, expanded authority, or carried-over completion evidence.

**Iteration limits:** One definition pass; clarification only for material uncertainty, never repeated approval of authorized work.

**Stop conditions:** Do not begin dependent implementation while required scope/authority is unresolved.

## Planning

**Trigger:** A goal has criteria but the next bounded work unit is unclear.

**Inputs:** Goal, QA plan, constraints, dependency/impact graph, native tools, and remaining limits.

**Steps:** Identify affected entity IDs and source owners; choose coherent work units and real dependencies; attach proof and recovery approach to each.

**Expected outputs:** A proportional PLAN with work IDs, outcomes, dependencies, entity IDs, and checks.

**Verification:** Each unit advances a criterion; graph-based impact is checked against source rather than treated as exhaustive.

**Iteration limits:** One planning pass per unit; replans cannot reset the cumulative repair counter.

**Stop conditions:** Exit when the next action is clear; shared stops apply if no safe path exists.

## Implementation

**Trigger:** A planned unit is ready and authorized.

**Inputs:** Current source/diff, goal, plan, QA, entity owners, and relevant constraints.

**Steps:** Read the owning implementation; preserve unrelated work; make the smallest coherent change with native tools; run focused checks; identify ontology records made stale.

**Expected outputs:** Reviewable implementation, focused-check evidence, and affected/stale record IDs.

**Verification:** Change matches scope and owners; native checks actually ran when claimed; data and interface contracts remain intact.

**Iteration limits:** One coherent candidate per pass; unsuccessful repair cycles share the common budget.

**Stop conditions:** Handoff to verification, not completion based on generated code; stop on uncertain external effects.

## Verification

**Trigger:** A candidate or changed artifact needs proof.

**Inputs:** Criteria, QA plan, artifact/revision, test-to-requirement edges, and native commands.

**Steps:** Exercise each required behavior at its actual boundary; inspect negative cases; record exact results; compare observed proof with claimed VERIFIES/SUPPORTS edges.

**Expected outputs:** Criterion-level EVIDENCE with pass/fail/not-run, artifact identity, and limits; invalid proof edges flagged.

**Verification:** Evidence belongs to the current artifact and matches the claim; a test filename or green process alone is insufficient.

**Iteration limits:** One required-check pass per candidate; retries for flaky or failed checks consume recorded limits.

**Stop conditions:** Failed criteria go to repair; unavailable mandatory verification yields incomplete/blocked work, never a pass.

## Diagnosis and repair

**Trigger:** A test, user journey, review, or ontology consistency check fails.

**Inputs:** Exact failure, current artifact, owner/impact graph, criteria, and consumed budget.

**Steps:** Locate the earliest responsible source or boundary; choose one diagnosis; apply a bounded fix; update affected knowledge; rerun the failing check and relevant regressions.

**Expected outputs:** A corrected candidate with new evidence, or a precise blocker and last known safe state.

**Verification:** The original failure is resolved without weakened criteria, tests, policy, or invented ontology claims.

**Iteration limits:** Each unsuccessful round increments the shared counter; do not reset it after context changes or switching loops.

**Stop conditions:** Stop at the limit, repeated failure without new evidence, missing authority, or unreconciled side effects.

## Security review

**Trigger:** Auth, data trust, dependencies, secrets, permissions, or external writes change.

**Inputs:** Diff, trust-boundary entities, conditional CAN_ACCESS/CONSTRAINS edges, local policy, and scoped tools.

**Steps:** Trace untrusted input and sensitive output; inspect actual enforcement and alternate paths; verify denied cases; check logs and dependencies where relevant.

**Expected outputs:** Evidence-backed findings or scoped review conclusion; updated constraints and security knowledge.

**Verification:** Access is checked in its environment/role conditions; ontology policy records are never treated as agent authorization.

**Iteration limits:** One focused review per candidate; remediation uses the shared repair budget.

**Stop conditions:** Unresolved material security findings block the affected result; never weaken controls to proceed.

## Architecture and quality review

**Trigger:** Behavioral verification produced a candidate result.

**Inputs:** Diff/artifact, native architecture requirements, ownership/dependency graph, evidence, and exceptions.

**Steps:** Inspect boundaries, shared owners, regressions, scope and maintainability; validate affected dependency edges; separate blockers from optional improvements.

**Expected outputs:** Actionable findings with source and impact, or a review conclusion with limits.

**Verification:** Evidence matches the final candidate and architecture rules actually apply; self-review is not called independent review.

**Iteration limits:** One focused review pass; blocking fixes share the repair budget rather than creating an unlimited polish loop.

**Stop conditions:** Exit to knowledge synchronization and completion gate when clear; consequential delivery still needs authority.

## Feedback and improvement

**Trigger:** The same failure or human correction recurs.

**Inputs:** Safe failure evidence, affected concept/constraint owner, prior lesson and comparable task conditions.

**Steps:** Find the smallest owning intervention; state expected change; update the owner; verify on a fresh representative case; retain, revise, or remove the intervention.

**Expected outputs:** An evidence-backed project lesson or clearly labeled untested hypothesis linked to its owner.

**Verification:** The intervention was actually used; no claim of general efficiency from one result or increased token volume.

**Iteration limits:** One intervention per experiment; define a finite experiment budget before execution, within task/host limits.

**Stop conditions:** Stop if improvement work exceeds task scope or has no evidence of value; global/personal memory needs separate authority.

## Ontology synchronization

**Trigger:** Cited code, policy, requirements, tests, or ownership changes.

**Inputs:** Changed source locators, incoming/outgoing edges, lineage, current proof, and authoritative owners.

**Steps:** Identify impacted records; mark outdated claims stale; resolve contradictions; update or retire affected entities/edges; preserve IDs through renames; refresh lineage.

**Expected outputs:** Consistent affected graph with unchanged domains preserved and unresolved facts explicitly marked.

**Verification:** No dangling IDs; conditional edges still hold; superseded proof cannot establish current acceptance.

**Iteration limits:** One incremental synchronization pass; consistency repairs share the task budget.

**Stop conditions:** Stop when affected records are current or honestly stale/unknown; do not claim complete coverage of unseen domains.

## Recovery and handoff

**Trigger:** A session restarts, is interrupted, or a tool outcome is ambiguous.

**Inputs:** Goal, state, handoff, pending operations, artifact/source revisions, and evidence/ontology freshness.

**Steps:** Inspect actual effects before retrying; preserve unrelated work; reconcile pending operations; recheck authority, limits, and stale affected records; record one next safe action.

**Expected outputs:** Recovered task state and compact handoff, or a blocker naming unknown effects.

**Verification:** No duplicate side effects, lost constraints, reset budgets, or completion claims based on old revisions.

**Iteration limits:** One reconciliation pass; bounded safe reads may retry under host limits; ambiguous writes are never blindly replayed.

**Stop conditions:** Remain cancelled unless resumed by the user; stop if effects or authority cannot be reconciled.
