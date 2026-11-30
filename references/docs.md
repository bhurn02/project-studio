# Mode 7: docs (README, guides, SOPs, manual)

Read during the `docs` mode. One deliverable per run: **README**, **Guides** (modular Markdown with an index) or **Manual** (one multi-role `manual.md`, packaged when tools allow). Every command, route, label, field, permission, setting and claim traces to a source line; anything that does not is corrected, deleted or marked `UNVERIFIED(<what to check>)`.

## 1. Intake questions

Ask with AskUserQuestion, recommended option first:

1. **Deliverable:** README, Guides, or Manual. (Recommend what the request named; otherwise README for a repo without one, Guides for an app with several roles.)
2. **README only, vibe:**
   1. **Visual with diagrams and GIFs:** hero demo, Mermaid architecture diagram, VHS terminal GIF or a short UI recording, light and dark images
   2. **Minimal and technical:** quickstart right under the pitch, CLI or API tables, no marketing prose
   3. **Clean and recruiter-friendly:** problem, architecture and stack, engineering trade-offs and decisions
   4. **Design system or UI spec:** tokens, component states, layout rules, usage snippets

   Recommend 2 for libraries and CLIs, 3 for portfolio apps, 4 when `DESIGN.md` exists and the repo is a component library, 1 otherwise.
3. **Guides and Manual only:** roles to cover (offer the roles found in code; Recommended: all), output folder (default `docs/guide/` for Guides, `docs/manual/` for Manual), deployment profile when the code has more than one (single profile, or both with difference callouts), and visual aids (on by default: Playwright screenshots, VHS terminal stills, Mermaid; the user can say "no visuals" or keep a subset).

Record the deliverable, vibe or settings, and output folder in the ledger. The ledger's topic map, visual slots and `UNVERIFIED` list carry between batches, so a resumed batch reads them instead of re-deriving.

## 2. Inputs from earlier modes

Read in targeted slices, before any code:

| Input | Used for |
|---|---|
| PRD (`docs/<slug>/01-prd.md`) | Audience, problem, first-release scope, roles |
| `docs/<slug>/03-user-journey.md` | Role names, menu paths, screen inventory, the five states (they become Expected result lines and Troubleshooting rows) |
| `DESIGN.md`, token files | Vibe 4 token tables and component states |
| `docs/memory/02-decisions.md` | Vibe 3 trade-offs, Explanation pages |
| `docs/memory/01-architecture.md` | Architecture overview, Mermaid nodes |
| Latest `docs/audit/*-audit.md` | Known issues: never document a broken flow as working; Critical findings go to the user before D2 |
| `.claude/product-marketing-context.md` | README positioning, if a previous run wrote it |

These are leads, not proof. A journey item tagged `[inferred]` is documented only when the code confirms it. When the code and a doc disagree, the code wins and the doc gap goes to "Open items".

## 3. D1: Ground

### README

1. **Positioning notes.** Reuse `.claude/product-marketing-context.md` (or `.cursor/`) when it exists; set its `README vibe` field to the chosen vibe. Otherwise draft it from the inputs above and the repo (manifests, existing README, `CLAUDE.md`): target reader, the painful problem, technical differentiators, alternatives (including "by hand"), and one primary call to action. Cite a source file for each point. Ask 1 to 3 questions only when the audience, problem or call to action is missing. `product-marketing`, if found, runs this step with the same output path.
2. **Factual skeleton.** From manifests, lockfile, `.env.example`, entry points and the tree: real install and run commands for the lockfile's package manager, required env vars, prerequisites and versions, an architecture overview from the real folders, and a quickstart that works on a clean machine. Vibe material: commands worth demoing and module edges (1), the full CLI flag set or public API (2), the stack and evidence of decisions (3), where tokens, themes and components live (4). Never invent a flag, endpoint, key, script, module, token or component: write `TODO(verify)` and keep going.

### Guides and Manual

1. **Roles from code:** role enums, roles tables, RLS policies, middleware and route-group guards, permission helpers. List each with the file that defines it, using the code's names plus a readable label.
2. **Surfaces per role:** routes, screens, server actions, CLI commands and admin settings each role reaches, with file references.
3. **Diataxis topic map.** First "yes" decides the type:

   | # | Question | Type |
   |---|---|---|
   | 1 | Is the goal to learn the product rather than finish a work task? | Tutorial |
   | 2 | Does the reader perform one task with a clear end state? | How-To (SOP) |
   | 3 | Is it a lookup: fields, statuses, permissions, settings, env vars, errors? | Reference |
   | 4 | Does it explain why, or how parts relate? | Explanation |

   Separation rules: no theory inside SOP steps (link an Explanation instead), no procedures in Reference, one path per Tutorial, no numbered steps in Explanations, one task per SOP (a title that needs "and" is two SOPs), task-specific Troubleshooting stays with its SOP.
4. **Roles in the map:** each SOP belongs to the least-privileged role that can do it (others listed in its badge); order roles least to most privileged; a lower role's SOP never sends the reader to a higher role's screen (name the prerequisite and link that role's SOP instead); Reference tables are shared, procedures are per role.
5. **Deployment profiles.** Find how the code switches profiles (an env flag, separate auth providers, a separate data layer, conditional UI, label overrides). Tag each topic `shared`, `<profile>-only`, or `shared` with a variant or a label override. Single-profile output drops the other profile entirely; dual output adds a "Deployment differences" Reference page. Every difference cites the flag or file that causes it.
6. Write the map to the ledger: role · type · topic · source files · deployment tag. For Manual, also fix the chapter order: overview, one part per role from least privileged, then Reference and Explanation appendices.

## 4. D2: Draft

### README by vibe

One primary call to action above the fold, a one or two line outcome hook, every benefit backed by a fact from D1 (swap test: if a competing repo could paste the sentence unchanged, rewrite it with proof from this one), at most a few badges that carry signal (CI, version, license), no empty headings. `copywriting` and `cro`, if found, apply inside the vibe's structure.

| Vibe | Structure |
|---|---|
| 1 Visual | title and hook · call to action · hero demo · problem or before and after · 30-second quickstart · Mermaid architecture · 3 to 5 outcome-first capabilities · FAQ, configuration, license |
| 2 Minimal | title and one-line pitch · install and quickstart code block · usage examples · CLI or API tables · env var table · license |
| 3 Recruiter | title and hook · problem · 3 to 5 outcome bullets · architecture · stack (with why, when the repo shows it) · trade-offs and decisions (from ADRs only) · quickstart · roadmap (only if the repo supports it) · license |
| 4 Design system | title and purpose · install or import · token tables from the real token files · component inventory with states (default, hover, focus, active, disabled, error, loading) · layout rules · usage snippets · accessibility notes · license |

Vibe 1 visuals: a short VHS `.tape` of verified commands (`Output docs/demo.gif`) for terminal tools; for GUI apps a `<!-- TODO(capture): ... -->` slot for a clean loop under 10 seconds; a native `mermaid` block whose every node is a real file, folder, service or dependency, with no hard-coded colors; screenshots as `<picture>` with dark and light `<source>` tags.

### Guides and Manual pages

Draft one topic at a time from the map, reading its source first (page component, action or handler, validation schema, tests).

Every SOP has, in order: a metadata header (Guides: YAML front matter with `title`, `type`, `roles`, `deployment`, `product_version`, `last_verified`, `source`; Manual: one italic "Applies to" line), a role badge (role, also available to, permission key from source, deployment), **Before you start** (signed-in role with a link to the sign-in SOP, required data, required settings), numbered **Steps** (one action each, imperative verb first, exact UI labels in **bold** copied from the component or locale file, menu paths as **Settings** > **Users**), an **Expected result:** line after each step with a visible outcome, **Result**, a **Troubleshooting** table (symptom · likely cause · fix) built from real error strings and guards, and **Related** links (Reference, Explanation, index).

Reference field tables: field · type · required · rules (from the schema) · who can edit · notes. Tutorials take one path on demo data and end with "What you learned" and next steps. Explanations are prose and diagrams, no steps.

**Reader test** before the batch closes: re-read each page as a first-time user of that role and fix skipped navigation, undefined terms, steps that need a permission the role lacks, missing Expected result lines, and fields named before the step that shows them.

### Visual slots (when visual aids are on)

Add a visual only where it removes ambiguity: a role's first view of a screen, screens with more than about five controls, dialogs and wizards, state changes the reader must confirm, lifecycles and permission matrices. Record each slot in the ledger: asset path, script path, page.

- **Names:** `assets/<role>-<task>-<nn>-<state>.png`, `assets/cli-<runbook>-<nn>-<state>.png`, lowercase kebab-case, `shared` as the role for screens every role sees, a profile suffix when a screen differs by profile.
- **Playwright** scripts in `<output-dir>/.capture/`: viewport 1280x800 (390x844 for mobile-only flows), device scale factor 2, light color scheme, fixed locale and timezone, animations disabled by injected CSS, `wait_for_load_state("networkidle")` plus a wait on the target element. Demo data only: fictional names on `example.com`, credentials from env vars (never in the script), masks for tokens, IDs and timestamps that cannot be seeded, dev overlays closed. Optional numbered callouts: a fixed-position ring and badge drawn over each target's bounding box (red `#D93025` with a white edge, numbered in reading order, at most about six), with selectors by role, label or test ID, and a script that throws when a target is missing so a renamed control fails the run.
- **VHS** stills for CLI and admin runbooks: no `Output` line (no GIF), `Screenshot <output-dir>/assets/<name>.png`, a light theme, `Hide` and `Show` around setup that would leak paths or secrets, verified commands only, demo databases only.
- **Mermaid:** `stateDiagram-v2` for lifecycles, a Markdown table for permission matrices, `flowchart LR` with a subgraph per profile for topologies, `sequenceDiagram` for hand-offs between roles. Real enum values, role and service names; no colors or `%%{init}%%`; under about 15 nodes.
- **In the page:** `![<alt text>](assets/<name>.png)` (relative to the page's folder) and, under it, an **On this screen** block that explains each numbered callout. Alt text under about 125 characters naming the screen and what the callouts mark; never empty, never "screenshot of".

## 5. D3: Render and fact-check

1. **Render** (skip when visuals are off): create `<output-dir>/assets/` first (VHS writes nothing into a missing folder), start the app (through `webapp-testing`'s `with_server.py` when found), run each Playwright script, run `vhs <file>.tape` for each tape. For Manual, pre-render Mermaid to PNG for packaging (`npx -y @mermaid-js/mermaid-cli -i <file>.mmd -o assets/diagram-<name>.png -b white -s 2`, when Node is available) and keep the fenced block in `manual.md`.
2. **Capture that cannot run here** (no server, browser, `vhs`, credentials or seed data): replace the image with `<!-- TODO(capture): assets/<name>.png. Run <exact command> after <precondition>. Shows: <what>. -->` so no broken link ships, and fold the callout text into the step if it no longer reads alone.
3. **Fact-check checklist** (read code only, change nothing in the app; `dx-fact-check`, if found, runs against these files with the same list). Record each claim in the ledger as `claim · page · file:line · confirmed | corrected | removed | unverified`.

   | Area | Check |
   |---|---|
   | Routes and navigation | Every URL exists as a route; menu paths match the nav component (labels, nesting, order); role- or flag-hidden items appear only for those who see them; post-action redirects match the code |
   | UI labels | Bold labels match the rendered string exactly (JSX, locale files, constants); stateful buttons shown at rest in steps; quoted toasts and errors match the source |
   | Forms | Field labels, types, required flags, validation rules, options and defaults match the form and its schema |
   | Roles and permissions | Every role exists in code; every "who can" claim is backed by a **server-side** guard; badges and the permission matrix agree |
   | Terminology | Configurable labels match the override mechanism; each page uses its profile's label |
   | Settings and commands | Env vars are read in source or in `.env.example`; settings exist with the stated default; every command, script and flag exists (`package.json`, Makefile, `--help`); versions match manifests |
   | Profiles | Each difference callout cites a branch on the profile switch; single-profile output has no trace of the other profile |
   | Diagrams | States and transitions match the enum and the functions that change status; topology nodes exist in config |
   | README specifics | Every `.tape` command, Mermaid node and edge, token name and value, and trade-off rationale (from an ADR or code, not invented) |

4. **Verdicts:** confirmed claims stay; contradicted claims are corrected to the code; claims about things that do not exist are deleted (with any step that depends on them); ambiguous ones (runtime config, database-driven labels, an external identity provider) become `UNVERIFIED(<what to check>)` and go to the user. Resolve every `TODO(verify)`. **Do not start D4 while an `UNVERIFIED` tag remains in prose without the user's acknowledgement.** Ask only about items that block a whole SOP.
5. **Asset check:** every image reference resolves relative to its own page to a non-empty file; no orphan PNG in `assets/`; no GIF except a Vibe 1 README demo; every unrendered slot is a `TODO(capture)` comment; open each PNG once (right screen, callouts on the right controls, no personal data, no dev overlays, light mode).

## 6. D4: Polish and package

**Polish prose only** (`stop-slop` and `copy-editing`, if found, apply on top):

- Cut filler: "seamless", "robust", "effortless", "leverage", "empower", "unlock", "delve", "elevate", "streamline", "intuitive", "cutting-edge", "game-changer", "simply", "just", "easily".
- Cut AI patterns: "it's not X, it's Y" reveals, "no X, no Y, no Z" lists, sentences that trail into extra comma clauses. Prefer active verbs.
- Steps start with parallel imperative verbs (Select, Enter, Open, Run, Confirm); outcomes live in the Expected result line.
- Formatting: UI labels in **bold** as rendered, menu paths with **>**, keys as `<kbd>Ctrl</kbd>`, typed values, paths, env vars and commands in `code`.
- Role names and terminology match the D1 ledger on every page.
- `product-marketing` framing applies only to the README and to the Manual's "Who this guide is for" overview, never to SOPs, Reference, Troubleshooting or Explanations.

Never change in this batch: commands, routes, labels, field names, env vars, paths, token values, versions, Mermaid syntax, `.tape` or capture scripts, or anything D3 verified. Never reintroduce a claim D3 removed.

**Package:**

- **README:** write `README.md` (and `docs/demo.tape` for Vibe 1; tell the user to render it with `vhs docs/demo.tape`).
- **Guides:** `<output-dir>/index.md` grouped by role, then type, one line per page and a profile tag where a page is profile-specific; pages in `tutorials/`, `how-to/`, `reference/`, `explanation/`, named `<role>-<task>.md`; relative links only, every page links back to the index, every SOP links its Reference and Explanation pages.
- **Manual:** `<output-dir>/manual.md` in the D1 chapter order: title line with version, profile and verification date; "Who this guide is for"; "How to use this manual" (formatting conventions); contents; Part 1 Getting started; one part per role; appendices for Reference, Concepts, Deployment differences (dual only) and a Glossary. Then `docx` (real Heading 1 to 3 styles so the contents generate, images at page width with alt text, real numbered lists, header with the product name, page-number footer) and `pdf` (from the `.docx` or `manual.md`, bookmarks per chapter), each only if found. Neither found: keep `manual.md` and give one conversion command for a converter that is installed here (check first, for example `pandoc`), or say none is.
- Keep the capture scripts so the visuals can be re-rendered after a UI change. Run the asset check once more on the packaged output.

## 7. Checkpoint

Rules scan on every written file (dashes count in docs too; Mermaid and code blocks are not exempt from the dash rule in this project). Ledger rows done with the fact-check counts. Commit the deliverable, assets and capture scripts by name (`Docs D<n>: <what>`), and ask before pushing. Positioning notes under `.claude/` are local working files: ask before committing them.
