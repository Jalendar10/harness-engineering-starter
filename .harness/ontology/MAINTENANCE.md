# Maintain the graph

Trigger: changes to a cited source, domain definition, interface, test, dependency,
ownership, or policy; or evidence that a retrieved fact is stale.

1. Identify affected records through source references and adjacent edges.
2. Mark uncertain old records stale before using them for a consequential decision.
3. Reinspect the changed owner. Update meaning, conditional edges, and evidence.
4. Preserve IDs through renames; retire removed concepts with a reason and replacement
   when one exists. Remove or retire invalid edges instead of leaving dangling endpoints.
5. Check both directions of impact: changed implementation may invalidate proof; changed
   requirement may invalidate implementation. Reverify affected behavior when needed.
6. Update lineage and handoff. Do not regenerate unrelated domains or treat the graph
   as an authority above the source.

Recurring drift may justify a project-native check; do not add a graph service by default.

Contradiction handling: record both claims, their scopes, sources, and current trust
states. Do not erase one as a cleanup operation. Resolve through the canonical source
or legitimate owner, then mark the superseded claim and update dependent records.
