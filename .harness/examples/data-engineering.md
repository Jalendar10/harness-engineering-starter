# Data engineering setup example

Inspect model definitions, schemas, transformations, orchestration, and test contracts.
Map source-to-transformation-to-output lineage, including grain, units, keys, freshness,
PII handling, and business definitions. Distinguish intended semantics from observed
SQL behavior. Unknown definitions require an owner, not an invented interpretation.
Use authorized fixtures or read-only samples; setup does not authorize production
queries, table scans, resets, or migrations. Verify schema and meaning at output boundaries.
