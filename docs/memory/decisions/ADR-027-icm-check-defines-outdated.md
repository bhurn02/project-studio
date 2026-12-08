# ADR-027: icm_check.py defines outdated, and CI runs it --strict

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-027 | `scripts/icm_check.py` (standard library, read only) defines "outdated" against the templates; CI runs it with `--strict` on this repo | A checkable definition of none, partial, outdated and current, instead of the agent's judgment; the repo proves its own setup stays current |
