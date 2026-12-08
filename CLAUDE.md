# project-studio Engineering & ICM Memory Workflow

This repo is the project-studio agent skill (`SKILL.md`, `references/`, `scripts/`). It is public: github.com/bhurn02/project-studio. Edit it here; this folder is also the live skill loaded through `~/.claude/skills/project-studio`.

## Mandatory Knowledge Graph Search Protocol
Before using `Read`, `Grep`, `Glob`, or `Bash` to explore the codebase:
1. **Sub-second Symbol & Impact Lookups:** Use `code-review-graph` MCP tools (`query_graph_tool`, `get_impact_radius_tool`, `semantic_search_nodes_tool`) to trace function callers, references, and blast radius.
2. **Macro Architecture & Communities:** Run `graphify query "<question>"` via Bash for community relationships, cross-file dependencies, or paths between references (`graphify path "<A>" "<B>"`).

## Required Context & Documentation Hierarchy
Read the active project memory before modifying anything, then continue from the sprint file:

### 1. ICM Memory & Rules
@docs/memory/00-index.md
@docs/memory/03-rules.md

Before the first change of a session, read `docs/memory/04-current-sprint.md` and search `docs/memory/02-decisions.md` for `queued`. Read `docs/memory/01-architecture.md` and `docs/memory/05-backlog.md` when the task touches structure or priorities, then open only the detail files (`decisions/`, `log/`) the task needs. `graphify-out/GRAPH_REPORT.md` (if present) for graph context.

### 2. Product Specifications
- `SKILL.md` and `references/*.md` are the product: the skill's instructions.
- `README.md` is the public pitch; it may only claim what the repo or a ledger proves.
- `.claude/launch/launch-plan.md` and `.claude/product-marketing-context.md` (git-ignored, local only): launch plan, positioning, and the approved public claims.

## Engineering & Architectural Guardrails
- Strictly follow `docs/memory/03-rules.md` before changing any file.
- **Protected areas:** the `SKILL.md` frontmatter (description must stay under 1,024 characters) and `docs/demo/page.html` (an intentional rule-breaking fixture that CI must keep failing).
- **Privacy:** public repo. Never name the owner's private projects or employer, and never write their paths, in any tracked file. Private context stays in `.claude/` (ignored).
- **Style:** no em dashes (U+2014) or en dashes (U+2013) anywhere. Timestamps are `YYYY-MM-DD HH:mm:ss` from the shell.
- **Outward actions:** ask before pushing, tagging a release, opening issues or pull requests, or posting anything outside this machine.

## Mission & Definition of Done
- Execute tasks aligned with `docs/memory/04-current-sprint.md`.
- Done means: `python scripts/rules_scan.py --self` prints `rules scan: clean`, CI is green on Ubuntu and Windows after the push, and memory is updated.

## Session Wrap-Up Protocol
Before completing any task or making a git commit, execute in order:
1. Update core memory files in `docs/memory/`:
   - Record completed items and active progress in `04-current-sprint.md`.
   - Log new design choices in `02-decisions.md`.
   - Update structural changes in `01-architecture.md`.
2. Run codebase graph updates at the repo root:
   - `code-review-graph build`
   - `graphify update .`

**Performance Rule:** NEVER run full graph updates during active work. Only run them once during the final wrap-up step.
