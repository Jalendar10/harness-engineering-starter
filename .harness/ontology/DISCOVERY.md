# Source-grounded discovery

Trigger: setup, a new domain, or a task whose affected concepts cannot be located.
Output: a bounded initial graph plus coverage and unknowns, not an exhaustive index.

1. Establish scope and allowed sources. Inspect existing instructions and project docs.
2. Inventory manifests, modules, entrypoints, schemas, public interfaces, tests, CI,
   and ownership records. Skip secrets, generated/vendor files, and unrelated logs.
3. Choose one representative journey. Trace its requirement, implementation, data
   interface, and verification. Use the project terminology rather than imposing one.
4. Extract entities using [SCHEMA](SCHEMA.md). Record concrete file/symbol references
   and revision/date. Reuse existing concept IDs and canonical records where available.
5. Add only supported relationships. Label inferred edges, conditional behavior,
   conflicting definitions, and unknown ownership explicitly. Do not infer security
   permissions from function names or equate a test filename with proven coverage.
6. Verify representative references and graph endpoint types. For business definitions
   not recoverable from code, request the responsible owner's input only if needed
   for the task; otherwise record an unresolved question.
7. Record coverage in [LINEAGE](LINEAGE.md): inspected domains/sources, intentionally
   excluded areas, and important unanswered questions. Do not express a coverage
   percentage without a known denominator.
8. Try one impact lookup. Explain the affected component and related requirement/test
   with source references. Fix broken routes before handing off.

Update [project context](../context/PROJECT.md) with verified tool commands and
[architecture](../context/ARCHITECTURE.md) with boundaries. Setup itself does not
permit application edits or execution of consequential commands.

## Empty project

If there is no application yet, record an empty observed inventory and unknown
language/tool commands. Derive proposed requirements only from the user's brief and
label them proposed/inferred. Do not invent services, dependencies, tests, owners,
or a framework to make the ontology look complete. Setup may finish with explicit
unknowns; application design/build requires its own task.

## Contradictions and impact

When code, docs, and policy disagree, retain the conflicting source references and
scope. Do not choose the newest text automatically or overwrite an authoritative
owner's meaning. Ask for resolution only when the disagreement blocks the task.
For a proposed change, traverse relevant incoming and outgoing dependencies, API/data
flows, constraints, and verification edges. Confirm the predicted impact in source;
record uninspected boundaries. This is bounded change-impact analysis, not a promise
that every affected component was found.
