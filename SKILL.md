---
name: project-studio
description: Question-first studio for a project at any stage. Inspects the repo, proposes a mode, asks before writing. Start: `new-project` drafts the PRD, journey and ADRs, then ICM memory and graphs; `icm-setup` sets up or refreshes an existing repo's rules, memory and graphs. Plan: `ux-flow` maps roles to menus, screens, containers and transitions. Build: `baseline-ui` builds the first UI, with optional mockups; `backend` builds or untangles a backend into ports and adapters. Rework: `redesign` gives screens a new look or structure; `refine` polishes without layout changes. Review: `audit` reports findings and changes nothing. Document: `docs` writes a README, guides, SOPs or a manual from the code. Release: `launch` positions, publishes and promotes an open-source Git project or a web app. Use to start, plan, build, rework, audit, document or release.
---

# project-studio

Start a project with a documented, memory-driven setup (PRD, user journey, ADRs, ICM memory files, graph tooling), bring an existing project onto that setup or back up to date with it, build or rework its UI with stacked skill chains, design or untangle its backend around ports and adapters, review it without changing it, document it from what the code proves, and release it: positioning, a public repo, and launch drafts for an open-source project or a web app. The workflow is an **Intake gate** (inspect, detect the mode, ask) followed by **one mode**, run in batches with checkpoints between them. Do not skip the intake, reorder batches, or write a file before the intake answers come back.

Modes by lifecycle stage: **Start** `new-project`, `icm-setup` · **Plan** `ux-flow` · **Build** `baseline-ui`, `backend` · **Rework** `redesign`, `refine` · **Review** `audit` · **Document** `docs` · **Release** `launch`.

## Scope

In scope: new projects (PRD, user journey, ADRs, ICM scaffolding, graph tooling), existing projects with no, partial or outdated ICM setup (graph tools installed, Claude Code and Cursor rules, memory built from their own docs, ignore files, graphs built without AI), user journeys and low-fidelity wireframes for new or existing apps, a first UI and design system built from existing docs, a backend built or untangled into ports and adapters (domain model, use-case contracts, principles record, layer rules), redesigns of existing screens, refinement passes, findings-only audits of an existing app, README, user guide, SOP and manual writing verified against the code, and a release: positioning, storefront or README, a sanitized public repo, and launch drafts for an open-source Git project or a web app.

Each mode reads what earlier modes wrote when it exists: the PRD, `03-user-journey.md`, `04-domain-model.md`, `05-api-contracts.md`, `DESIGN.md`, `docs/memory/02-decisions.md` and the latest audit report. Treat those as inputs, never as something to regenerate.

**The memory folder.** Wherever this skill says `docs/memory/`, read it as the project's memory folder: the first of `docs/memory/`, `documents/memory/`, `documentation/memory/` or `documentations/memory/` (any case) that holds memory files, the same folder `icm_check.py` prints on its `memory folder` row. Write and `@`-import that path (for example `@documentation/memory/00-index.md`), and never move an existing memory folder to `docs/`. A new project with none of them uses `docs/memory/`. A `memory-bank/` folder is pre-ICM memory: never the memory folder, never read, never a fallback.

**`ui-ux-pro-max` stays out of every build chain in this skill.** It pulls designs toward its catalog of preset styles and palettes, so `frontend-design` sets the visual direction and each project gets its own look. Its one use is the optional mockup batch (BM, RM): it proposes one labeled candidate beside `frontend-design`'s, and it becomes the direction only when the user picks that card. Do not load it anywhere else, and never as a fallback.

**Optional mockups (BM, RM).** In `baseline-ui` and in `redesign` (new world or look only), intake can turn on a mockup batch before the build: two to four candidate directions (`frontend-design`, plus one from `ui-ux-pro-max` when present) rendered on the same screen with the same real content, the board opened in the user's browser (each candidate page carries a switcher to the others), an approval gate where the user picks one, and a `DIRECTION.md` that B1 or R1 then applies to every screen in scope. Details in `references/mockups.md`.

## Bundled files (read when a step names them)

- `references/intake.md`: repo inspection checklist, mode evidence table, question scripts, ledger format.
- `references/new-project.md`: Mode 1 batches, document layout, stack scaffolding, tooling commands.
- `references/ux-flow.md`: Mode 5 UX laws, menu, shell, container, density and transition rules, the five states, U1 and U2 steps, `03-user-journey.md` template, handoff table.
- `references/icm-setup.md`: Mode 9 states (none, partial, outdated), I1 to I5, tool registration side effects, memory map, merge rules for existing files, AST-only graph build.
- `references/scaffold-templates.md`: CLAUDE.md, Cursor rule, `docs/memory/` files, `.gitignore`, `.graphifyignore`, `.code-review-graphignore` (used by `new-project` N3 and `icm-setup` I3, I4).
- `references/ui-chains.md`: Modes 2 to 4 batch tables, impeccable init check, smoke check.
- `references/mockups.md`: optional BM and RM batches: candidate sources, the shared frame, rendering offline, the pick gate, `DIRECTION.md`, how B1 to B3 and R1 to R3 apply the pick.
- `references/audit.md`: Mode 6 audit areas, finding format and severity, report template, write boundary.
- `references/docs.md`: Mode 7 README vibes, Diataxis topic map, SOP layout, visual capture, fact-check checklist, packaging.
- `references/launch.md`: Mode 10 target types, L1 to L4, live traction check, release gate, draft-only distribution.
- `references/backend.md`: Mode 8 tracks, principles record, depth, shape by stack, S0 assessment, slice loop, contract suites, gate.
- `references/gate-and-wrap-up.md`: rules scan, checkpoint and resume, final gate, wrap-up.
- `scripts/viewport_audit.py`: 3-viewport Playwright audit (header overlap, collisions, clipping, horizontal scroll, dashes, cool-hue gradients, CDN requests, page errors), plus interaction states (`--click`: scroll drift of clipping frames, `--bottom-bar` anchoring, missing click targets; non-GET requests blocked) and signed-in apps (`--storage-state`).
- `scripts/layer_check.py`: `backend` gate; fails when business rules import the UI, framework or a database client, or UI code reaches the database, per the project's `.layers.json` (`--init nextjs|laravel|dotnet` writes a starter).
- `scripts/icm_check.py`: read-only report of a project's ICM setup against the templates (rules, memory, ignore files, doc sources, graph tools); `missing`, `outdated` with reasons, `legacy`; `--strict` exits 1 on a problem, `--allow-legacy` accepts legacy files kept on purpose. Finds the memory folder under `docs/`, `documents/`, `documentation/` or `documentations/` (never `memory-bank/`); `--memory-dir` overrides.
- `scripts/rules_scan.py`: cross-platform rules scan (em and en dashes, CDN links, cool-hue gradients, leftover placeholders) on changed or named files; `--self` checks this skill's own package.

**Python on Linux and macOS:** where a command says `python`, use `python3` if `python` is not on PATH.

## Context-budget rule (Claude Pro)

Run one batch at a time. At the start of a batch, load only the companion skills and the `references/*.md` file that batch names. Do not read every companion skill or reference upfront. Read source in targeted slices (the routes and components in scope), not whole directories. The running ledger is the project's own `docs/memory/04-current-sprint.md` (one `## project-studio` section): record the mode, track, answers, batch status, and open items there so a later batch, or a fresh session after `/clear`, reads the ledger instead of re-deriving it.

## Non-negotiable rules (apply to every file this skill writes or edits)

1. **Offline Tailwind CSS.** Tailwind comes from the npm package (`tailwindcss` + `@tailwindcss/postcss`) or, on non-Node stacks, the Tailwind standalone CLI that compiles to a local CSS file. Zero external CDN links: no `cdn.tailwindcss.com`, no `fonts.googleapis.com` or `fonts.gstatic.com`, no `unpkg`, `jsdelivr` or `cdnjs` `<script>` or `<link>` tags. Self-host fonts with `@fontsource/*` packages or `next/font/local` files committed to the repo.
2. **No em dashes (U+2014) or en dashes (U+2013)** in prose, copy, alt text, metadata, code comments, or generated docs. Use a colon, comma, period, parentheses, a middle dot `·`, or the word "to" for ranges.
3. **No purple, violet, indigo or blue AI gradients.** No generic gradient heroes, glows, or gradient text. Color comes from the direction `frontend-design` sets for this project.
4. **Timestamps are `YYYY-MM-DD HH:mm:ss`** (local time, 24-hour) in memory files, ADRs, sprint logs, and template headers. Get the real time from the shell, never invent it.
5. **Never overwrite silently.** If a scaffold target exists, show what differs and ask before merging. Additive merges into existing `.gitignore` files go in a marked block.
6. **Guardrails beat later skills.** When a companion skill suggests something that breaks a rule above or a rule in the project's `docs/memory/03-rules.md`, keep the rule, and log the rejection in the ledger.

`<project-studio-dir>` in the references means the directory that contains this SKILL.md; the bundled `scripts/viewport_audit.py` lives there.

Before claiming any batch is done, scan every file you changed for U+2014, U+2013, CDN hosts, and gradient classes or values in the banned hues with `python <project-studio-dir>/scripts/rules_scan.py --changed` (details in `references/gate-and-wrap-up.md`).

## Intake & Mode Detection (stop and ask first)

**Load:** `references/intake.md`.

1. **Inspect the repo, read only.** Check: whether it is a git repo and its branch; `CLAUDE.md`, `.cursor/rules/`, `docs/` (PRD, specs, `docs/memory/`); `PRODUCT.md` (impeccable init marker) and `DESIGN.md`; the stack (`package.json`, `composer.json`, `*.csproj`, framework configs); UI routes (`src/app/**/page.tsx`, `app/`, `pages/`, PHP views, Razor views); the ignore files; `graphify-out/` and `.code-review-graph/`. Use the inspection checklist in `intake.md`.
2. **Propose a mode** from what you found, with the evidence in one line each:
   - No docs and no UI: `new-project` (runs `ux-flow` inside it, after the PRD).
   - Code exists and `scripts/icm_check.py` reports the ICM setup as none, partial or outdated (no or old `CLAUDE.md` or Cursor rule, no `docs/memory/`, missing ignore files or graphs), or the user asks to set up or refresh agent rules, memory or graphs: `icm-setup`. When another mode fits better but the check is not current, propose that mode and mention `icm-setup` in one line.
   - Product docs exist, no real UI yet (or only a scaffold page): `baseline-ui`. If there is no `docs/<slug>/03-user-journey.md` and the track is App / Admin, recommend `ux-flow` first.
   - UI exists and the user wants to fix navigation, menus, flows, information architecture, or too many clicks, or wants wireframes before restyling: `ux-flow`.
   - UI exists and the user wants a new look or structure: `redesign` (recommend `ux-flow` first when there is no `03-user-journey.md`; a redesign changes structure as well as the look unless the user picks look only).
   - UI exists and the user wants polish without layout changes: `refine`.
   - The user wants to know what is wrong, or wants a review before choosing what to change: `audit`.
   - The user wants a README, user guide, SOPs, help docs or a manual: `docs`.
   - The user wants to open-source, release, publish, market, promote, get stars, or write a README for a launch: `launch`. A README with no release intent stays `docs`.
   - The user wants domain, API or database work, a backend that survives a UI or database change, or the inspection finds SQL or database clients in controllers, views or components: `backend` (New when there is no backend yet, Untangle when there is).
3. **Ask the mode's intake questions** from `intake.md` (at most four per round, with a recommended option first), and wait. Use the AskUserQuestion tool when available. Never ask what the repo already answers; state the inference and ask the user to confirm it.
4. **Discover companion skills**, existence only, in this order (first match wins): `.claude/skills/<name>/`, `.cursor/skills/<name>/`, `~/.claude/skills/<name>/`, `~/.cursor/skills/<name>/`, `~/.agents/skills/<name>/`. Accept a plugin skill with the same base name (for example `frontend-design:frontend-design`). Tell the user in one line which were found and which batches will use the inline fallbacks in "Missing companion skills" below.
5. **Write the ledger section** to `docs/memory/04-current-sprint.md` (in `new-project`, after the scaffold batch creates it, and in `icm-setup`, after I3 creates it when it is missing; until then hold the answers in the conversation). Other modes in a project without that file: ask before creating it with only the ledger section (`intake.md`, "No ledger file yet"). When the section already holds an unfinished run of another mode, ask to finish or park it first (`intake.md`, "Ledger already has a run").

Companions: `brainstorming`, `writing-plans`, `using-git-worktrees`, `graphify`, `frontend-design`, `ui-ux-pro-max` (mockup batch only), `baseline-ui`, `copywriting`, `copy-editing`, `cro`, `impeccable`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata`, `web-design-guidelines`, `webapp-testing`, `systematic-debugging`, `verification-before-completion`, `product-marketing`, `pricing`, `dx-fact-check`, `stop-slop`, `readme-studio`, `seo-audit`, `manual-studio`, `publish-project-to-github`, `launch`, `directory-submissions`, `community-marketing`, `social`, `emails`, `influencer-marketing`, `docx`, `pdf`, the `backend` chain (`hexagonal-architecture`, `clean-architecture`, `domain-driven-design`, `api-and-interface-design`, `working-with-legacy-code`, `tdd`, `laravel-patterns`, `dotnet-backend-patterns`, `database-schema-designer`, `db-normalization`, `supabase`, `supabase-postgres-best-practices`, `explore-codebase`, `refactor-safely`, `review-changes`), and the built-in `code-review` and `security-review`.

## Missing companion skills (fallback rule)

Every companion is optional. When a batch reaches a companion that step 4 did not find, do not stop, install it, or ask mid-batch: apply the inline fallback below, record `fallback: <skill>` in the ledger row, and list it in the Finish report. The guardrails and approval gates still apply.

| Missing | Inline fallback |
|---|---|
| `brainstorming` | Ask the open discovery questions one at a time, then write the PRD outline in `new-project.md` directly. |
| `writing-plans` | Write the phased plan yourself: phases that each ship testable software, tasks with target files and a check per task. |
| `using-git-worktrees` | `git worktree add .worktrees/<branch> -b <branch>`, after `git check-ignore -q .worktrees`. |
| `graphify`, `code-review-graph` (CLIs) | Skip the install and graph steps, say so once, and drop the graph search protocol lines from the scaffolded `CLAUDE.md` and Cursor rule. |
| `frontend-design` | Write the direction yourself before coding: a name, self-hosted type pairing, palette (no banned gradients), spacing scale, surface treatment, one signature detail. In the mockup batch, write each candidate this way, distinct on two axes. |
| `ui-ux-pro-max` | Mockup batch only: slot C becomes a third distinct `frontend-design` direction. |
| `baseline-ui` | Check spacing against the scale, one H1 per page, clear hierarchy, 44 px minimum targets. |
| `copywriting`, `copy-editing`, `cro` | Apply "Truth in claims" and plain labels from `ui-chains.md`; for marketing, one primary CTA per section. Skip `cro` otherwise. |
| `impeccable` | Skip `init`. For `document`, write a short `DESIGN.md` (tokens, type, components). For `clarify`, `critique` and `polish`, review hierarchy, spacing rhythm, contrast and the five states against the screenshots and fix what fails. |
| `fixing-accessibility` | WCAG 2.2 AA: labels on every control, visible focus, keyboard reachability, contrast, no dialog focus traps. |
| `fixing-motion-performance` | Animate `transform` and `opacity` only, add a `prefers-reduced-motion` path, remove scroll-linked layout work. |
| `fixing-metadata` | Title, meta description, canonical URL, Open Graph tags and image, per public route. |
| `web-design-guidelines` | Skip; the two rows above cover its checks. |
| `webapp-testing` | Start the dev server yourself in the background, then run `scripts/viewport_audit.py` against it. |
| `systematic-debugging` | Reproduce, find the root cause, fix it, re-run the failing check. No masking fixes. |
| `verification-before-completion` | Show the command output for every claim of done. |
| `product-marketing` | Build the positioning notes from the repo's own docs as `docs.md` D1 and `launch.md` L1 describe; ask only about gaps. |
| `pricing` | Tiers in `launch.md` L1: name, who it is for, what is included. A price only when the repo or the user states it. Skip when the run is not commercializing. |
| `dx-fact-check` | Run the fact-check checklist in `docs.md` or `launch.md` L2 by hand, including the live star, fork, download, and external-use rows. Delete any claim the files or that output do not prove, including a popularity claim with no external user. |
| `stop-slop` | Apply the polish rules in `docs.md` D4, and the same cut list on launch copy in `launch.md` L2 and L4. |
| `readme-studio` | Write the OSS README sections in `launch.md` L2 from the manifest and the signed plan. Do not invent a flag or command. |
| `seo-audit` | Title, meta description, canonical, Open Graph fields, one H1, indexable text. Record gaps. Do not invent rankings. |
| `manual-studio` | Skip multi-page packaging. Leave a single Markdown outline in the launch plan and say the pages were not written. |
| `publish-project-to-github` | Run the L3 audit in `launch.md`. Block the tag on secrets, a tracked `.env`, or a private path. Ask before public visibility, push, and the tag. |
| `launch` | Write the L4 channel order into the launch plan. Do not submit, post, or open a pull request. |
| `directory-submissions` | Add the L4 directory rows in `launch.md`: AI and skill registries when the repo is a skill or AI tool, plus awesome-list pull-request summaries, `npm`, `PyPI`, `crates.io`, Product Hunt, and Show HN. Mark a registry `later` when the manifest does not publish it. Do not submit or open a pull request. |
| `community-marketing` | Write the L4 community drafts in `launch.md`: one Reddit post matched to that subreddit's rules, and a Show HN title and body. Mark each `DRAFT`. Do not post. |
| `social` | Draft the L4 X post, short thread, and Dev.to or Hashnode outline. Mark each `DRAFT`. Do not post. |
| `emails` | One plain announcement draft, only when the user asked for email. Do not send. |
| `influencer-marketing` | A short list of the kind of person and the one-line ask, only when the user asked. Do not contact anyone. |
| `hexagonal-architecture` | Section 5 of `backend.md`: ports owned by the core, adapters at the edge, one composition root, a contract suite per port. |
| `clean-architecture` | Apply the dependency rule and rate slices with the S0 rubric in `backend.md`. |
| `domain-driven-design` | Glossary in the users' words, entities vs value objects, one aggregate per consistency boundary. |
| `api-and-interface-design` | The contract template in `backend.md`: one error shape, validation at the boundary, add rather than change. |
| `working-with-legacy-code`, `tdd` | Characterization test first, find the seam, break one dependency at a time; then red, green, refactor per use case. |
| `laravel-patterns`, `dotnet-backend-patterns` | The stack sections in `backend.md`, within the project's language version. |
| `database-schema-designer`, `db-normalization` | Normalize to 3NF unless an ADR says why not; index foreign keys and filter columns. |
| `supabase`, `supabase-postgres-best-practices` | RLS on every table, no service-role key in client code, typed rows mapped to core types in the adapter. |
| `explore-codebase`, `refactor-safely`, `review-changes` | `graphify query` and targeted reads; callers from a text search. |
| `docx`, `pdf` | Keep `manual.md` as the deliverable and give one conversion command for a converter that is installed here (check first), or say none is. |

## Mode 1: `new-project`

**Load:** `references/new-project.md`, then `references/ux-flow.md` at U1, then `references/scaffold-templates.md` at Batch N3.

Batches run in table order. U1 and U2 sit between N1 and N2 so the delivery plan is built from a confirmed screen inventory; N1 to N5 keep their original IDs so older ledgers still resume.

| Batch | Goal | Skills |
|---|---|---|
| N1 | Discovery and PRD, then PRD lock | `brainstorming` |
| U1 | UX blueprint from the locked PRD, 2 to 3 override questions | (rules in `ux-flow.md`) |
| U2 | Write `docs/<slug>/03-user-journey.md` | (template in `ux-flow.md`) |
| N2 | Delivery plan (Phase 1 from the journey) and ADRs | `writing-plans` |
| N3 | ICM scaffold | (templates only) |
| N4 | Tooling: git, graphify, code-review-graph, worktrees | `graphify`, `using-git-worktrees` |
| N5 | Handoff to `baseline-ui` | none |

1. **N1.** Run `brainstorming` with the intake answers. Override its output path: the approved design becomes the PRD at `docs/<project-slug>/01-prd.md`, with one file per deliverable in `docs/<project-slug>/specs/` when a deliverable needs its own spec. Collect ADR candidates as you go. End with the **PRD lock**: the user approves the PRD before U1.
2. **U1, U2.** Run `ux-flow` on the locked PRD: silent extraction, blueprint with law-cited rationale, 2 to 3 override questions, then `docs/<project-slug>/03-user-journey.md`. Its shell and navigation choices join the ADR candidates.
3. **N2.** Run `writing-plans` against the PRD and the user journey. Override its output path: the plan goes to `docs/<project-slug>/02-delivery-plan.md`, with Phase 1 built from the journey's screen inventory. ADRs go in `docs/memory/02-decisions.md` (written in N3), not as separate files. **Approval gate:** the user approves the plan and the ADR list before N3 starts.
4. **N3.** Scaffold from `scaffold-templates.md`: `CLAUDE.md`, `.cursor/rules/icm-memory.mdc`, `docs/memory/00-index.md` to `05-backlog.md` (layered: indexes plus detail folders, "Memory layout" in the templates), `.gitignore`, `.graphifyignore`, `.code-review-graphignore`. Fill every placeholder from the PRD and intake; leave no `<placeholder>` text behind. The stack defaults to Next.js + Supabase + offline Tailwind CSS unless the intake confirmed an override (PHP + MSSQL, .NET, other), in which case use that stack's blocks.
5. **N4.** Set up tooling per `new-project.md`: `git init` if needed (ask first), graphify (install through the `graphify` skill's Step 1 if missing, then `graphify update .`), code-review-graph (`code-review-graph install --platform claude-code --no-instructions -y`, then `code-review-graph build`), and `using-git-worktrees` only if the user wants parallel branches. Then commit the scaffold (ask before pushing).
6. **N5.** Report what was created and offer to continue straight into `baseline-ui`. The handoff happens only after the user has approved the docs.

## Mode 2: `baseline-ui` (existing docs)

**Load:** `references/ui-chains.md` (section "Mode 2"), plus `references/mockups.md` when intake turned mockups on.

Read the PRD, specs, `docs/<slug>/03-user-journey.md` (when present, it fixes the routes, shells, containers and states), `docs/memory/`, `PRODUCT.md` and `DESIGN.md` in targeted slices first. The intake fixes the **track**:

- **Public / Marketing** (Persuade mode): landing, pricing, features, about.
- **App / Admin** (Operate mode): dashboards, portals, admin consoles, settings.

| Batch | Skills |
|---|---|
| B0 (App/Admin only) | Functional baseline with no design skills: routes, shells, guards, real data or labeled sample data |
| BM Mockups (optional) | `frontend-design` (2 or 3 candidates), `ui-ux-pro-max` (1 labeled candidate), `viewport_audit.py`, then the user picks one (**approval gate**) and `DIRECTION.md` is written |
| B1 Design and build | `frontend-design` (extends the picked direction when BM ran), `baseline-ui`, `webapp-testing` smoke check |
| B2 Copy and craft | `copywriting`, `copy-editing` + `cro` (marketing), `impeccable init` (if not initialized), `impeccable document` (writes DESIGN.md from the B1 build), `impeccable clarify`, `impeccable critique`, `impeccable polish`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata` (marketing), `web-design-guidelines` |
| B3 Audit and gate | Test data named per route, `webapp-testing` (3 viewports, populated plus Empty captures), `systematic-debugging`, `verification-before-completion` |

## Mode 3: `redesign`

**Load:** `references/ui-chains.md` (section "Mode 3"), plus `references/mockups.md` when intake turned mockups on.

Inspect the target screens (screenshots plus code), then confirm the overhaul scope: which routes, what stays (product truth, content, functions, routes, data contracts), and what goes (the old look **and** the old layout). The old look and layout are evidence and anti-reference, not something to polish. When a confirmed `03-user-journey.md` exists, its target menu trees, shell, containers and redirects are in scope and replace the "IA and routes survive" default.

**A redesign is never only a reskin by default.** Recoloring and restyling on the old section order and card stack does not finish R1. Without a user journey, recommend `ux-flow` first; otherwise R1 starts with a Recompose step (target structure table plus ASCII wireframes, approved by the user before code) and ends with a structure check against before and after screenshots.

Three variants, fixed at intake and recorded in the ledger: **new world** (default: new look and new structure, the tables below), **structure only** (requires a confirmed `03-user-journey.md`; keeps the current look, skips `frontend-design` and `impeccable document`, and rebuilds navigation, containers, transitions and the five states from the journey), and **look only** (opt-in when the user says the structure is fine: new look on the current layout). Structure only is the recommended follow-up to `ux-flow` for cluttered menus and broken flows. Details in `ui-chains.md`, "Structure-only variant" and "Look-only variant". `cro` and `fixing-metadata` run **only when the redesign target is a public or marketing page**; omit them for internal app or admin screens.

| Batch | Skills |
|---|---|
| RM Mockups (optional; new world and look only) | Recompose (R1 row 0, **approval gate**), then candidate directions on the approved structure from `frontend-design` and `ui-ux-pro-max`, the user's pick (**approval gate**), `DIRECTION.md` |
| R1 Recompose, direction and build | Recompose (target structure, **approval gate**; done in RM when it ran), `frontend-design` (new visual world for that structure, or the RM pick extended), `baseline-ui`, `webapp-testing` smoke check, structure check (before vs after) |
| R2 Copy and craft | `copywriting`, `copy-editing`, `cro` (marketing targets only), `impeccable init` (if not initialized), `impeccable document` (replaces DESIGN.md with the new world), `impeccable critique`, `impeccable polish`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata` (marketing targets only), `web-design-guidelines` |
| R3 Audit and gate | Test data named per route, `webapp-testing` (before/after at 3 viewports, populated plus Empty captures), `systematic-debugging`, `verification-before-completion` |

## Mode 4: `refine`

**Load:** `references/ui-chains.md` (section "Mode 4").

Inspect the target routes and components and capture "before" screenshots. Refinement preserves layout, structure, identity, behavior, and copy meaning. Any change to grid, section order, navigation, or component structure is out of scope: stop and offer `redesign` instead. Missing states that a confirmed `03-user-journey.md` defines (Loading, Empty, Inline Error, Permission-Restricted) are in scope.

| Batch | Skills |
|---|---|
| F1 Polish | `impeccable init` (if not initialized), `impeccable` (polish, plus `audit`, `typeset`, `layout` spacing-only as findings call for), `baseline-ui`, `copywriting` (point edits only) |
| F2 Fix and audit | `fixing-accessibility`, `fixing-motion-performance`, `web-design-guidelines`, `webapp-testing` (before/after diff, populated plus Empty captures from the named test data), `systematic-debugging`, `verification-before-completion` |

## Mode 5: `ux-flow` (User Journey & Low-Fidelity Wireframing)

**Load:** `references/ux-flow.md`.

Structure before styling: role-to-menu taxonomy, shell, containers, density, transitions, and the five states (Populated, Loading, Empty, Inline Error, Permission-Restricted) for every screen. It never picks fonts, colors or a visual direction. Act as an opinionated UX architect: extract silently, propose with rationale citing Miller's Law, Fitts's Law, Jakob's Law, Progressive Disclosure or Task-Based IA, then ask only what the evidence cannot settle. Source order: PRD, specs, `PRODUCT.md`, README, then code only. Code-only choices are tagged `[inferred]`, and the override questions confirm the riskiest of them first. No docs and no routes: offer `new-project` instead. Greenfield runs it inside `new-project` (U1, U2); brownfield runs it standalone on existing routes and navigation.

| Batch | Goal | Skills |
|---|---|---|
| U1 Extract and propose | Silent extraction (PRD or routes, layouts, nav components, role guards), audit findings (brownfield), blueprint, 2 to 3 override questions. Writes only the ledger. | (rules in `ux-flow.md`) |
| U2 Write and hand off | `docs/<slug>/03-user-journey.md` (menu trees, Mermaid transitions and state diagrams, ASCII wireframes), checkpoint, then offer `redesign` (IA, shell or container changes; structure-only variant when the look stays), `refine` (missing states only) or `baseline-ui` (routes not built yet) | none |

## Mode 6: `audit` (findings only)

**Load:** `references/audit.md`.

A review of an existing project that changes nothing. It reports what is wrong, with evidence and a severity, and names the mode that would fix each finding. **Write boundary:** the only files it writes are the report (`docs/audit/<YYYY-MM-DD>-audit.md`), the ledger section, and screenshots under `.audit/`. It never edits source, config, styles, copy or other docs, even for a one-character fix. Companion skills that normally fix things (`fixing-accessibility`, `fixing-motion-performance`, `impeccable`) run as checklists only: record what they would change, apply nothing. No UI and no docs: offer `new-project` instead.

The intake fixes the areas (structure and flows, UI and visual rules, accessibility and motion, docs and memory) and the routes in scope. When `03-user-journey.md`, `DESIGN.md` or a PRD exists, the audit measures the app against them; otherwise it measures against the rules in `ux-flow.md`, `ui-chains.md` and this file.

| Batch | Goal | Skills |
|---|---|---|
| A1 Static review | Code, docs and rules findings, no running app. Writes only the ledger. | `rules_scan.py`, `impeccable` (audit, findings only), `fixing-accessibility` (findings only), `web-design-guidelines` |
| A2 Runtime review | Test data named per route, `viewport_audit.py` at 3 viewports (populated plus Empty captures), screenshot review, five-state triggers, release-gate commands run read-only | `webapp-testing`, `fixing-motion-performance` (findings only) |
| A3 Report and hand off | Write the report, checkpoint, then offer the fixing modes in the order the findings call for | none |

## Mode 7: `docs` (README, guides, SOPs, manual)

**Load:** `references/docs.md`.

Documentation that matches the shipped software: every command, route, label, field, role, setting and claim traces to the code, and every screenshot is rendered from a reproducible script. The intake fixes the **deliverable**, one per run:

- **README:** a GitHub README in one of four vibes (Visual with diagrams and GIFs, Minimal and technical, Clean and recruiter-friendly, Design system or UI spec).
- **Guides:** modular, cross-linked Markdown user guides and SOPs with an index (`docs/guide/` by default).
- **Manual:** one multi-role manual as `manual.md`, packaged as `.docx` and `.pdf` when the `docx` and `pdf` skills are present.

Earlier modes are the first source, the code is the judge: the PRD gives audience and problem, `03-user-journey.md` gives roles, menu paths and the five states (which become Expected result lines and Troubleshooting rows), `DESIGN.md` gives tokens, `02-decisions.md` gives trade-offs, and the latest audit report gives known issues. Anything they say that the code contradicts or does not show is corrected or marked `UNVERIFIED`, never copied.

| Batch | Goal | Skills |
|---|---|---|
| D1 Ground | README: positioning notes and a factual skeleton. Guides or manual: roles from code, surfaces per role, Diataxis topic map. Writes only the ledger and the positioning notes. | `product-marketing` (README) |
| D2 Draft | README in the chosen vibe, or pages from the topic map with visual slots and capture scripts | `copywriting` + `cro` (README), `webapp-testing` (capture scripts) |
| D3 Render and fact-check | Render captures, verify every asset, fact-check every claim against the code, resolve `TODO(verify)` and `UNVERIFIED` | `dx-fact-check`, `webapp-testing` |
| D4 Polish and package | Prose-only polish, then packaging (README, `index.md`, or `manual.md` plus `.docx` and `.pdf`) | `stop-slop`, `copy-editing`, `docx`, `pdf` |

## Mode 8: `backend` (domain, contracts, ports and adapters)

**Load:** `references/backend.md`.

A backend whose business rules survive a front-end redesign and a database change (for example Supabase to MSSQL), and a project that explains its own structure later. Rules sit in the middle and import nothing from the UI, the framework or a database client; the UI calls in through use cases; the database, auth, storage and email plug in through ports the core owns. Permissions are checked in use cases (on Supabase, RLS stays on as a second lock). The mode is opinionated about **recording** each structural decision: it writes a principles record into `docs/memory/03-rules.md` (each principle in one plain sentence, where it applies, how it is checked) and ADRs with their costs, so the choices outlive the habits of the person who made them. Inputs are the PRD, `03-user-journey.md`, decisions and the latest audit report (D-014); the code settles disagreements. Depth is **Light** (use cases and ports) or **Full** (adds entities, value objects, aggregates), proposed in S1 from the evidence.

The intake fixes the **track**:

- **New:** no backend yet, or adding an adapter to existing ports (a database or provider swap).
- **Untangle:** an existing backend, changed one slice at a time. A slice moves only after characterization tests pin its current behavior; a failure reverts that slice. S0 is read-only, like `audit`.

| Batch | Goal | Skills |
|---|---|---|
| S0 Assess (Untangle only) | Map and rate each slice (Safe, Careful, Leave) with evidence, blast radius and test coverage; the user picks the slices. Writes only the report and the ledger | `explore-codebase`, `refactor-safely` (read-only), `clean-architecture`, `working-with-legacy-code` |
| S1 Model and contracts | `04-domain-model.md`, `05-api-contracts.md`, the principles record and ADRs, from the earlier modes' documents. **Approval gate** before any code | `domain-driven-design`, `clean-architecture`, `api-and-interface-design`, `database-schema-designer`, `db-normalization` |
| S2 Build (New) or S2.n Slice (Untangle) | Ports, use cases test first, a contract suite per port run against every adapter, composition root, inbound wiring, `.layers.json`. Untangle: one slice per batch, pinned, moved, re-run | `hexagonal-architecture`, `tdd`, `working-with-legacy-code`, `laravel-patterns` or `dotnet-backend-patterns` or `supabase` + `supabase-postgres-best-practices` |
| S3 Gate | Release gate, `layer_check.py` clean, contract suites green, `/code-review` and `/security-review` offered | `review-changes`, `systematic-debugging`, `verification-before-completion` |

## Mode 9: `icm-setup` (existing project onto ICM)

**Load:** `references/icm-setup.md`, then `references/scaffold-templates.md` at I3.

The `new-project` working setup for a project that already has code, whether it has no ICM setup, part of one, or an outdated one. One run creates what is missing and updates what is outdated, from the project's own docs (`doc`, `docs`, `document(s)`, `documentation`, root Markdown) and its code. It writes no product docs, never moves the project's docs, and changes no source. Every memory fact cites its source file; the code settles disagreements (D-014). Existing files are merged by section and the project's own lines are kept. Graphs are built from the code with no AI: `code-review-graph build` and `graphify update .` only.

| Batch | Goal | Skills |
|---|---|---|
| I1 Assess | `icm_check.py`, doc sources read in slices, plan table (target, state, action, sources). Read only. **Approval gate** | (rules in `icm-setup.md`) |
| I2 Tools | Install a missing `graphify` or `code-review-graph`; register code-review-graph for Claude Code and/or Cursor with `--no-instructions`, after saying what it writes | `graphify` (Step 1 only) |
| I3 Memory | Create or update `docs/memory/00` to `05` from the memory map, splitting oversized flat files into the layered layout (index plus `decisions/`, `architecture/`, `log/`, `archive/`); import `.cursorrules` rules; never read `memory-bank/` | `docx`, `pdf` (to read sources) |
| I4 Rules and ignores | `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` merged from the templates; `.gitignore`, `.graphifyignore`, `.code-review-graphignore` in marked blocks | (templates only) |
| I5 Graphs and hand-off | AST-only graph build, `icm_check.py` current, then offer `audit`, `docs`, `ux-flow` or `backend` | none |

## Mode 10: `launch` (Release, Storefront & Distribution)

**Load:** `references/launch.md`.

Position, publish, and draft the promotion for one target type, fixed at intake: **Open-Source Git Project** (library, CLI, developer tool, agent skill, template) or **Web App / Commercial Product**. The code settles every technical claim. Live star, fork, download, and external-use counts settle every popularity claim. Posts, directory submissions, pull requests, the semver tag, and the GitHub Release stay drafts until the user approves that item. Ask before any push, public visibility change, tag, or post.

| Batch | Goal | Skills |
|---|---|---|
| L1 Positioning and offer | `docs/<slug>/04-launch-plan.md`, then the user signs it. `pricing` only when commercializing. | `product-marketing`, `pricing` (conditional), `cro` |
| L2 Storefront and reality audit | OSS: README and missing community files. Web: page copy, metadata, indexing. Both: fact-check of the code and live traction, then `rules_scan.py`. | `readme-studio` or `copywriting` + `fixing-metadata` + `seo-audit`, then `copy-editing`, `stop-slop`, `dx-fact-check`, optional `manual-studio` |
| L3 Sanitize and release | Secrets and private paths out. GitHub description, topics, homepage. CI, build, and tests shown. Tag and GitHub Release only after approval. | `publish-project-to-github`, `verification-before-completion` |
| L4 Distribution kit | Directory checklist and ready-to-post drafts appended to the launch plan. Nothing is submitted. | `launch`, `directory-submissions`, `community-marketing`, `social`, `copy-editing`, `stop-slop`, optional `emails` or `influencer-marketing` |

1. **L1.** Run the chain in `launch.md` section 3. **Approval gate:** the user signs `04-launch-plan.md` before L2. Do not edit `README.md`, public pages, metadata, or the git remote in L1.
2. **L2.** Branch on target type (`launch.md` section 4). Do not start L3 while an `UNVERIFIED` tag remains without the user's acknowledgement. That includes a traction row whose fetch failed.
3. **L3.** Audit, then metadata, then the release gate (`launch.md` section 5). **Approval gate** before `gh release create`.
4. **L4.** Drafts only (`launch.md` section 6). Do not post, submit a form, send an email, or open a pull request.

## Checkpoints, gate, and wrap-up (every mode)

**Load:** `references/gate-and-wrap-up.md` at the end of each batch.

- **End of every batch:** run the rules scan, update the ledger, commit the batch, and ask before pushing. Then tell the user: "Batch <id> is committed. Run `/clear`, then `/project-studio resume` to start Batch <next>." On `resume`, read the ledger section first and continue from the next open batch.
- **Final batch of a UI mode:** the release gate (`tsc --noEmit`, lint, tests, build, or the stack's equivalents) must pass with real output shown. Before the viewport audit, name the test data per route (period, filters, record) from the ledger's `Test data:` line, asking once and recording it when missing. Every data-driven route needs a populated capture plus the Empty capture; a route captured only empty fails the gate, and the screenshot review checks the layout with real data (gaps between stacked panels, uneven columns, long tables pushing siblings). Offer the built-in `/code-review` on the branch diff before the final commit.
- **Final batch of `backend` (S3):** the same release gate, plus `scripts/layer_check.py` clean and every port's contract suite green against every adapter.
- **`icm-setup`:** no release gate, since it changes no source. I5 ends when `icm_check.py` prints `icm check: current`, and it builds the graphs itself, so its wrap-up does not rebuild them.
- **`audit` and `docs`:** no release gate, since neither changes the app. `audit` runs the gate commands as evidence and reports their results as findings. `docs` ends with the asset check and the fact-check summary from `docs.md`.
- **`launch`:** L3 is the release gate for the repo being published (CI, build, and tests, with output shown). L1 stops until the user signs the launch plan. L4 directory rows, pull-request summaries, and copy stay drafts. No viewport audit.
- **Wrap-up**, per the project's CLAUDE.md: update `04-current-sprint.md`, `02-decisions.md`, `01-architecture.md`, then run `code-review-graph build` and `graphify update .` once, at the very end, never during active work.

## Finish

Give the user a short report:

- Mode, track (UI modes and `backend`) or deliverable (`docs`), and stack applied
- Mockups (when BM or RM ran): the candidates with their source skills, the pick and the user's reason, mix or fresh rounds, `DIRECTION.md` path
- `icm-setup`: the starting state and the final `icm_check.py` output, each file created, updated or left with its sources, tools installed and registered (and the side effects the user accepted), graph node counts, docs and code conflicts left as open items, unread sources
- `audit`: finding counts by severity and area, the report path, and the suggested order of fixing modes
- `docs`: claims corrected or removed in the fact-check, `TODO(capture)` slots with their render commands, acknowledged `UNVERIFIED` items
- `launch`: target type, the launch-plan path, claims corrected or removed (including popularity claims the live counts did not support), the tag and release URL if the user approved them, and the directory rows and drafts still waiting for approval
- `backend`: track and depth, use cases and ports built, adapters and their contract-suite results, slices done, reverted or left (Untangle), the principles record and ADRs written, `layer_check.py` output
- Companion skills used vs. fallbacks
- Files created or changed, grouped by batch, with commit hashes
- Gate results (each command and its pass/fail output), screenshot paths
- Rejected suggestions logged against the guardrails
- Open items: unanswered questions, placeholder content the user must supply, `[inferred]` user-journey decisions still unconfirmed, and the next suggested mode
