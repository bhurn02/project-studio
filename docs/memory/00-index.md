# 00 Memory Index (always loaded)

**Updated:** 2026-12-08 18:21:51 (launch traction and directories)
**How it works:** like a skill. This file and `03-rules.md` load every session through `CLAUDE.md`. The index files below hold one line per item; detail files open only when the task touches them.

## Files

| File | Holds | Read when |
|---|---|---|
| [01-architecture.md](01-architecture.md) | Overview, surfaces, module map | Adding, moving or connecting modules |
| [02-decisions.md](02-decisions.md) | ADR index with Status and Target, files in `decisions/` | Changing behavior or structure; starting a batch (search `queued`) |
| [03-rules.md](03-rules.md) | Engineering rules and the pre-commit gate | Always loaded |
| [04-current-sprint.md](04-current-sprint.md) | Active goals, open items, one line per finished task | Session start, before any change |
| [05-backlog.md](05-backlog.md) | Future work by priority | Picking the next task; deferring work |
| `log/YYYY-MM.md` | Batch-level work detail | A sprint line links there |
| `archive/` | Closed sprints and finished runs | History questions only |

## Now

- **Active:** Mode 10 `launch` now fact-checks live traction and chains directory and community drafts (ADR-035). Not committed yet.
- **Queued decisions:** none
- **Open items:** 6 in `04-current-sprint.md` (next steps 0 to 5)

## Conventions

- **Test data:** none yet (this repo is the skill package, not a data app)
- **Gate:** `python scripts/rules_scan.py --self`, then `python scripts/icm_check.py --strict`

## Writing memory

- **Layers:** index files stay short (00 and 03 under 6 KB, 01, 02, 04, 05 under 10 KB); a line that needs more than one line becomes a link to a detail file.
- **Decisions:** new file `decisions/ADR-YYYYMMDD-<slug>.md` plus one row in `02-decisions.md`. Statuses are in that index.
- **Wrap-up:** update Now, set ADR statuses that shipped, one line per finished task in the sprint with detail in `log/`, move a finished sprint to `archive/` when the sprint file would pass its cap, then `icm_check.py --strict` and the graph rebuild.
