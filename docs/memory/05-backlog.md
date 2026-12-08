# project-studio backlog and roadmap

**Updated:** 2026-12-08 18:21:51 (launch traction and directories)

Goal: one skill that covers a project at any stage, from the first idea to the public release, for developers who code well but never learned product, UX, design and documentation practice, and for non-developers who start from an idea.

| Planned | What it adds | Notes |
|---|---|---|
| Cross-mode orchestration | Intake reads the project backlog and shows the top open deliverables before proposing a mode; a project roadmap block in the ledger; a feature track (PRD, `backend`, UI states, one gate); blocked modes reported with their rule; a deferred closing-audit state | Found in a real brownfield run on 2026-12-01. Causes, fixes and a replay check: `docs/specs/cross-mode-orchestration/gap-and-fixes.md` |

Shipped on main (2026-12-01, unreleased): `audit` mode (`references/audit.md`) and `docs` mode (`references/docs.md`), plus the lifecycle-stage description (D-011). Built on the work laptop, uncommitted: `backend` mode (`references/backend.md`, `scripts/layer_check.py`, D-015 to D-021).

Later ideas for `backend`, not scheduled: `layer_check.py` starters for plain PHP and Python; a `--changed` option so a slice batch checks only its own files.

Written 2026-12-08, not yet run: `launch` mode (`references/launch.md`, ADR-034, ADR-035). L2 checks live traction. L4 adds directory and community drafts and does not submit them. The description is 855 of 1023 characters. The trial run on this repo is still open.
