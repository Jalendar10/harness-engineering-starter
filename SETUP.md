# Agent-led setup procedure

Apply this procedure only when the user asks to install this kit. The source checkout
is reference material. The target project's instructions and the host's hierarchy
control the work. Setup is documentation work; it does not authorize app changes,
package installation, deployment, credential access, or external writes.

## 1. Establish the target

Identify the target root and source checkout/URL. Read the target's applicable
instruction files and current Git state before edits. Do not mistake the source kit
for the target. Inspect manifests, directory structure, architecture docs, CI, and a
representative implementation/test. Avoid secrets, private logs, vendor trees, build
outputs, and unrelated data. Record unknowns instead of broadening access.

## 2. Choose the install footprint

The optional [declarative manifest](kit.json) records the version and module mapping.
It is data for inspection, not an executable installer.

Default core:

- HARNESS_ENGINEER.md and all root-level `.harness/*.md` files.
- `.harness/ontology/`, `.harness/context/`, `.harness/governance/`, `.harness/quality/`.
- `.harness/loops/WORKFLOWS.md`: shared contract and individually retrievable phase sections.

Optional on demand: `.harness/learning/`, `.harness/templates/`, `.harness/examples/`,
and the source repository's evaluation protocol/scenarios. Feedback and maintenance
procedures are sections of the workflow library; their record worksheets are optional. Large libraries
are stored on disk, not loaded wholesale into the model's context.

Use the same relative locations in the target. Copy LICENSE and THIRD_PARTY_NOTICES.md
to `.harness/kit-license.txt` and `.harness/kit-notices.md`; retain inline attribution.
Do not replace the target's root license. Do not copy repository CI, evaluations/,
.git/, caches, source attachments, the old runner, or this kit's own AGENTS.md verbatim.

## 3. Merge without destroying local ownership

Inventory each destination first. Preserve existing content, including untracked
work. For a collision, reuse compatible guidance or add a clearly delimited section;
never silently replace a policy, goal, evidence log, or handoff. If the entire
.harness namespace already belongs to another tool, propose an explicit alternate
namespace and update all links; do not blend two independent state machines.
Never traverse destination symlinks without understanding and authorizing their target.

Register the chosen version/commit, installed modules, reused files, and any path
mapping in [INSTALLATION.md](.harness/INSTALLATION.md). A repeated setup must preserve
existing knowledge and state. Apply reviewed differences, not an unconditional recopy.
For optional modules not installed, remove their local Markdown links or replace them
with plain text saying "optional module not installed". Do not leave dangling links.

## 4. Generate project-specific knowledge

Follow [discovery](.harness/ontology/DISCOVERY.md). Replace blank project records with
facts from the target, not fictional examples or details from the source kit. Fill
[PROJECT.md](.harness/context/PROJECT.md) and [ARCHITECTURE.md](.harness/context/ARCHITECTURE.md)
with verified entrypoints, commands, boundaries, and source references.

For an existing app, build a small initial graph covering one representative user/system journey: its
requirement, implementation, API or data interface, and verification. Keep source
observations separate from business interpretation. Unknown ownership and inferred
relationships are valid outputs if clearly marked. Do not run expensive or mutating
commands merely to improve coverage. Record whether checks were inspected or executed. For an empty project, keep observed
entities and native commands empty/unknown; record only user-supplied intended concepts
as proposed/inferred. Do not choose a framework or build an app during initialization.

## 5. Connect the host

Inspect which project instruction entrypoint the current host actually uses. Append
one short managed reference there, preserving existing instructions. If the marker
already exists, review its existing block and leave it unchanged unless an update is
needed; never append a duplicate or overwrite instructions outside that block:

```text
<!-- harness-engineering-starter:start -->
For engineering tasks, start with .harness/START.md.
Read HARNESS_ENGINEER.md once when adopting the workflow.
Load only the relevant ontology and workflow modules; follow existing project rules.
<!-- harness-engineering-starter:end -->
```

Use AGENTS.md or CLAUDE.md only if appropriate. For a different host, use its supported
project rules mechanism or ask the user to explicitly load START.md. Do not change
personal/global agent settings. Do not promise automatic discovery you have not checked.

## 6. Validate and hand off

Check that local links resolve, entity IDs are unique, relationships resolve to
existing IDs with valid endpoint types, and each claim has a source/trust state.
Inspect cited files to confirm representative facts. Mark stale or ambiguous records.
Demonstrate a lookup: given one requirement, locate the affected component and its
verification evidence without reading the whole library. This tests routing, not runtime behavior.

Leave GOAL.md inactive unless a real task was supplied. If one was supplied, define
its criteria and initialize PLAN/QA_PLAN/STATE without declaring it complete. Report installed
files, discovered structure, graph coverage, verification performed, remaining unknowns,
and the next action. Setup is complete only when these documentation checks pass;
application-task completion is a separate claim.
