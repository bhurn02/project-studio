# Intake: inspection checklist and question scripts

Read only during intake. Write nothing until the user answers.

## 1. Inspection checklist

Run these from the project root and keep the output short. They run as written on Linux and macOS; on Windows, use the Bash tool (Git Bash) or the PowerShell equivalents.

```bash
git rev-parse --is-inside-work-tree 2>/dev/null && git branch --show-current && git status --short | head -20
ls -a
ls CLAUDE.md AGENTS.md PRODUCT.md DESIGN.md .cursor/rules 2>/dev/null
ls docs docs/memory 2>/dev/null
ls package.json composer.json *.csproj *.sln next.config.* vite.config.* tailwind.config.* postcss.config.* 2>/dev/null
ls .gitignore .graphifyignore .code-review-graphignore graphify-out .code-review-graph .worktrees worktrees 2>/dev/null
grep -l "impeccable:product-schema" PRODUCT.md 2>/dev/null
ls -d doc docs document documents documentation Docs Documentation .cursorrules 2>/dev/null
python <project-studio-dir>/scripts/icm_check.py | tail -1   # ICM state: none, partial or outdated, or current
```

UI route discovery (first hit per row is enough; cap each at 30 lines):

| Stack | Look for |
|---|---|
| Next.js App Router | `src/app/**/page.tsx`, `app/**/page.tsx`, `layout.tsx` route groups like `(admin)` |
| Next.js Pages / Vite React | `pages/**/*.tsx`, `src/routes/**`, `src/pages/**` |
| PHP | `pages/**/*.php`, `public/**/*.php`, `views/**`, `resources/views/**/*.blade.php` |
| .NET | `Pages/**/*.cshtml`, `Views/**/*.cshtml`, `**/*.razor` |
| Static | `*.html` at the root or in `public/` |

CDN check on existing code (feeds the guardrail list; do not fix during intake):

```bash
grep -rInE "cdn\.tailwindcss\.com|fonts\.googleapis\.com|fonts\.gstatic\.com|unpkg\.com|cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com" --include=*.{html,tsx,jsx,ts,js,php,cshtml,razor,css} . 2>/dev/null | grep -v node_modules | head
```

## 2. Mode evidence

Report what you found as a short table, then propose one mode:

| Signal | Points to |
|---|---|
| No `docs/`, no routes, empty or near-empty repo | `new-project` |
| Code exists, `icm_check.py` says none, partial or outdated (no or old `CLAUDE.md`, no Cursor rule or only `.cursorrules`, no `docs/memory/`, missing ignore files or graphs), or the user says "set up ICM", "add memory", "refresh our rules", "install the graphs", "onboard this repo" | `icm-setup` |
| PRD or specs in `docs/`, `docs/memory/` present, routes absent or only a default scaffold page | `baseline-ui` |
| Real routes with styled screens, user says "new look", "overhaul", "rebrand", "start the UI over" | `redesign` |
| User asks to see options, mockups or "a few designs to choose from" before the build | `baseline-ui` (no real UI yet) or `redesign` (UI exists), with mockups on |
| Real routes, user says "polish", "tighten", "clean up", "fix spacing", names specific components | `refine` |
| Docs and UI both missing but the user names a UI task | `new-project` first (it runs `ux-flow` after the PRD), then offer `baseline-ui` |
| PRD present, no real UI, no `docs/<slug>/03-user-journey.md`, App / Admin product | `ux-flow`, then `baseline-ui` |
| Real routes, user says "navigation", "menu", "sidebar", "flow", "IA", "too many clicks", "users get lost", "wireframes", or asks to restructure before restyling | `ux-flow` |
| Existing app, user says "review", "audit", "what's wrong", "health check", "before we change anything", or cannot say which fix comes first | `audit` |
| User asks for a README, user guide, help docs, SOPs, a runbook, an admin guide or a manual | `docs` |
| User says "open source", "release", "publish", "market", "promote", "launch", "get stars", or "write the README for the launch" | `launch` |
| UI changes the user wants are unclear and the app is large or inherited | `audit` first, then the mode its report recommends |
| User says "backend", "API", "domain model", "database", "switch database", "spaghetti", "business logic everywhere", "decouple", or asks for a backend that survives a redesign | `backend` (New track) |
| Inspection finds SQL, `DB::`, an ORM call or a database client import in controllers, views, pages or components, or an audit finding names `backend` | `backend` (Untangle track) |

`impeccable` counts as initialized only when `PRODUCT.md` exists and contains `<!-- impeccable:product-schema`. A `DESIGN.md` alone does not count. Record the result in the ledger; the UI modes use it to decide whether to run `impeccable init`.

## 3. Question scripts

Ask with the AskUserQuestion tool when available (at most four questions per call, the recommended option first and labelled "(Recommended)"). Fill in anything the repo already proves and ask the user to confirm it rather than asking from scratch.

### Mode confirmation (always first)

> I found: <evidence, one line each>. This looks like **<mode>**. Is that right?
> 1. `new-project`: discovery, PRD, user journey and ADRs, ICM scaffold, graph tooling
> 2. `baseline-ui`: first UI and design system from the existing docs
> 3. `redesign`: new look and new structure for existing screens (or one of the two)
> 4. `refine`: polish existing screens without layout changes
> 5. `ux-flow`: menus, screen transitions, containers and low-fidelity wireframes, before any styling
> 6. `audit`: findings-only review of structure, flows, UI, accessibility and docs; changes nothing
> 7. `docs`: a README, user guides and SOPs, or a manual, verified against the code
> 8. `backend`: domain model, use-case contracts and ports and adapters for a new backend, or an existing backend untangled one slice at a time
> 9. `icm-setup`: an existing project's graph tools, Claude Code and Cursor rules, memory from its docs, ignore files and graphs, created or brought up to date
> 10. `launch`: positioning, a sanitized public repo, and draft posts for an open-source Git project or a web app

The AskUserQuestion tool takes at most four options. Offer the proposed mode first, then the three most plausible others. Name `ux-flow` and `launch` in the question text as well, so either is easy to pick alongside those four. The user can still name any other mode through "Other".

### `new-project`

Round 1, discovery:
1. What are you building, in one or two sentences, and for whom?
2. What problem does it replace or fix today (a legacy tool, a spreadsheet, nothing)?
3. What is the first release: the smallest slice that would be useful on its own?
4. Project name and slug (used for `docs/<slug>/`)?

Round 2, stack and setup:
1. Stack: **Next.js + Supabase + offline Tailwind CSS (Recommended)**, PHP + MSSQL, .NET (ASP.NET Core / Razor + MSSQL), or other (name it).
2. Deploy target: Vercel, on-premise Windows Server / IIS, both (dual deployment), undecided.
3. Git: initialize a repo here, already a repo, or connect to an existing remote?
4. Parallel work: set up git worktrees now (only if you plan to run branches side by side)?

Round 3, only if gaps remain: roles and permissions, data sensitivity (PII, payments), hard constraints (legacy parity, offline use, accessibility level).

### `icm-setup`

The questions in `icm-setup.md` section 1: agents (Claude Code, Cursor, or both), doc sources, the project-studio guardrails, and installs for a missing CLI. Show the `icm_check.py` summary line first and state the product name and stack it inferred.

### `baseline-ui`

1. Track: **Public / Marketing** or **App / Admin**? If both, which first (one track per run)?
2. Which routes or shells are in this run? (Offer the list found in the specs.)
3. Any binding visual constraints: an existing brand, logo, required fonts or colors, a reference you like, or "none, give it a distinct direction"?
4. App / Admin only: should Batch B0 build a functional baseline (routes, shells, guards, labeled sample data) before any design work? (Recommended: yes when the shells do not exist yet.)
5. (Second round.) Mockups first? Batch BM renders candidate looks on one real screen (two from `frontend-design`, one from `ui-ux-pro-max` when installed) so the user picks the look before the build. Options: **3 candidates** (recommended when no brand or `DESIGN.md` fixes the look), **2 candidates**, **4 candidates**, **no mockups** (recommended when binding constraints already fix the look). Details in `mockups.md`.

### `redesign`

1. Which screens or routes are in scope? (Offer the discovered list.)
2. Are these public or marketing pages, or internal app or admin screens? (Decides `cro` and `fixing-metadata`.)
3. What must survive: copy, component APIs, routes, data contracts? (Layout, section order and containers change by default in a redesign; list them here only if the user wants them kept.)
4. What changes: **new look and new structure (new world)**, **new structure, current look (structure only)**, or **new look, current structure (look only)**? Recommend new world by default; structure only when a confirmed `03-user-journey.md` exists and the complaint is navigation, flow or clutter rather than the look. Offer look only last, and record it only when the user says the structure is fine.
5. (Second round, only when the answer to 4 is new world and there is no confirmed `03-user-journey.md`.) run `ux-flow` first to plan the structure (recommended for App / Admin screens and any multi-section page), or plan it inside R1 with the Recompose step? Say plainly that skipping both yields a reskin.
6. (Second round, new world or look only.) Mockups first? Batch RM renders candidate looks on the target structure and the user picks one before R1 builds it. Same options and recommendation as `baseline-ui` question 5. Never offered for structure only.

### `ux-flow`

Scope only. The business-rule questions come after the blueprint (U1 step 3 in `ux-flow.md`), so keep this round to one or two questions.

1. Which roles or modules are in scope? (Offer the roles and route groups found; Recommended: all of them, so the menu taxonomy is designed as one system.)
2. Brownfield only: where should the result go next if the blueprint changes navigation: straight into `redesign`, or stop after the document?

### `refine`

1. Which routes or components are in scope?
2. What bothers you most today (spacing, type, contrast, motion, copy, states)?
3. Confirm: layout, section order and navigation stay as they are. (If the user wants those changed, offer `redesign`.)

### `audit`

The four questions in `audit.md` section 2: areas, routes in scope, how to run the app, report destination. Also confirm whether the build may run.

### `docs`

The questions in `docs.md` section 1: deliverable, then the README vibe, or roles, output folder, deployment profile and visual aids for Guides and Manual. If the request already names the deliverable or the vibe, state it and confirm instead of asking. A README whose purpose is a public release is `launch`, not `docs`.

### `launch`

The questions in `launch.md` section 1: target type, slug, whether this run commercializes, and which L4 channels are in scope. If the request already names the target type, state it and confirm instead of asking. L4 later adds directory rows and community drafts. Those stay drafts. Nothing is submitted from intake.

### `backend`

The four questions in `backend.md` section 2: track, stack and language version, what must be swappable, and the S0 scope for Untangle. State the track and stack the inspection points to and ask for confirmation.

To spot tangles during inspection (read only, cap at 20 lines):

```bash
grep -rlnE "DB::|->query\(|sqlsrv_|new PDO|@supabase/supabase-js|createClient\(|SqlConnection|DbContext" --include=*.{php,ts,tsx,js,jsx,cs} app/Http resources/views src/app src/components src/pages pages Controllers Pages Views 2>/dev/null | head -20
```

## 4. No ledger file yet (any mode except `new-project` and `icm-setup`)

If `docs/memory/04-current-sprint.md` does not exist (a project without `docs/`, or one never scaffolded by this skill), ask once:

> This project has no `docs/memory/04-current-sprint.md`. Create it with only the `## project-studio` ledger section, so `/project-studio resume` works after `/clear`? (Recommended: yes)

- **Yes:** create `docs/memory/04-current-sprint.md` containing a title line and the ledger section only. Do not create the other memory files; that is `new-project` scaffolding.
- **No:** keep the ledger in the conversation, stay in one session through the mode's last batch, and do not suggest `/clear` at checkpoints. Say once that `resume` will not work for this run.

## 4a. Ledger already has a run

When `docs/memory/04-current-sprint.md` already has a `## project-studio` section and the user asks for a mode, check its batch table before writing anything.

- **Same mode, open rows:** that is a resume. Follow "Resume" in `gate-and-wrap-up.md`.
- **Different mode, open rows:** ask once, recommended option first:
  > The ledger has an unfinished `<mode>` run (next: <batch>). 1. Finish it first, then start `<new mode>` (Recommended when the open batch is the run's last). 2. Park it and start `<new mode>` now; resume brings it back when `<new mode>` is done.
  - **Park:** move the existing run's lines and table, unchanged, under `### Parked run: <mode> (parked YYYY-MM-DD HH:mm:ss, next: <batch>)` at the bottom of the section. Write the new run's fields and table at the top. Never delete or rewrite the parked lines.
- **Same mode, restart:** when the user throws the open run away and starts the same mode over (for example a new look after rejecting the old one), move the old run's lines and table under `### Superseded run: <mode> (superseded YYYY-MM-DD HH:mm:ss by the run above)`. Never label it `Parked`: a parked run is offered back by resume, a superseded one never is. In the same edit, close any handoff note outside the `## project-studio` section that tells the next session to resume the old run (add a `Superseded YYYY-MM-DD HH:mm:ss: see the project-studio ledger.` line under its heading), so no second "resume here" competes with the ledger.
- **Every row done:** move the old run under `### Earlier run: <mode> (finished YYYY-MM-DD HH:mm:ss)` at the bottom and write the new run at the top. No question needed.
- The project's own sprint fields outside the `## project-studio` section (initiative, branch, scope, locked items) stay as they are. When the project's rules say only sprint-listed work is in scope (a common `CLAUDE.md` rule), the new run's ledger fields are that listing: say so in one line, and ask before also editing the project's own sprint header.
- **Branch:** if the project records a branch for the open run and the new mode would change other files, recommend a new branch for the new run (`git switch -c <mode>/<topic>` from the current branch), and ask before creating it.

## 5. After the answers

- Summarize the settings in three to six lines and ask for a go-ahead only if something was inferred rather than answered.
- Record mode, track, stack, scope, binding constraints, impeccable init status, and the companion-skill check in the ledger section of `docs/memory/04-current-sprint.md`:

```markdown
## project-studio

- **Started:** YYYY-MM-DD HH:mm:ss
- **Mode / track:** <mode> / <track or n/a> (redesign also records: structure-only | new world; audit records the areas; docs records the deliverable and vibe or settings; backend records New | Untangle, the swappable dependencies, and the depth after S1; icm-setup records the starting state, the agents, guardrails yes | no, and installs yes | skipped; launch records Open-Source Git Project | Web App / Commercial Product, commercializing yes | no, and the L4 channels)
- **Stack:** <stack>
- **Scope:** <routes or deliverables>
- **Binding constraints:** <list or none>
- **User journey:** `docs/<slug>/03-user-journey.md` (<ts>) | none
- **Test data:** per route in scope: period, filters, record (for example `/reports: March 2026, all sites, invoice INV-1042`), `n/a (static)` for routes with no data, or `not set` (the final gate or A2 asks once and fills it in)
- **impeccable initialized:** yes | no (init runs in <batch>)
- **Mockups:** off | on (BM or RM, <n> candidates); after the pick: `Direction: <slot> <name> (<source>), picked <ts>`
- **Companions:** found <list>; fallback <list>

- **Routed in:** <ADR or backlog ids whose Target is a batch of this run, found by the resume search, or none>

| Batch | Status | Commit | Notes |
|---|---|---|---|
| <id> | pending | | |

Notes stay one line (about 150 characters). Batch detail (what changed, checks, screenshots) goes in `docs/memory/log/YYYY-MM.md` under a heading for the run, and the note links to it. When the run finishes, it stays as the active section until the next run starts; then it moves to `archive/` with one line left in the sprint file.

**Rejected suggestions:** <skill: suggestion, rule it broke>
**Open items:** <list>
```
