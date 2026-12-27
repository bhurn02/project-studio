# project-studio current sprint

**Updated:** 2026-12-27 21:22:19 (component rules for UI modes)
**Branch:** main · **Latest release tag:** v1.0.1 (README changes after it are on main only)

## Done so far

- 2026-11-30: extracted from the owner's personal skills repo into this standalone public repo (MIT). Private paths removed, Linux and macOS fixes, `.gitattributes` for LF.
- 2026-11-30: added `scripts/rules_scan.py` (cross-platform rules scan and `--self` package check), the "Missing companion skills" fallback table in `SKILL.md`, and CI on Ubuntu, Windows and macOS.
- 2026-11-30: tagged v1.0.0 and v1.0.1. Removed the rules_scan demo GIF from the README (it showed a helper script, not the skill).
- 2026-12-01: README rewritten (commit 017854d): hero for anyone with an idea plus the developer pitch, first-person "Why I built this" with verified proof points, roadmap section.
- 2026-12-01: the repo follows its own ICM workflow: `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` from the scaffold template, `docs/memory/01` to `05`, `.graphifyignore` and `.code-review-graphignore`, code-review-graph installed for Claude Code (local `.mcp.json`, hooks), first graphs built. Graph outputs and `.mcp.json` are git-ignored.
- 2026-12-01: CI trimmed to Ubuntu and Windows (D-010); macOS runner had stalled in the queue. `rules_scan.py --self` now checks only files git would publish.

- 2026-12-01 09:28:54: roadmap items 1 to 3 built (work laptop, not yet released). `SKILL.md` description rewritten by lifecycle stage (882/1023, D-011). New Mode 6 `audit` (`references/audit.md`, batches A1 to A3, findings only, D-013). New Mode 7 `docs` (`references/docs.md`, batches D1 to D4, README vibes, guides, SOPs, manual; workflow bundled from the private readme-studio and manual-studio skills, D-012). Intake, resume batch IDs, wrap-up, `ux-flow.md` and `ui-chains.md` hand-offs, README modes, flow diagram, companion table and roadmap updated. Neither new mode has had a real run yet.

- 2026-12-01 10:23:56: `backend` mode (Mode 8) built on the work laptop, uncommitted, not released. Brainstormed with the owner first; design at `docs/superpowers/specs/2026-12-01-backend-mode-design.md` (owner picked one mode with New and Untangle tracks, D-015 to D-021; owner then asked to complete it without further questions, so the builder check was skipped). New `references/backend.md`, `scripts/layer_check.py` (tested on Next.js, Laravel and .NET fixtures), `docs/demo/layers/` CI fixture, CI step. Edited `SKILL.md` (description clause, Mode 8, companions, fallbacks, gate, finish), `intake.md`, `audit.md` (Backend structure area), `gate-and-wrap-up.md`, `new-project.md` (N5 offers `backend`), `ui-chains.md` (B0), `scaffold-templates.md` (D-021), README. No real run yet.

- 2026-12-01 10:40:01: before first use on an existing project, added D-022 (a ledger with an unfinished run of another mode: finish or park it; `### Parked run` and `### Earlier run`; resume continues the active run, then offers the parked one) and D-023 (`backend` S0 blocks slices while tests can reach a real database, and rates slices in protected areas Leave (protected) unless the owner scopes them). Edited `intake.md` 4a, `gate-and-wrap-up.md` Resume, `SKILL.md` intake step 5, `backend.md` S0 and S2.n.

- 2026-12-01 15:56:40: gap found on a real brownfield run: the skill ran three UI modes while the project's largest deliverable (an offline sync feature needing `backend`) sat in its backlog unnamed. Written up in `docs/specs/cross-mode-orchestration/gap-and-fixes.md` and added to the backlog. Fix in a separate session.

- 2026-12-03 08:43:28: new Mode 9 `icm-setup` for existing projects with no, partial or outdated ICM setup (D-024 to D-028): `references/icm-setup.md` (I1 assess and plan gate, I2 tools, I3 memory from doc folders, I4 rules and ignore files, I5 AST-only graphs and hand-off), `scripts/icm_check.py` (read-only state report, `--strict` in CI). Edited `SKILL.md` (description 1021/1023, scope, bundled files, intake, Mode 9, gate, finish), `intake.md`, `gate-and-wrap-up.md`, README, CI. Tested `icm_check.py` and a sample icm-setup run on a scratch project; no real-project run yet.

- 2026-12-03 09:08:33: owner review of the new mode. Renamed `adopt` to `icm-setup` (D-030). The mode never reads a pre-ICM `memory-bank/` folder and keeps it out of both graphs (D-029). Made explicit that the only Cursor rule it writes is `.cursor/rules/icm-memory.mdc`, never a root `.cursorrules`. Committed and pushed to main.

- 2026-12-03 13:35:13: optional mockup batch for `baseline-ui` (BM, after B0) and `redesign` (RM, new world and look only, opening with Recompose), D-031 and D-032. Two to four candidate looks (`frontend-design` A and B, one labeled `ui-ux-pro-max` candidate C, or a third `frontend-design` direction when it is missing) rendered as offline HTML on one real screen plus a kit strip, audited with `viewport_audit.py`, picked by the user at an approval gate (mix and fresh rounds capped), locked in `docs/<slug>/mockups/DIRECTION.md`, then applied to every screen by B1 or R1 and checked in B3 or R3. New `references/mockups.md`; edited `SKILL.md` (description 1019/1023, ui-ux-pro-max paragraph, bundled files, companions, fallbacks, Modes 2 and 3 tables, Finish), `ui-chains.md`, `intake.md` (evidence row, second-round questions, ledger line), `gate-and-wrap-up.md` (resume IDs, ADR example), README. No real run yet. README lists its install from github.com/nextlevelbuilder/ui-ux-pro-max-skill (MIT).

- 2026-12-04 10:28:54: populated data rule for the final UI gate (B3, R3, F2) and audit A2 (D-033). Before the viewport audit the run names the test data per route (period, filters, record) from a new ledger line `Test data:`, asking once and writing it when missing. Every data-driven route needs a populated capture plus the Empty capture; a route captured only empty fails the gate (in `audit` it becomes a finding). Screenshot review checks layout with real data: gaps between stacked panels, uneven columns, long tables pushing siblings. Edited `SKILL.md`, `gate-and-wrap-up.md` (step 0, step 2), `audit.md` (A2 step 0, step 2), `intake.md` (ledger template). No real run yet.

- 2026-12-08 17:54:05: flat memory split into the layered layout (detail in `log/2026-12.md`). Added `00-index.md`. Moved 33 decision rows verbatim into `decisions/ADR-001` to `ADR-033` (0 source lines missing). ADR-006 is `superseded by ADR-031`; the rest are `accepted`; none are `queued`. `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` now load `00-index.md` and `03-rules.md`.

- 2026-12-08 18:01:00: Mode 10 `launch` (ADR-034). `references/launch.md` with L1 to L4 for an open-source Git project or a web app. Wired into `SKILL.md` (description 855/1023), `intake.md`, `gate-and-wrap-up.md`, and `README.md`. No real run yet. Posts and the GitHub Release stay drafts until approved.

- 2026-12-08 18:21:51: Mode 10 L2 now fetches stars, forks, downloads, and external use, and removes a popularity claim those counts do not support (ADR-035). L4 chain is `launch`, `directory-submissions`, `community-marketing`, `social`, `copy-editing`, `stop-slop`. Directory rows and posts stay drafts. Description unchanged. No real run yet.

- 2026-12-27 21:22:19: component rules for `baseline-ui` and `redesign`, with an `audit` check (ADR-20261227, `references/ui-chains.md`). `refine` only logs violations. No real run yet.

## Next steps (in order)

0. Run `icm-setup` once on a real existing project (Claude Code and Cursor), then fix what that run finds before tagging. Note for that run: the test install of code-review-graph for Cursor on 2026-12-03 added user-level hooks to `~/.cursor/hooks.json`.

1. **Owner review of `backend`:** check the calls in the design doc section 15 (batch letter S, output paths, Light vs Full proposed in S1, `layer_check.py`, the scaffold rule change D-021), then commit and push (ask first).
2. Release the audit, docs and backend modes: a real run of each on a small sample app (backend: New on a fresh Next.js + Supabase app with the contract suite on two adapters, Untangle on a small app with SQL in its controllers; also covers the viewport audit item below), then tag v1.1.0, since they add modes. The launch plan's v1.0.2 notes (on the personal laptop) predate them.
3. Launch prep (owner, tonight, personal laptop), from `.claude/launch/launch-plan.md` section 4:
   - GitHub Release v1.0.2 (notes drafted in the plan, section 7)
   - 1280x640 social preview image
   - Run `scripts/viewport_audit.py` once on a small sample app, so the README's audit claim rests on a real run
   - Enable GitHub Discussions; one issue per roadmap item; pin the repo on the owner's profile
4. Quiet launch (plan section 6): awesome-list and directory PRs, one Reddit post, then Threads, an Instagram carousel and Facebook groups. Every post is a draft until the owner approves it word for word.
5. Owner decision: commit the newly installed `launch`, `directory-submissions` and `social` skills in the owner's personal skills repo, or leave them untracked.

## Owner context

Senior developer with a day job, introvert, active on Threads, Facebook and Instagram (not X or LinkedIn). Work in small evening or weekend steps: Claude drafts, the owner approves.
