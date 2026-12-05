# Acceptance and evaluation

Define observable success before implementation. Configure checks in .harness/config.json
as argument arrays with criterion IDs; each criterion must be covered by at least one check.
The runner executes these commands after each successful worker invocation. A command
must exit nonzero for failure. Check results and logs are persisted separately from worker prose.

Use real behavior checks: unit/integration tests, representative API calls, database
assertions, browser interaction, or artifact inspection as appropriate. UI work should
include user journeys and visual/accessibility review where relevant. A file existing
or a process exiting successfully is insufficient when the goal requires functional behavior.

For subjective work, define a rubric with explicit thresholds and examples. Configure
a trusted evaluator adapter or require human review; do not invent a numerical pass.
For important changes use an independent evaluator when available and authorized.
The starter does not automatically create extra agents or certify test adequacy.

The worker must not rewrite checks to accept broken behavior. Freeze acceptance for a
run; changes require deliberate review and a new run. Retain honest blocked/failed states.
Test negative cases and recovery paths where relevant; skip unnecessary ceremony for small edits.
