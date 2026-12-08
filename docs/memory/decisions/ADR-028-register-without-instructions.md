# ADR-028: Register code-review-graph with --no-instructions, after saying what it writes

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-028 | `icm-setup` registers code-review-graph with `--no-instructions` and tells the user what the install writes before running it: `.claude/settings.json` hooks, `.claude/skills/`, a git pre-commit block, MCP files with an absolute `cwd` (recommend git-ignoring them), and for Cursor user-level hooks in `~/.cursor` (offer `--no-hooks`) | Found by a real install on 2026-12-03: without the flag it appends to CLAUDE.md and creates AGENTS.md and .cursorrules; its `--dry-run` lists those even with the flag. The Cursor hooks run in every workspace, so they need an explicit yes |
