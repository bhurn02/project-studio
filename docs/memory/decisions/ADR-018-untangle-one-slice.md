# ADR-018: Untangle moves one test-pinned slice per batch

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-018 | Untangle changes one slice per batch, only after characterization tests pin its behavior; no pin means the slice is rated Leave; a failure reverts the slice. S0 is read-only like `audit` (D-013). The mode never quotes a success rate | Big existing projects must not break; success is measured by the pinned tests, not a promise |
