# project-studio: repo instructions

This repo is the project-studio agent skill (`SKILL.md`, `references/`, `scripts/`). It is public: github.com/bhurn02/project-studio. Edit it here; this folder is also the live skill loaded through `~/.claude/skills/project-studio`.

## Start every session here

Read these before doing anything, then continue from the sprint file:

1. `docs/memory/04-current-sprint.md`: where we left off and the next steps
2. `docs/memory/05-roadmap.md`: planned modes
3. `docs/memory/02-decisions.md`: decisions already made
4. `.claude/launch/launch-plan.md` and `.claude/product-marketing-context.md` (git-ignored, local only): launch plan, positioning, and the only claims we may make publicly

## Rules

- Public repo: never name the owner's private projects or employer, and never write their paths, in any tracked file. Private context stays in `.claude/` (ignored).
- No em or en dashes anywhere. Timestamps are `YYYY-MM-DD HH:mm:ss` from the shell.
- Before every commit: `python scripts/rules_scan.py --self` must print `rules scan: clean`.
- Ask before pushing, publishing a release, or posting anything outside this machine.
- Update `docs/memory/04-current-sprint.md` at the end of every session.
