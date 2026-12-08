# ADR-022: A ledger holds one active run; park or finish before another mode

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-022 | A ledger holds one active run at the top of `## project-studio`; starting a different mode over an unfinished run asks to finish or park it, and parked or finished runs move, unchanged, under `### Parked run` or `### Earlier run`. Resume continues the active run, then offers the parked one | Projects run several modes over time (for example `baseline-ui` B3 still open when `backend` starts); before this, a second mode had no defined place in the ledger |
