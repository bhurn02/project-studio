# Scaffold templates (Mode 1, Batch N3)

Modeled on a production project that runs the ICM memory workflow with graphify and code-review-graph. Replace every `<placeholder>`; delete the stack blocks that do not apply; never leave a placeholder or an unused block in the output. `<ts>` is the real `YYYY-MM-DD HH:mm:ss` timestamp from the shell.

`docs/memory/` in these templates is the default memory folder. When the project already keeps its memory in `documents/memory/`, `documentation/memory/` or `documentations/memory/` (the `memory folder` row of `icm_check.py`), write that path everywhere the templates say `docs/memory/`, including the `@` imports in `CLAUDE.md` and the Cursor rule. `memory-bank/` is never the memory folder.

Every template here follows the project rules: offline Tailwind CSS with zero CDN links, no em or en dashes, no purple or blue AI gradients, `YYYY-MM-DD HH:mm:ss` timestamps. Keep it that way when filling them in.

---

## CLAUDE.md

````markdown
# <Product> Engineering & ICM Memory Workflow

## Mandatory Knowledge Graph Search Protocol
Before using `Read`, `Grep`, `Glob`, or `Bash` to explore the codebase:
1. **Sub-second Symbol & Impact Lookups:** Use `code-review-graph` MCP tools (`query_graph_tool`, `get_impact_radius_tool`, `semantic_search_nodes_tool`) to trace function callers, data access, and blast radius.
2. **Macro Architecture & Communities:** Run `graphify query "<question>"` via Bash for community relationships, architectural dependencies, or cross-module paths (`graphify path "<A>" "<B>"`).

## Required Context & Documentation Hierarchy
Read the active project memory and specification files before modifying code:

### 1. ICM Memory & Code Rules (layered: index loaded, detail on demand)
@docs/memory/00-index.md
@docs/memory/03-rules.md

Before the first change of a session, read `docs/memory/04-current-sprint.md` and search `docs/memory/02-decisions.md` for `queued` and for the current task or batch. Read `docs/memory/01-architecture.md` and `docs/memory/05-backlog.md` when the task touches structure or priorities, then open only the detail files (`decisions/`, `architecture/`, `log/`) the task needs. A skill's "read the ledger only" rule never replaces these reads. `graphify-out/GRAPH_REPORT.md` (if present) for graph context.

### 2. Product Specifications
- `docs/<slug>/01-prd.md` (PRD v<version>)
- `docs/<slug>/02-delivery-plan.md` (phased delivery plan)
- `docs/<slug>/03-user-journey.md` (menu trees, transitions, containers, wireframes, five states per screen)
- `docs/<slug>/specs/` (one standalone spec per deliverable, indexed in PRD section 5.1; future-phase specs are tracked in `docs/memory/05-backlog.md`)
- `PRODUCT.md` and `DESIGN.md` (product truth and design system, once the UI work creates them)

## Engineering & Architectural Guardrails
- Strictly follow `docs/memory/03-rules.md` before generating any code.
<!-- stack: nextjs-supabase -->
- Server Actions and Route Handlers call use cases; only adapters use the Supabase client, and pages and components never import it. Permission checks live in the use cases, and Supabase Row-Level Security stays on every table as a second lock.
<!-- stack: php-mssql -->
- Parameterized queries only (`pdo_sqlsrv` prepared statements). No string-concatenated SQL.
<!-- stack: dotnet -->
- Parameterized queries only (EF Core or `SqlCommand` parameters). No string-concatenated SQL.
<!-- /stack -->
- **Protected areas:** <frozen layers or "none yet">. Keep them untouched unless a task explicitly scopes them.
- **UI & Styling Discipline:** Tailwind CSS is compiled locally (offline); zero external CDN links for scripts, styles, or fonts. Avoid em dashes (U+2014) and en dashes (U+2013) in prose and copy, avoid generic purple/blue AI gradients, and format currency, counts, and figures with `tabular-nums`.
- **Timestamps:** write `YYYY-MM-DD HH:mm:ss` in memory files, ADRs, and logs.

## Mission & Definition of Done
- Execute tasks strictly aligned with `docs/memory/04-current-sprint.md` and the active branch scope.
- Preserve architectural patterns and prevent breaking dependencies identified in the knowledge graph.
- Done means: the gate passes (<gate commands>), the change is verified in the running app, and memory is updated.

## Session Wrap-Up Protocol
Before completing any task or making a git commit, execute in order:
1. Update core memory files in `docs/memory/`:
   - `00-index.md` "Now": active work, queued decisions, conventions.
   - `04-current-sprint.md`: one line per finished batch or task; detail goes to `log/YYYY-MM.md`; finished runs and sprints move to `archive/`.
   - `02-decisions.md`: new decisions as `decisions/ADR-YYYYMMDD-<slug>.md` plus one index row; set `built <commit>` on rows that shipped.
   - `01-architecture.md`: structural changes in the matching `architecture/*.md`, and the module map when a module is added.
   - Check: `python <project-studio-dir>/scripts/icm_check.py --strict` (memory rows must be ok).
2. Run codebase graph updates at the project root:
   - `code-review-graph build`
   - `graphify update .`

**Performance Rule:** NEVER run full graph updates during active coding. Only run them once during the final wrap-up step.
````

Keep only the guardrail line between the `<!-- stack: ... -->` markers that matches the confirmed stack, and delete the markers.

Gate commands by stack: Next.js `npx tsc --noEmit · npm run lint · npm test · npm run build`; PHP `composer test` (or `vendor/bin/phpunit`) plus `php -l` on changed files; .NET `dotnet build · dotnet test`.

---

## .cursor/rules/icm-memory.mdc

````markdown
---
description: Combined Dual-Engine Graphify, Code-Review-Graph, and ICM Memory Workflow Rule
globs: "*"
alwaysApply: true
---

# Instruction
- Mandatory Knowledge Graph Search Protocol:
  Before using Read, Grep, Glob, or Bash to explore code:
  1. **Sub-second Symbol & Impact Lookups:** Use `code-review-graph` MCP tools (`query_graph_tool`, `get_impact_radius_tool`, `semantic_search_nodes_tool`) to trace function callers, data access, and blast radius.
  2. **Macro Architecture & Communities:** Run `graphify query "<question>"` for community relationships, architectural dependencies, or cross-module paths (`graphify path "<A>" "<B>"`).
- Standards: Review `03-rules.md` before generating code. <stack data-access rule, one line>

# Context
- `@docs/memory/00-index.md` (always: files, Now, conventions)
- `@docs/memory/03-rules.md`
- `@docs/memory/04-current-sprint.md`
- Index files read on demand: `docs/memory/01-architecture.md`, `docs/memory/02-decisions.md` (search `queued`), `docs/memory/05-backlog.md`; detail in `decisions/`, `architecture/`, `log/`.
- `@graphify-out/GRAPH_REPORT.md`

# Mission & Definition of Done
- Execute development tasks strictly aligned with the goals in `04-current-sprint.md`.
- Preserve architectural patterns and prevent breaking dependencies identified in the knowledge graph.
- Session Wrap-Up Protocol: Before completing any task or making a git commit, execute the following steps in order:
  1. Update core memory files in `docs/memory/`:
     * Update `00-index.md` "Now"; one line per batch in `04-current-sprint.md` with detail in `log/`.
     * New decisions as `decisions/ADR-YYYYMMDD-<slug>.md` plus a row in `02-decisions.md`; set `built <commit>` when shipped.
     * Structural changes in the matching `architecture/*.md`, and the module map in `01-architecture.md`.
  2. Run codebase graph updates:
     * `code-review-graph build`
     * `graphify update .`
- Performance Rule: NEVER run full graph updates during active coding sessions. Only run update commands at the project root during the final wrap-up step.
````

---

## Memory layout (layered, like a skill)

Index files hold one line per item and link to detail files. Only `00-index.md` and `03-rules.md` load every session; the rest open when the task needs them. `icm_check.py` enforces the caps and links.

| Layer | Files | Cap |
|---|---|---|
| Always loaded | `00-index.md`, `03-rules.md` (both `@`-imported in `CLAUDE.md`) | 6 KB each |
| Indexes, read at task start | `01-architecture.md`, `02-decisions.md`, `04-current-sprint.md`, `05-backlog.md` | 10 KB each |
| Detail, on demand | `decisions/ADR-YYYYMMDD-<slug>.md`, `architecture/<module>.md`, `log/YYYY-MM.md`, `archive/*.md` | none |

Rules: an index entry is one line; when it needs more, write the detail file and link it. Decision status is one of `proposed` · `accepted` (in force, nothing pending) · `queued` (accepted, not built; needs a Target, and appears under "Now" in `00-index.md`) · `built <commit>` · `superseded by <ADR id>` · `rejected`. ADR ids are date-based: `ADR-YYYYMMDD-<slug>` from the approval date, so parallel branches never claim the same number; a same-day, same-slug clash adds `a`, `b` after the date. Older `ADR-NNN` ids stay as they are. A scaffold starts with empty `decisions/`, `architecture/`, `log/` and `archive/` folders only when they get a first file.

---

## docs/memory/00-index.md

```markdown
# 00 Memory Index (always loaded)

**Updated:** <ts>
**How it works:** like a skill. This file and `03-rules.md` load every session through `CLAUDE.md`. The index files below hold one line per item; detail files open only when the task touches them.

## Files

| File | Holds | Read when |
|---|---|---|
| [01-architecture.md](01-architecture.md) | Overview, surfaces, module map to `architecture/*.md` | Adding, moving or connecting modules, routes, tables, shared libs |
| [02-decisions.md](02-decisions.md) | ADR index with Status and Target, files in `decisions/` | Changing behavior or structure; starting a batch (search `queued`) |
| [03-rules.md](03-rules.md) | Engineering rules and the pre-merge gate | Always loaded |
| [04-current-sprint.md](04-current-sprint.md) | Active goals, project-studio ledger (one line per batch), open items | Session start, before any change |
| [05-backlog.md](05-backlog.md) | Future work by priority | Picking the next task; deferring work |
| `log/YYYY-MM.md` | Batch-level work detail | A ledger row links there |
| `archive/` | Closed sprints and finished or superseded runs | History questions only |

## Now

- **Active:** <current task or batch, one line>
- **Queued decisions:** <ADR id title → target, one line each, or "none">
- **Open items:** <count> in `04-current-sprint.md`

## Conventions

- **Test data:** <the period, account or fixture checks must use, or "none yet">
- **Gate:** <gate commands>

## Writing memory

- **Layers:** index files stay short (00 and 03 under 6 KB, 01, 02, 04, 05 under 10 KB); a line that needs more than one line becomes a link to a detail file.
- **Decisions:** new file `decisions/ADR-YYYYMMDD-<slug>.md` plus one row in `02-decisions.md`, statuses as in the layout table.
- **Wrap-up:** update Now, set ADR statuses that shipped, one line per batch in the ledger with detail in `log/`, move finished runs and sprints to `archive/`, then `icm_check.py --strict` and the graph rebuild.
```

---

## docs/memory/01-architecture.md

```markdown
# <Product> Architecture

**Product:** <Product> · <one-line positioning from the PRD>
**Updated:** <ts> (initial scaffold)
**PRD:** `docs/<slug>/01-prd.md` · **Plan:** `docs/<slug>/02-delivery-plan.md` · **Journey:** `docs/<slug>/03-user-journey.md`
**Read when:** before a change that adds, moves or connects modules, routes, tables or shared libraries. Open the module file the task touches.

---

## Product Priorities (north star)

1. <priority from PRD goals>
2. <priority>

## 1. Surfaces and Routes

| Surface | Route(s) | Audience | Status |
|---|---|---|---|
| <Public / Marketing> | `/` | <visitors> | planned |
| <App / Admin> | `/<route>` | <role> | planned |

## 2. Stack

- **Framework:** <Next.js (App Router) / PHP <version> / ASP.NET Core <version>>
- **Data:** <Supabase Postgres with RLS / MSSQL Server 2019>
- **Auth:** <Supabase Auth / ...>
- **Styling:** Tailwind CSS compiled locally (offline build, no CDN); self-hosted fonts
- **Hosting:** <Vercel / IIS / dual>

## 3. Code Structure

```text
<top-level folders and what each owns>
```

## Module map

| Module | Holds | File |
|---|---|---|
| <module> | <one line> | added as `architecture/<module>.md` once its notes outgrow one line |

## 4. Related Memory & Specs

- Decisions: `docs/memory/02-decisions.md`
- Rules: `docs/memory/03-rules.md`
- Sprint: `docs/memory/04-current-sprint.md`
- Backlog: `docs/memory/05-backlog.md`
```

---

## docs/memory/02-decisions.md

```markdown
# <Product> Decisions (index)

**Updated:** <ts> (initial ADR set from the PRD)
**Read when:** before changing behavior, structure or a rule; before starting a batch (search the Status column for `queued`).
**Detail:** one file per decision in `decisions/`. Open only the rows the task touches.

**Status vocabulary:** `proposed` · `accepted` (in force, nothing pending) · `queued` (accepted, not built; Target names the batch or backlog id, and the row is listed in `00-index.md` "Now") · `built <commit>` · `superseded by <ADR id>` · `rejected`.

| ADR | Date | Title | Status | Target |
|---|---|---|---|---|
| [ADR-YYYYMMDD-<slug>](decisions/ADR-YYYYMMDD-<slug>.md) | <ts date> | <title> | accepted | |
```

## docs/memory/decisions/ADR-YYYYMMDD-slug.md

```markdown
# ADR-YYYYMMDD-<slug>: <Decision title>

**Date:** <ts> · **Status:** accepted · **Target:** <batch or backlog id, for queued only>

- **Context:** <the problem, with the evidence>
- **Decision:** <what was decided, in one paragraph>
- **Rejected:** <alternatives that lost, and why>
- **Consequences:** <what this makes easier, harder, or forbidden>
```

---

## docs/memory/03-rules.md

```markdown
# <Product> Engineering Rules

**Updated:** <ts> (initial scaffold)
**Apply before generating or merging code.** Review every session.

---

## 1. Architecture Boundaries

1. <layering rule for the chosen stack>

## 2. Data Access & Security

1. <Supabase: RLS on every table; no service-role key in client code> / <MSSQL: parameterized queries only>
2. Authorization is checked on the server for every write.
3. Secrets live in `.env.local` (never committed); `.env.local.example` lists every key with no values.

## 3. UI / UX Guardrails

1. Tailwind CSS is compiled locally. Zero external CDN links for scripts, styles, or fonts; fonts are self-hosted.
2. No em dashes or en dashes in prose, copy, alt text, metadata, or comments. Use a colon, comma, middle dot, or "to".
3. No generic purple, violet, indigo, or blue AI gradients, glows, or gradient text.
4. Currency, counts, IDs, and dates use `tabular-nums`.
5. Text meets WCAG 2.2 AA contrast; every animation has a `prefers-reduced-motion` path.
6. Plain human language in the UI: no raw database column names or internal jargon.

## 4. Documentation & Memory

1. Timestamps use `YYYY-MM-DD HH:mm:ss`.
2. Every decision with a real alternative becomes `decisions/ADR-YYYYMMDD-<slug>.md` plus one row in `02-decisions.md`; an accepted decision not built yet is `queued` with a Target and is listed under "Now" in `00-index.md`.

## 5. Knowledge Graph & Session Wrap-Up

1. Query the graphs before broad file reads.
2. Run `code-review-graph build` and `graphify update .` only at wrap-up.

## 6. Quick Pre-Merge Checklist

- [ ] Gate passes: <gate commands>
- [ ] No CDN links, em or en dashes, or banned gradients in the diff
- [ ] Memory files updated
- [ ] Graphs rebuilt at wrap-up
```

---

## docs/memory/04-current-sprint.md

```markdown
# <Product> Current Sprint

**Updated:** <ts>
**Branch:** <branch>
**Read when:** at session start and before any change. Batch detail lives in `log/`; closed history in `archive/`.

---

## Active: Phase 0, Scaffold and Tooling

- [x] PRD drafted and approved (<ts>)
- [x] User journey confirmed (<ts>)
- [x] Delivery plan and ADRs approved (<ts>)
- [ ] ICM scaffold committed
- [ ] graphify and code-review-graph initialized

## Next: Phase 1, Baseline UI (project-studio `baseline-ui`)

## project-studio

<ledger section, format in intake.md; batch rows stay one line, detail goes to `log/YYYY-MM.md`>

## Open items

- <one line each; longer notes link to `log/`>

## Guardrails

- Follow `docs/memory/03-rules.md`.
```

---

## docs/memory/05-backlog.md

```markdown
# <Product> Backlog (Future Phases)

**Updated:** <ts>
**Priority flags:** Green = Core · Yellow = Post-Core · Red = Nice-to-Have

---

| ID | Item | Priority | Source |
|---|---|---|---|
| BL-<AREA>-001 | <item from PRD non-goals or later phases> | Yellow | PRD section <n> |
```

---

## .gitignore

Always include the common block, then the blocks for the confirmed stack. When merging into an existing file, wrap the additions in `# >>> project-studio` and `# <<< project-studio`.

```gitignore
# Log files
*.log
**/*.log

# Temporary and backup files
*.tmp
*.backup
*.bak
*.bak-*

# Local secrets (never commit)
.env
.env.local
.env*.local

# Knowledge Graph Outputs
graphify-out/
.code-review-graph/

# Git worktrees
.worktrees/

# Agent scratch (Superpowers SDD briefs, review packages, progress ledger)
.superpowers/

# Impeccable machine-local config (the rest of .impeccable/ is committed)
.impeccable/config.local.json

# Local Obsidian workspace settings
.obsidian/

# OS junk
.DS_Store
Thumbs.db
```

Next.js block:

```gitignore
# Node.js dependencies
node_modules/
**/node_modules/

# Next.js build output
.next/
out/

# TypeScript incremental build cache
*.tsbuildinfo

# Vercel and test output
.vercel/
coverage/
playwright-report/
test-results/
```

PHP + MSSQL block:

```gitignore
# Composer dependencies
vendor/

# Local and live configuration
config.local.php
config.live.php
**/config.local.php
**/config.live.php

# Tailwind standalone CLI binary (download per machine)
tools/tailwindcss*

# Compiled CSS is rebuilt by the Tailwind CLI
public/assets/css/app.css
```

.NET block:

```gitignore
# Build output
bin/
obj/

# IDE and user files
.vs/
*.user

# Local settings
appsettings.Development.local.json

# Tailwind standalone CLI binary and compiled CSS
tools/tailwindcss*
wwwroot/css/app.css
```

---

## .graphifyignore and .code-review-graphignore

The two files have identical content. Lockfiles and build info are excluded so `package.json` and `tsconfig.json` stay in the graph; there is no blanket `*.json` rule.

```gitignore
templates/
template/
node_modules/
vendor/
dist/
build/
out/
.next/
bin/
obj/
coverage/
.git/
.worktrees/
graphify-out/
.code-review-graph/
.superpowers/

# Lockfiles and build info (package.json and tsconfig.json stay indexed)
package-lock.json
pnpm-lock.yaml
yarn.lock
composer.lock
*.tsbuildinfo

# Secrets
.env
.env*

# Binary, media, and office files
*.pdf
*.docx
*.doc
*.txt
*.png
*.jpg
*.jpeg
*.gif
*.webp
*.mp4
*.mp3
*.woff
*.woff2
*.xlsx
*.csv
*.yaml
*.yml
```

`*.yaml` and `*.yml` stay excluded by default. If CI or Supabase config should be in the graph, remove those two lines; `pnpm-lock.yaml` is still covered by its own line.
