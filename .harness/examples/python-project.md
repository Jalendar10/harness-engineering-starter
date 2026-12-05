# Python project setup example

Illustrative procedure, not a mandate to introduce Python.
Inspect pyproject.toml/setup files, lockfiles, CI, package entrypoints, and tests.
Determine the existing environment tool and supported versions. Record test/lint/type
commands from those sources; do not assume pytest or install packages automatically.
Trace one package operation to its requirement, data boundary, and meaningful test.
Mark inferred imports separately from proven runtime effects. Keep generated/build
artifacts out of discovery. Use the project's actual tools for verification.
