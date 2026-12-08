# ADR-024: icm-setup is its own mode for an existing project

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-024 | New Mode 9 `icm-setup` (Start stage, batches I1 to I5) for existing projects with no, partial or outdated ICM setup, separate from `new-project` | `new-project` assumes an empty repo and writes product docs first; an existing project needs its memory derived from its own docs and code, merges into files it already has, and no PRD. Owner asked for it on 2026-12-03 |
