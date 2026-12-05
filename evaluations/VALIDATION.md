# Maintainer validation checklist

This repository contains no Python/JavaScript executables or custom agent runtime.
Use the existing coding agent, editor, Git, or approved external documentation tools.
Do not add a runner to execute these checks. CI may use an external link checker;
it is repository maintenance, not a dependency installed into user projects.

## Static inspection

1. Inspect the tracked tree; permit Markdown, declarative configuration, licenses,
   and necessary repository metadata, not custom executable implementation files.
2. Resolve local Markdown links and anchors, including the hidden .harness tree.
   Confirm source references and example links separately from external URL availability.
3. Check entrypoint size and routing: START is a map, not the entire library.
4. Check every workflow has trigger, inputs, steps, expected outputs, verification,
   iteration limits, and stop conditions. Verify shared budgets cannot be reset by phases.
5. Check ontology IDs, endpoint types, trust states, evidence fields, and source freshness.
   Structural validity is not factual accuracy or runtime proof.
6. Check templates cover the fields required by their canonical records/schema.
7. Check minimal and full install mappings. Omitted optional modules must leave no
   dangling local links; preserve licenses and target-owned files.
8. Search for obsolete instructions to run removed scripts or install kit runtimes.
   Historical migration references are allowed when clearly labeled.

## Setup and behavioral evaluation

Apply [the scenarios](SCENARIOS.md) with separate records for static walkthroughs,
controlled fixture applications, real agent runs, and comparative runs. A file-copy
simulation cannot certify that every coding agent follows SETUP correctly.
For repeated setup, compare hashes of existing rules, active task state, and unrelated
files, and verify the entrypoint reference occurs once.

## Release report

List changed, retained, and removed files. State exact checks performed and their
results. Mark cross-agent performance, semantic completeness, and token gains untested
unless actual evidence exists. Keep [the readiness checklist](READINESS.md) honest.
