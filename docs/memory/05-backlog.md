# project-studio backlog and roadmap

**Updated:** 2026-12-01 15:56:40

Goal: one skill that covers a project at any stage, from the first idea to the public release, for developers who code well but never learned product, UX, design and documentation practice, and for non-developers who start from an idea.

| Planned | What it adds | Notes |
|---|---|---|
| Cross-mode orchestration | Intake reads the project backlog and shows the top open deliverables before proposing a mode; a project roadmap block in the ledger; a feature track (PRD, `backend`, UI states, one gate); blocked modes reported with their rule; a deferred closing-audit state | Found in a real brownfield run on 2026-12-01. Causes, fixes and a replay check: `docs/specs/cross-mode-orchestration/gap-and-fixes.md` |
| `launch` mode | Positioning from what the repo proves, release notes, directory submissions, launch posts; every post a draft until approved | The project-studio launch itself is the trial run; turn `.claude/launch/launch-plan.md` (personal laptop) into `references/launch.md` |

Shipped on main (2026-12-01, unreleased): `audit` mode (`references/audit.md`) and `docs` mode (`references/docs.md`), plus the lifecycle-stage description (D-011). Built on the work laptop, uncommitted: `backend` mode (`references/backend.md`, `scripts/layer_check.py`, D-015 to D-021).

Later ideas for `backend`, not scheduled: `layer_check.py` starters for plain PHP and Python; a `--changed` option so a slice batch checks only its own files.

Constraint: the `SKILL.md` description is at the count `rules_scan.py --self` prints. `launch` still needs one "Stage: `mode` does X" clause of about 70 to 100 characters.
