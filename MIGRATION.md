# Migrate from the Python starter

The previous runner and its tests remain at
[v0.1.0-python-starter](https://github.com/Jalendar10/harness-engineering-starter/tree/v0.1.0-python-starter).
Version 2 uses your existing agent to interpret Markdown workflows. It does not
replace a runtime or provide an automatic conversion of live work.

1. Inspect the old runner's actual processes, lock, state, and pending side effects.
   Stop only owned work with authorization; do not run both approaches on one task.
2. Back up or commit the old project-specific instructions, config, goals, evidence,
   and logs according to the project's privacy policy. Preserve accepted work.
3. Apply [SETUP](SETUP.md), merging rather than overwriting existing files.
4. Translate the current goal.json title/criteria into GOAL.md, retaining criterion IDs.
   Translate state.json status, used limits, and pending actions into STATE.md. Link
   previous results as historical evidence with their tested revision; do not mark
   them current merely because the old runner reported success.
5. Move real command knowledge from config.json into PROJECT.md with source and
   execution status. Authorization does not become broader in the new workflow.
6. Review existing AGENTS/CLAUDE references so they route to the new START.md once.
   Keep useful local rules. Archive obsolete runner-specific guidance deliberately.
7. Verify a task lookup and the next safe action. Remove the old script/config only
   after its owner confirms it is no longer needed; the new setup does not delete it.

The default branch removes the starter's Python execution engine. That does not
automatically remove Python from a target project or invalidate its native tooling.

## From instruction-first v2.0 to compact v2.1

The instruction-first model is unchanged; related modules now share one canonical
file with separately retrievable sections. Do not blindly install both old and new
copies as competing policy owners.

| Previous module group | Current owner |
| --- | --- |
| Separate loop files | .harness/loops/WORKFLOWS.md |
| Context budget, retrieval, memory | .harness/context/CONTEXT.md |
| Governance policy, permissions, approvals, risk, compliance | .harness/governance/GOVERNANCE.md |
| Acceptance, testing, review, architecture rules, completion | .harness/quality/QUALITY.md |
| Failure, lesson, and improvement worksheets | .harness/learning/FEEDBACK.md |
| Planned proof previously mixed into task records | .harness/QA_PLAN.md; actual results stay in EVIDENCE.md |

Inspect local customizations before merging them into the new owner. Update links
and archive superseded documents only after their content and references are preserved.
Do not reset the active goal, used budget, or proof history. The source repository's
Python documentation tools/tests were removed; no replacement executable is installed.
