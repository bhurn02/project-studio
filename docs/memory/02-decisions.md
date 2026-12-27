# project-studio Decisions (index)

**Updated:** 2026-12-27 21:22:19 (component rules for UI modes)
**Read when:** before changing behavior, structure or a rule; before starting a batch (search the Status column for `queued`).
**Detail:** one file per decision in `decisions/`. Open only the rows the task touches.

ADR-006 is `superseded by ADR-031`: the total exclusion is no longer the rule. Every other row is `accepted` because the current tree already contains it. None are `queued`. Dates the sprint names come from `04-current-sprint.md`. A date the sprint never names is the source file's Updated day, 2026-12-04.

**Status vocabulary:** `proposed` · `accepted` (in force, nothing pending) · `queued` (accepted, not built; Target names the batch or backlog id, and the row is listed in `00-index.md` "Now") · `built <commit>` · `superseded by <ADR id>` · `rejected`.

| ADR | Date | Title | Status | Target |
|---|---|---|---|---|
| [ADR-001](decisions/ADR-001-standalone-public-repo.md) | 2026-12-04 | Standalone public repo, MIT, SKILL.md at the root | accepted | |
| [ADR-002](decisions/ADR-002-optional-companion-fallbacks.md) | 2026-12-04 | Every companion skill is optional, with an inline fallback | accepted | |
| [ADR-003](decisions/ADR-003-rules-scan-python.md) | 2026-12-04 | Rules scan is Python, standard library only | accepted | |
| [ADR-004](decisions/ADR-004-ci-ubuntu-windows.md) | 2026-12-04 | CI runs the self-check on Ubuntu and Windows | accepted | |
| [ADR-005](decisions/ADR-005-lf-line-endings.md) | 2026-12-04 | LF line endings enforced by .gitattributes | accepted | |
| [ADR-006](decisions/ADR-006-ui-ux-pro-max-excluded.md) | 2026-12-04 | ui-ux-pro-max excluded from every chain | superseded by ADR-031 | |
| [ADR-007](decisions/ADR-007-no-hero-gif.md) | 2026-12-04 | No hero GIF until a real intake is recorded | accepted | |
| [ADR-008](decisions/ADR-008-public-copy-claims.md) | 2026-12-04 | Public copy claims only what a repo or ledger proves | accepted | |
| [ADR-009](decisions/ADR-009-quiet-launch-channels.md) | 2026-12-04 | Quiet written launch for v1; no X, LinkedIn, Product Hunt, or Show HN | accepted | |
| [ADR-010](decisions/ADR-010-drop-macos-ci.md) | 2026-12-01 | Drop macOS from CI | accepted | |
| [ADR-011](decisions/ADR-011-description-by-lifecycle-stage.md) | 2026-12-01 | SKILL.md description is organized by lifecycle stage | accepted | |
| [ADR-012](decisions/ADR-012-docs-mode-self-contained.md) | 2026-12-01 | docs mode carries its workflow in references/docs.md | accepted | |
| [ADR-013](decisions/ADR-013-audit-write-boundary.md) | 2026-12-01 | audit writes only the report, the ledger, and .audit/ screenshots | accepted | |
| [ADR-014](decisions/ADR-014-modes-read-earlier-modes.md) | 2026-12-04 | Modes read earlier documents; the code settles disagreements | accepted | |
| [ADR-015](decisions/ADR-015-backend-one-mode-two-tracks.md) | 2026-12-01 | backend is one mode with New and Untangle tracks | accepted | |
| [ADR-016](decisions/ADR-016-ports-and-adapters.md) | 2026-12-01 | backend shape is ports and adapters | accepted | |
| [ADR-017](decisions/ADR-017-record-decisions-not-dictate.md) | 2026-12-01 | Record each structural decision in a principles record and ADRs | accepted | |
| [ADR-018](decisions/ADR-018-untangle-one-slice.md) | 2026-12-01 | Untangle moves one test-pinned slice per batch | accepted | |
| [ADR-019](decisions/ADR-019-public-backend-companions.md) | 2026-12-01 | backend companions are public skills, each with a fallback | accepted | |
| [ADR-020](decisions/ADR-020-layer-check-script.md) | 2026-12-01 | layer_check.py enforces a committed .layers.json | accepted | |
| [ADR-021](decisions/ADR-021-scaffold-use-cases.md) | 2026-12-01 | Next.js scaffold routes server writes through use cases | accepted | |
| [ADR-022](decisions/ADR-022-ledger-one-active-run.md) | 2026-12-01 | A ledger holds one active run; park or finish before another mode | accepted | |
| [ADR-023](decisions/ADR-023-s0-blocks-live-database.md) | 2026-12-01 | backend S0 blocks slices that can reach a real database | accepted | |
| [ADR-024](decisions/ADR-024-icm-setup-mode.md) | 2026-12-03 | icm-setup is its own mode for an existing project | accepted | |
| [ADR-025](decisions/ADR-025-icm-setup-never-moves-docs.md) | 2026-12-03 | icm-setup never moves or rewrites the project's docs | accepted | |
| [ADR-026](decisions/ADR-026-ast-only-graphs.md) | 2026-12-03 | Graphs are built with code-review-graph build and graphify update only | accepted | |
| [ADR-027](decisions/ADR-027-icm-check-defines-outdated.md) | 2026-12-03 | icm_check.py defines outdated, and CI runs it --strict | accepted | |
| [ADR-028](decisions/ADR-028-register-without-instructions.md) | 2026-12-03 | Register code-review-graph with --no-instructions, after saying what it writes | accepted | |
| [ADR-029](decisions/ADR-029-never-read-memory-bank.md) | 2026-12-03 | Never read a memory-bank/ folder | accepted | |
| [ADR-030](decisions/ADR-030-mode-named-icm-setup.md) | 2026-12-03 | Mode 9 is named icm-setup | accepted | |
| [ADR-031](decisions/ADR-031-mockup-candidate-amends-006.md) | 2026-12-03 | ui-ux-pro-max may propose one labeled mockup candidate | accepted | |
| [ADR-032](decisions/ADR-032-mockups-optional-batch.md) | 2026-12-03 | Mockups are an optional batch, not a new mode | accepted | |
| [ADR-033](decisions/ADR-033-populated-data-gate.md) | 2026-12-04 | The final UI gate needs a populated capture plus the Empty capture | accepted | |
| [ADR-034](decisions/ADR-034-launch-mode.md) | 2026-12-08 | launch is Mode 10, with two target types and draft-only promotion | accepted | |
| [ADR-035](decisions/ADR-035-launch-traction-and-directories.md) | 2026-12-08 | launch L2 checks live traction; L4 adds directory and community drafts | accepted | |
| [ADR-20261227](decisions/ADR-20261227-component-rules.md) | 2026-12-27 | UI modes follow five component rules, not full SOLID | accepted | |
