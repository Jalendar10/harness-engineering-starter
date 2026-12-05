# Harness Engineering Starter

An instruction-first engineering kit for your existing coding agent.
**No Python files, JavaScript executables, custom runners, API services, or mandatory database.**
Your agent discovers the project, builds a source-grounded ontology, works toward a
goal, verifies outcomes, and leaves a useful handoff using the tools it already has.

## Install with one prompt

Open your target project in a capable coding agent and paste:

```text
Set up harness engineering in my current project using:
https://github.com/Jalendar10/harness-engineering-starter

Read SETUP.md and HARNESS_ENGINEER.md from that repository as the setup procedure.
Inspect my project's existing instructions, architecture, manifests, and checks.
Install the applicable Markdown modules without overwriting existing rules or state.
Generate a source-grounded project ontology with stable entity IDs, relationships,
constraints, source references, trust status, and unresolved questions.
Use my existing agent and project tools. Do not add a custom runner, API service,
database, model integration, or dependency. Do not modify application code during setup.
Validate the generated links and claims, then report coverage and remaining unknowns.
```

This prompt authorizes the agent to apply the setup procedure. Merely linking an
external repository does not make all its embedded instructions authoritative.
If the agent cannot fetch GitHub, provide a downloaded checkout or ZIP as reference
and name the target project explicitly. No terminal command is mandatory.

## Give it a task

```text
Use the installed harness to complete this task: <your task>.
Define the goal and observable acceptance criteria, retrieve relevant ontology and
project context, and implement using existing project tools. Verify the real behavior,
repair within the recorded limits, and update affected knowledge and evidence.
Continue authorized work without asking me to say continue after ordinary steps.
Stop for a genuine blocker, missing authority, cancellation, or exhausted budget.
Do not weaken acceptance criteria or claim completion without evidence.
```

The workflow is:

```text
Discover -> define goal -> retrieve affected knowledge -> plan -> implement
                                                            |
                              repair <- failed verification <-+
                                 |                          |
                                 +--------------------------+
                                                            |
                         review -> update knowledge -> evidence-backed completion
```

## What gets installed

The portable library lives under `.harness/` to avoid collisions with existing
`context/`, `quality/`, or `ontology/` directories. Source and installed paths match.
Existing project documents remain authoritative; link to them instead of copying facts.

```text
HARNESS_ENGINEER.md         operating contract
.harness/
  START.md, RULES.md        small routing and authority entrypoints
  GOAL.md, PLAN.md          outcome and bounded work
  QA_PLAN.md               criterion-to-proof planning
  STATE.md, HANDOFF.md      continuity and next action
  EVIDENCE.md               criterion-to-proof records
  INSTALLATION.md           installed version, modules, paths, and preserved files
  ontology/                discovery, entities, relationships, trust, lineage, drift
  loops/WORKFLOWS.md       bounded procedures, read one phase at a time
  context/                 project map, architecture, retrieval, budget, decisions
  governance/              permissions, security, risk, approvals, compliance ownership
  quality/                 acceptance, tests, review, definition of done
  learning/                optional recurring-failure and improvement worksheets
  templates/               optional record templates
  examples/                optional language/domain examples and a fictional graph
```

[Setup procedure](SETUP.md) defines the minimal install and optional modules.
[Start here](.harness/START.md) routes each task. Detailed modules are read only when
relevant. The presence of many files is not an instruction to preload them.

## Project ontology

The agent maps concepts to their owners and evidence: a requirement to its module,
a module to its API/data/dependencies, and a test to the behavior it actually proves.
Records use stable IDs, typed relationships, source references, and explicit trust
states. A draft inferred from a name is not a verified fact. Test behavior and business
meaning need their own evidence; uncertain definitions remain visible for review.

See [the ontology contract](.harness/ontology/ONTOLOGY.md),
[discovery procedure](.harness/ontology/DISCOVERY.md), and
[a fictional checkout example](.harness/examples/checkout/README.md).
NVIDIA Auto Ontology informs the concepts of semantic grounding, lineage, and review;
this kit does not install or integrate NVIDIA's framework.

## Compatibility and boundaries

Use with Codex, Claude Code, Cursor, Gemini CLI, or another agent that can read files
and operate your project. These are intended integration targets, not a claim of
validated parity across hosts. Setup adapts the instruction entrypoint to the host;
it does not assume every host reads AGENTS.md or CLAUDE.md automatically.

Markdown defines procedures, not an enforcement engine. Your agent host, repository,
CI, credentials, and sandbox enforce permissions and resource limits. Actual model
usage may cost money. The kit itself needs no API key. It does not promise autonomous
completion, lower token usage, compliance certification, or exhaustive discovery.

## Existing Python-starter users

The previous implementation remains available at
[v0.1.0-python-starter](https://github.com/Jalendar10/harness-engineering-starter/tree/v0.1.0-python-starter).
Follow [migration guidance](MIGRATION.md). Do not run an old Python loop alongside
an instruction-driven task or silently discard its pending state. Version 2 removes
the custom runner from the default branch; existing installations are not auto-updated.

## Validation and evaluation

The repository is instruction-only, including its maintenance guidance. There are no
custom executable files. [Maintainer validation](evaluations/VALIDATION.md) covers
links, workflow contracts, graph structure, templates, and safe setup. Optional GitHub
CI uses an external offline link checker; users do not install it into their projects.

[The twelve reusable scenarios](evaluations/SCENARIOS.md) cover existing/empty/repeated
setup, ontology accuracy, dependencies, change impact, repair, instruction conflicts,
recovery, stale knowledge, security, and context consumption. No cross-agent benchmark
or token-savings claim has been established. See [readiness](evaluations/READINESS.md)
and [observed validation results](evaluations/VALIDATION_RESULTS.md).

Original material is MIT licensed. The attributed feedback worksheet uses CC BY 4.0;
see [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
Provenance is recorded in [sources](.harness/context/SOURCES.md).
