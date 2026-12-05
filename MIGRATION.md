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
