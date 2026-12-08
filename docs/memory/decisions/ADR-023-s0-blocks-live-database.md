# ADR-023: backend S0 blocks slices that can reach a real database

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-023 | `backend` S0 blocks every slice when tests can reach a real database, until S1 approves a test database plan; slices that touch a project's protected areas are rated Leave (protected) unless the owner scopes them in S1 | Characterization tests run real code paths; on a project whose tests fall back to `.env`, they would hit a live database. Project rules beat the mode (rule 6) |
