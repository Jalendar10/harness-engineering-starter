# Context and token efficiency

## Load in layers
The generated packet contains only startup rules, the goal, project map, handoff,
verification failure summaries, and references. Relevant source files are read on
demand by the worker. Full logs remain in .harness/runs/ instead of being replayed.
Keep stable instructions stable to help runtimes that support prefix caching.

## Budgets
context_max_bytes limits the actual UTF-8 packet size. The runner refuses an oversized
packet instead of silently cutting rules or acceptance criteria. Reduce stale handoff
text or move detail to linked artifacts. Characters/4 is displayed as a rough English
text token estimate only; it is not a tokenizer and is not a billing measurement.
The byte limit does not bound the agent's later file reads, tool calls, or output.
Configure actual context/output/token/spend limits in the chosen runtime adapter.

## Handoff
Keep HANDOFF.md concise: current work, verified evidence, decisions, unresolved side
effects, and one next action. Preserve full acceptance criteria in goal.json.
Recheck drift-prone facts. Use fresh sessions or compaction according to measured
behavior; neither is universally superior. Never discard constraints to save tokens.

## Measure
Compare identical tasks and acceptance checks: success rate, repair rounds, elapsed
time, packet bytes, and provider-reported tokens/cost when available. Do not claim
savings without a baseline. Remove workflow steps that add cost without improving results.
