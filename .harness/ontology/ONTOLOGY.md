# Project ontology

A small semantic map of this project, grounded in its own evidence. It helps answer:
what a concept means, where it is implemented, what it depends on, what constrains
it, and which evidence supports a proposed change. It is not a database requirement.

Start with [discovery](DISCOVERY.md) and the [record schema](SCHEMA.md).
Canonical registers: [entities](ENTITIES.md), [relationships](RELATIONSHIPS.md),
[domain meaning](DOMAIN.md), [constraints](CONSTRAINTS.md), and [lineage](LINEAGE.md).
Use [maintenance](MAINTENANCE.md) when source changes or evidence becomes stale.

Only retrieve the entities affected by the current goal and relevant neighboring
relationships. Source code and authoritative business decisions outrank a derived
ontology. Missing relationships mean coverage is unknown, not that no dependency exists.
