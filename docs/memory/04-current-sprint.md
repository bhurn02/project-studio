# project-studio current sprint

**Updated:** 2026-12-01 00:26:44
**Branch:** main · **Latest release tag:** v1.0.1 (README changes after it are on main only)

## Done so far

- 2026-11-30: extracted from the owner's personal skills repo into this standalone public repo (MIT). Private paths removed, Linux and macOS fixes, `.gitattributes` for LF.
- 2026-11-30: added `scripts/rules_scan.py` (cross-platform rules scan and `--self` package check), the "Missing companion skills" fallback table in `SKILL.md`, and CI on Ubuntu, Windows and macOS.
- 2026-11-30: tagged v1.0.0 and v1.0.1. Removed the rules_scan demo GIF from the README (it showed a helper script, not the skill).
- 2026-12-01: README rewritten (commit 017854d): hero for anyone with an idea plus the developer pitch, first-person "Why I built this" with verified proof points, roadmap section.
- 2026-12-01: the repo follows its own ICM workflow: `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` from the scaffold template, `docs/memory/01` to `05`, `.graphifyignore` and `.code-review-graphignore`, code-review-graph installed for Claude Code (local `.mcp.json`, hooks), first graphs built. Graph outputs and `.mcp.json` are git-ignored.
- 2026-12-01: CI trimmed to Ubuntu and Windows (D-010); macOS runner had stalled in the queue. `rules_scan.py --self` now checks only files git would publish.

## Next steps (in order)

1. Push this `docs/memory/` and `CLAUDE.md` commit (owner approval).
2. Launch prep, from `.claude/launch/launch-plan.md` section 4:
   - GitHub Release v1.0.2 (notes drafted in the plan, section 7)
   - 1280x640 social preview image
   - Run `scripts/viewport_audit.py` once on a small sample app, so the README's audit claim rests on a real run
   - Enable GitHub Discussions; one issue per roadmap item; pin the repo on the owner's profile
3. Quiet launch (plan section 6): awesome-list and directory PRs, one Reddit post, then Threads, an Instagram carousel and Facebook groups. Every post is a draft until the owner approves it word for word.
4. Owner decision: commit the newly installed `launch`, `directory-submissions` and `social` skills in the owner's personal skills repo, or leave them untracked.

## Owner context

Senior developer with a day job, introvert, active on Threads, Facebook and Instagram (not X or LinkedIn). Work in small evening or weekend steps: Claude drafts, the owner approves.
