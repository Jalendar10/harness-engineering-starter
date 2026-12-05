# Refactor validation and file inventory

Baseline: `c2997e0e4d115e790379852535525487ecfe8914` (instruction-first v2.0).
This report describes the stricter instruction-only v2.1 revision. The older assertion
that main still required the Python runner was stale; GitHub's commit API confirmed
the baseline before work. Cached web rendering can show an older README.

## Verified in this revision

- 137 source local links/anchors resolved.
- Core/full fixture local links resolved (78/87).
- Two repeat applications per profile preserved all hashes and one entrypoint reference.
- No custom executable implementation files.
- 14 workflow contracts have all seven fields.
- 12 evaluation scenarios have explicit fixture/procedure/expected/failure information.
- Three startup entrypoints stay within bounds.
- Blank registers and fictional graph satisfy ID and relationship-type structure.
- Entire baseline tracked tree was read before editing; applicable licenses retained.
- Related policies/context/quality guidance consolidated; source paths and anchors updated.
- Entity, relationship, goal, task, decision, evidence, and QA records inspected for
  required fields and a single canonical owner.
- Workflow sections refer to relevant ontology/source evidence, shared task state,
  finite limits, and explicit incomplete outcomes.

The source-link count above was taken before finalizing this inventory. Core/full
fixture checks applied the file mapping to isolated documentation-only targets and
repeated it twice, with changed goal/evidence records and preexisting rules preserved.
They are controlled mechanical checks, not an independent coding agent following the
setup prompt. A temporary check initially reported false path escapes because macOS
resolves /var to /private/var; canonicalizing the temporary root corrected the checker.
No repository behavior was changed to hide that validation-tool issue.

## Not established

- No independent-agent or cross-agent execution of the twelve scenarios.
- No application build/repair benchmark across languages.
- No measured token savings, task-success lift, or semantic completeness guarantee.
- Static graph validation does not prove business meaning or behavior.
- Markdown does not enforce permissions, security, or runtime budgets.

The reusable scenarios remain marked not run. CI checks local links and anchors only; it is not
an agent evaluation. Its first run stopped before checking documents because the
configured --include-hidden option was unsupported. The configuration was corrected
to the documented --hidden option and the checked tool version was pinned. Historical Python test counts do not describe this revision.

## Changes and retained material

The namespaced .harness layout is retained to avoid collisions in target projects.
The requested compactness is achieved by consolidating procedures and related policy
sections rather than moving facts into multiple new top-level directories. Removed
executable maintenance files have no remaining active references. Historical runner
migration guidance and the v0.1.0 tag remain for existing users.

## Added files

- `.github/workflows/docs.yml`
- `.harness/QA_PLAN.md`
- `.harness/context/CONTEXT.md`
- `.harness/governance/GOVERNANCE.md`
- `.harness/loops/WORKFLOWS.md`
- `.harness/quality/QUALITY.md`
- `evaluations/READINESS.md`
- `evaluations/README.md`
- `evaluations/RUN_RECORD.md`
- `evaluations/SCENARIOS.md`
- `evaluations/VALIDATION.md`
- `evaluations/VALIDATION_RESULTS.md`

## Modified files

- `.gitignore`
- `.harness/GOAL.md`
- `.harness/PLAN.md`
- `.harness/START.md`
- `.harness/STATE.md`
- `.harness/context/INDEX.md`
- `.harness/examples/checkout/README.md`
- `.harness/learning/FEEDBACK.md`
- `.harness/ontology/CONSTRAINTS.md`
- `.harness/ontology/DISCOVERY.md`
- `.harness/ontology/MAINTENANCE.md`
- `.harness/ontology/SCHEMA.md`
- `.harness/templates/ENTITY.md`
- `AGENTS.md`
- `HARNESS_ENGINEER.md`
- `MIGRATION.md`
- `README.md`
- `SETUP.md`
- `THIRD_PARTY_NOTICES.md`
- `kit.json`

## Removed or consolidated files

- `.github/workflows/tests.yml`
- `.harness/context/CONTEXT_BUDGET.md`
- `.harness/context/MEMORY.md`
- `.harness/context/RETRIEVAL.md`
- `.harness/governance/APPROVALS.md`
- `.harness/governance/COMPLIANCE.md`
- `.harness/governance/PERMISSIONS.md`
- `.harness/governance/POLICY.md`
- `.harness/governance/RISK.md`
- `.harness/learning/FAILURES.md`
- `.harness/learning/IMPROVEMENTS.md`
- `.harness/learning/LESSONS.md`
- `.harness/loops/CONTEXT_LOOP.md`
- `.harness/loops/DISCOVERY_LOOP.md`
- `.harness/loops/IMPLEMENTATION_LOOP.md`
- `.harness/loops/LEARNING_LOOP.md`
- `.harness/loops/MAINTENANCE_LOOP.md`
- `.harness/loops/MASTER_LOOP.md`
- `.harness/loops/ONTOLOGY_LOOP.md`
- `.harness/loops/PLANNING_LOOP.md`
- `.harness/loops/RECOVERY_LOOP.md`
- `.harness/loops/REPAIR_LOOP.md`
- `.harness/loops/REVIEW_LOOP.md`
- `.harness/loops/SECURITY_LOOP.md`
- `.harness/loops/VERIFICATION_LOOP.md`
- `.harness/quality/ACCEPTANCE.md`
- `.harness/quality/ARCHITECTURE_RULES.md`
- `.harness/quality/CODE_REVIEW.md`
- `.harness/quality/DEFINITION_OF_DONE.md`
- `.harness/quality/TESTING.md`
- `EVALUATION.md`
- `tests/test_docs.py`
- `tools/check_docs.py`

## Retained unchanged files

- `.harness/EVIDENCE.md`
- `.harness/HANDOFF.md`
- `.harness/INSTALLATION.md`
- `.harness/RULES.md`
- `.harness/context/ARCHITECTURE.md`
- `.harness/context/DECISIONS.md`
- `.harness/context/PROJECT.md`
- `.harness/context/SOURCES.md`
- `.harness/examples/ai-agent-project.md`
- `.harness/examples/checkout/ENTITIES.md`
- `.harness/examples/checkout/RELATIONSHIPS.md`
- `.harness/examples/data-engineering.md`
- `.harness/examples/java-project.md`
- `.harness/examples/nodejs-project.md`
- `.harness/examples/python-project.md`
- `.harness/governance/SECURITY.md`
- `.harness/ontology/DOMAIN.md`
- `.harness/ontology/ENTITIES.md`
- `.harness/ontology/LINEAGE.md`
- `.harness/ontology/ONTOLOGY.md`
- `.harness/ontology/RELATIONSHIPS.md`
- `.harness/quality/VERIFICATION.md`
- `.harness/templates/DECISION.md`
- `.harness/templates/EVIDENCE.md`
- `.harness/templates/GOAL.md`
- `.harness/templates/RELATIONSHIP.md`
- `.harness/templates/TASK.md`
- `CLAUDE.md`
- `LICENSE`
