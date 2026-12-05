# Native testing

Discover commands from manifests, CI, and existing docs; record their provenance.
Run focused checks first, followed by required broader checks. Add regression tests
when they capture meaningful behavior, not merely mirror implementation syntax.

Check negative cases and recovery for consequential changes. For a pure documentation
change, link/reference checks may be sufficient. Record skipped/unavailable checks and
why. Separate an environment problem from an implementation failure. Protect test
semantics; a repair must not erase the failing requirement to achieve a green result.
