---
name: project-studio
description: Question-first studio for starting projects and building or reworking their UI. Inspects the repo, proposes one of five modes, and asks before writing. `new-project` drafts the PRD, user journey and ADRs, scaffolds CLAUDE.md with ICM memory, docs/memory/ and ignore files, and sets up graphify, code-review-graph and worktrees. `ux-flow` maps roles to menus, screen transitions, containers and low-fidelity wireframes with five states, for new or existing apps, before styling. `baseline-ui` builds the first UI and design system from existing docs. `redesign` gives existing screens a new look, or a new structure that keeps the current look; `refine` polishes them without layout changes. UI modes chain design, copy, impeccable, fixing-* and testing skills with checkpoints. Use to start or scaffold a project, plan navigation, user flows or wireframes, fix cluttered menus, build a baseline UI, or redesign, refine or polish an interface. Not for manuals, SOPs or READMEs (manual-studio, readme-studio).
---

# project-studio

Start a project with a documented, memory-driven setup (PRD, user journey, ADRs, ICM memory files, graph tooling), and build or rework its UI with the same stacked skill chains. The workflow is an **Intake gate** (inspect, detect the mode, ask) followed by **one mode**, run in batches with checkpoints between them. Do not skip the intake, reorder batches, or write a file before the intake answers come back.

## Scope

In scope: new projects (PRD, user journey, ADRs, ICM scaffolding, graph tooling), user journeys and low-fidelity wireframes for new or existing apps, a first UI and design system built from existing docs, redesigns of existing screens, and refinement passes.

Out of scope, hand off instead:
- User manuals, SOPs, help docs: `manual-studio`.
- README.md: `readme-studio`.

**`ui-ux-pro-max` is deliberately excluded from every chain in this skill.** It pulls designs toward its catalog of preset styles and palettes. `frontend-design` sets the visual direction here so each project gets its own look. Do not add it back to a chain, and do not load it as a fallback.

## Bundled files (read when a step names them)

- `references/intake.md`: repo inspection checklist, mode evidence table, question scripts, ledger format.
- `references/new-project.md`: Mode 1 batches, document layout, stack scaffolding, tooling commands.
- `references/ux-flow.md`: Mode 5 UX laws, menu, shell, container, density and transition rules, the five states, U1 and U2 steps, `03-user-journey.md` template, handoff table.
- `references/scaffold-templates.md`: CLAUDE.md, Cursor rule, `docs/memory/` files, `.gitignore`, `.graphifyignore`, `.code-review-graphignore`.
- `references/ui-chains.md`: Modes 2 to 4 batch tables, impeccable init check, smoke check.
- `references/gate-and-wrap-up.md`: rules scan, checkpoint and resume, final gate, wrap-up.
- `scripts/viewport_audit.py`: 3-viewport Playwright audit (header overlap, collisions, clipping, horizontal scroll, dashes, cool-hue gradients, CDN requests, page errors).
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
   - Product docs exist, no real UI yet (or only a scaffold page): `baseline-ui`. If there is no `docs/<slug>/03-user-journey.md` and the track is App / Admin, recommend `ux-flow` first.
   - UI exists and the user wants to fix navigation, menus, flows, information architecture, or too many clicks, or wants wireframes before restyling: `ux-flow`.
   - UI exists and the user wants a new look or structure: `redesign`.
   - UI exists and the user wants polish without layout changes: `refine`.
3. **Ask the mode's intake questions** from `intake.md` (at most four per round, with a recommended option first), and wait. Use the AskUserQuestion tool when available. Never ask what the repo already answers; state the inference and ask the user to confirm it.
4. **Discover companion skills**, existence only, in this order (first match wins): `.claude/skills/<name>/`, `.cursor/skills/<name>/`, `~/.claude/skills/<name>/`, `~/.cursor/skills/<name>/`, `~/.agents/skills/<name>/`. Accept a plugin skill with the same base name (for example `frontend-design:frontend-design`). Tell the user in one line which were found and which batches will use the inline fallbacks in "Missing companion skills" below.
5. **Write the ledger section** to `docs/memory/04-current-sprint.md` (in `new-project`, after the scaffold batch creates it; until then hold the answers in the conversation). Other modes in a project without that file: ask before creating it with only the ledger section (`intake.md`, "No ledger file yet").

Companions: `brainstorming`, `writing-plans`, `using-git-worktrees`, `graphify`, `frontend-design`, `baseline-ui`, `copywriting`, `copy-editing`, `cro`, `impeccable`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata`, `web-design-guidelines`, `webapp-testing`, `systematic-debugging`, `verification-before-completion`, and the built-in `code-review`.

## Missing companion skills (fallback rule)

Every companion is optional. When a batch reaches a companion that step 4 did not find, do not stop, install it, or ask mid-batch: apply the inline fallback below, record `fallback: <skill>` in the ledger row, and list it in the Finish report. The guardrails and approval gates still apply.

| Missing | Inline fallback |
|---|---|
| `brainstorming` | Ask the open discovery questions one at a time, then write the PRD outline in `new-project.md` directly. |
| `writing-plans` | Write the phased plan yourself: phases that each ship testable software, tasks with target files and a check per task. |
| `using-git-worktrees` | `git worktree add .worktrees/<branch> -b <branch>`, after `git check-ignore -q .worktrees`. |
| `graphify`, `code-review-graph` (CLIs) | Skip the install and graph steps, say so once, and drop the graph search protocol lines from the scaffolded `CLAUDE.md` and Cursor rule. |
| `frontend-design` | Write the direction yourself before coding: a name, self-hosted type pairing, palette (no banned gradients), spacing scale, surface treatment, one signature detail. |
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
4. **N3.** Scaffold from `scaffold-templates.md`: `CLAUDE.md`, `.cursor/rules/icm-memory.mdc`, `docs/memory/01-architecture.md` to `05-backlog.md`, `.gitignore`, `.graphifyignore`, `.code-review-graphignore`. Fill every placeholder from the PRD and intake; leave no `<placeholder>` text behind. The stack defaults to Next.js + Supabase + offline Tailwind CSS unless the intake confirmed an override (PHP + MSSQL, .NET, other), in which case use that stack's blocks.
5. **N4.** Set up tooling per `new-project.md`: `git init` if needed (ask first), graphify (install through the `graphify` skill's Step 1 if missing, then `graphify update .`), code-review-graph (`code-review-graph install --platform claude-code --no-instructions -y`, then `code-review-graph build`), and `using-git-worktrees` only if the user wants parallel branches. Then commit the scaffold (ask before pushing).
6. **N5.** Report what was created and offer to continue straight into `baseline-ui`. The handoff happens only after the user has approved the docs.

## Mode 2: `baseline-ui` (existing docs)

**Load:** `references/ui-chains.md` (section "Mode 2").

Read the PRD, specs, `docs/<slug>/03-user-journey.md` (when present, it fixes the routes, shells, containers and states), `docs/memory/`, `PRODUCT.md` and `DESIGN.md` in targeted slices first. The intake fixes the **track**:

- **Public / Marketing** (Persuade mode): landing, pricing, features, about.
- **App / Admin** (Operate mode): dashboards, portals, admin consoles, settings.

| Batch | Skills |
|---|---|
| B0 (App/Admin only) | Functional baseline with no design skills: routes, shells, guards, real data or labeled sample data |
| B1 Design and build | `frontend-design`, `baseline-ui`, `webapp-testing` smoke check |
| B2 Copy and craft | `copywriting`, `copy-editing` + `cro` (marketing), `impeccable init` (if not initialized), `impeccable document` (writes DESIGN.md from the B1 build), `impeccable clarify`, `impeccable critique`, `impeccable polish`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata` (marketing), `web-design-guidelines` |
| B3 Audit and gate | `webapp-testing` (3 viewports), `systematic-debugging`, `verification-before-completion` |

## Mode 3: `redesign`

**Load:** `references/ui-chains.md` (section "Mode 3").

Inspect the target screens (screenshots plus code), then confirm the overhaul scope: which routes, what stays (product truth, content, functions, routes, data contracts), and what goes (the old look). The old look is evidence and anti-reference, not something to polish. When a confirmed `03-user-journey.md` exists, its target menu trees, shell, containers and redirects are in scope and replace the "IA and routes survive" default.

Two variants, fixed at intake and recorded in the ledger: **new world** (the tables below) and **structure only** (requires a confirmed `03-user-journey.md`; keeps the current look, skips `frontend-design` and `impeccable document`, and rebuilds navigation, containers, transitions and the five states from the journey). Structure only is the recommended follow-up to `ux-flow` for cluttered menus and broken flows. Details in `ui-chains.md`, "Structure-only variant". `cro` and `fixing-metadata` run **only when the redesign target is a public or marketing page**; omit them for internal app or admin screens.

| Batch | Skills |
|---|---|
| R1 Direction and build | `frontend-design` (new visual world), `baseline-ui`, `webapp-testing` smoke check |
| R2 Copy and craft | `copywriting`, `copy-editing`, `cro` (marketing targets only), `impeccable init` (if not initialized), `impeccable document` (replaces DESIGN.md with the new world), `impeccable critique`, `impeccable polish`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata` (marketing targets only), `web-design-guidelines` |
| R3 Audit and gate | `webapp-testing` (before/after at 3 viewports), `systematic-debugging`, `verification-before-completion` |

## Mode 4: `refine`

**Load:** `references/ui-chains.md` (section "Mode 4").

Inspect the target routes and components and capture "before" screenshots. Refinement preserves layout, structure, identity, behavior, and copy meaning. Any change to grid, section order, navigation, or component structure is out of scope: stop and offer `redesign` instead. Missing states that a confirmed `03-user-journey.md` defines (Loading, Empty, Inline Error, Permission-Restricted) are in scope.

| Batch | Skills |
|---|---|
| F1 Polish | `impeccable init` (if not initialized), `impeccable` (polish, plus `audit`, `typeset`, `layout` spacing-only as findings call for), `baseline-ui`, `copywriting` (point edits only) |
| F2 Fix and audit | `fixing-accessibility`, `fixing-motion-performance`, `web-design-guidelines`, `webapp-testing` (before/after diff), `systematic-debugging`, `verification-before-completion` |

## Mode 5: `ux-flow` (User Journey & Low-Fidelity Wireframing)

**Load:** `references/ux-flow.md`.

Structure before styling: role-to-menu taxonomy, shell, containers, density, transitions, and the five states (Populated, Loading, Empty, Inline Error, Permission-Restricted) for every screen. It never picks fonts, colors or a visual direction. Act as an opinionated UX architect: extract silently, propose with rationale citing Miller's Law, Fitts's Law, Jakob's Law, Progressive Disclosure or Task-Based IA, then ask only what the evidence cannot settle. Source order: PRD, specs, `PRODUCT.md`, README, then code only. Code-only choices are tagged `[inferred]`, and the override questions confirm the riskiest of them first. No docs and no routes: offer `new-project` instead. Greenfield runs it inside `new-project` (U1, U2); brownfield runs it standalone on existing routes and navigation.

| Batch | Goal | Skills |
|---|---|---|
| U1 Extract and propose | Silent extraction (PRD or routes, layouts, nav components, role guards), audit findings (brownfield), blueprint, 2 to 3 override questions. Writes only the ledger. | (rules in `ux-flow.md`) |
| U2 Write and hand off | `docs/<slug>/03-user-journey.md` (menu trees, Mermaid transitions and state diagrams, ASCII wireframes), checkpoint, then offer `redesign` (IA, shell or container changes; structure-only variant when the look stays), `refine` (missing states only) or `baseline-ui` (routes not built yet) | none |

## Checkpoints, gate, and wrap-up (every mode)

**Load:** `references/gate-and-wrap-up.md` at the end of each batch.

- **End of every batch:** run the rules scan, update the ledger, commit the batch, and ask before pushing. Then tell the user: "Batch <id> is committed. Run `/clear`, then `/project-studio resume` to start Batch <next>." On `resume`, read the ledger section first and continue from the next open batch.
- **Final batch of a UI mode:** the release gate (`tsc --noEmit`, lint, tests, build, or the stack's equivalents) must pass with real output shown. Offer the built-in `/code-review` on the branch diff before the final commit.
- **Wrap-up**, per the project's CLAUDE.md: update `04-current-sprint.md`, `02-decisions.md`, `01-architecture.md`, then run `code-review-graph build` and `graphify update .` once, at the very end, never during active work.

## Finish

Give the user a short report:

- Mode, track (UI modes), and stack applied
- Companion skills used vs. fallbacks
- Files created or changed, grouped by batch, with commit hashes
- Gate results (each command and its pass/fail output), screenshot paths
- Rejected suggestions logged against the guardrails
- Open items: unanswered questions, placeholder content the user must supply, `[inferred]` user-journey decisions still unconfirmed, and the next suggested mode
