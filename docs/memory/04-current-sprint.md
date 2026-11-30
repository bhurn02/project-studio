# project-studio current sprint

**Updated:** 2026-12-01 09:28:54
**Branch:** main · **Latest release tag:** v1.0.1 (README changes after it are on main only)

## Done so far

- 2026-11-30: extracted from the owner's personal skills repo into this standalone public repo (MIT). Private paths removed, Linux and macOS fixes, `.gitattributes` for LF.
- 2026-11-30: added `scripts/rules_scan.py` (cross-platform rules scan and `--self` package check), the "Missing companion skills" fallback table in `SKILL.md`, and CI on Ubuntu, Windows and macOS.
- 2026-11-30: tagged v1.0.0 and v1.0.1. Removed the rules_scan demo GIF from the README (it showed a helper script, not the skill).
- 2026-12-01: README rewritten (commit 017854d): hero for anyone with an idea plus the developer pitch, first-person "Why I built this" with verified proof points, roadmap section.
- 2026-12-01: the repo follows its own ICM workflow: `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` from the scaffold template, `docs/memory/01` to `05`, `.graphifyignore` and `.code-review-graphignore`, code-review-graph installed for Claude Code (local `.mcp.json`, hooks), first graphs built. Graph outputs and `.mcp.json` are git-ignored.
- 2026-12-01: CI trimmed to Ubuntu and Windows (D-010); macOS runner had stalled in the queue. `rules_scan.py --self` now checks only files git would publish.

- 2026-12-01 09:28:54: roadmap items 1 to 3 built (work laptop, not yet released). `SKILL.md` description rewritten by lifecycle stage (882/1023, D-011). New Mode 6 `audit` (`references/audit.md`, batches A1 to A3, findings only, D-013). New Mode 7 `docs` (`references/docs.md`, batches D1 to D4, README vibes, guides, SOPs, manual; workflow bundled from the private readme-studio and manual-studio skills, D-012). Intake, resume batch IDs, wrap-up, `ux-flow.md` and `ui-chains.md` hand-offs, README modes, flow diagram, companion table and roadmap updated. Neither new mode has had a real run yet.

## Next steps (in order)

1. **Next session: `backend` mode.** Owner's note on direction: it can be opinionated (SOLID, DRY, KISS, YAGNI, layering), or it can mainly read what the earlier modes produced (PRD, user journey, ADRs, audit report) and derive the domain model and API contracts from them. Settle that in the brainstorming session the backlog calls for, before any design. Description has about 140 characters left for it.
2. Release the audit and docs modes: a real run of each on a small sample app (also covers the viewport audit item below), then fold them into the v1.0.2 notes or tag v1.1.0, since they add modes. The launch plan's v1.0.2 notes (on the personal laptop) predate them.
3. Launch prep (owner, tonight, personal laptop), from `.claude/launch/launch-plan.md` section 4:
   - GitHub Release v1.0.2 (notes drafted in the plan, section 7)
   - 1280x640 social preview image
   - Run `scripts/viewport_audit.py` once on a small sample app, so the README's audit claim rests on a real run
   - Enable GitHub Discussions; one issue per roadmap item; pin the repo on the owner's profile
4. Quiet launch (plan section 6): awesome-list and directory PRs, one Reddit post, then Threads, an Instagram carousel and Facebook groups. Every post is a draft until the owner approves it word for word.
5. Owner decision: commit the newly installed `launch`, `directory-submissions` and `social` skills in the owner's personal skills repo, or leave them untracked.

## Owner context

Senior developer with a day job, introvert, active on Threads, Facebook and Instagram (not X or LinkedIn). Work in small evening or weekend steps: Claude drafts, the owner approves.
