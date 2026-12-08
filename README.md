# project-studio

**Start with an idea, and your coding agent plans, designs and builds the first version with you.** The `new-project` mode brainstorms the idea one question at a time, then writes the PRD, user journey and decision records before any code, so you don't need to know how to write them.

**If you're a developer, this is the part nobody taught you:** requirements, user flows, wireframes, a design system and documentation, brought in at any point in a project, whether it's a new build, an enhancement or a review of what you already have.

Your agent inspects the repo, proposes one of ten modes, asks before it writes a file, and works in checkpointed batches you can resume after a context reset.

```bash
npx skills add bhurn02/project-studio -g
```

Then type `/project-studio` in your agent, or ask it to "use project-studio" on a project.

[![check](https://github.com/bhurn02/project-studio/actions/workflows/check.yml/badge.svg)](https://github.com/bhurn02/project-studio/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Why I built this

I could always write the code. What I never learned properly was everything around it: a PRD before the first commit, navigation that follows how people work instead of how the tables are named, a first UI that doesn't look generated, and decision records that stay current after week two. I suspect a lot of developers are in the same spot.

On a recent project I closed those gaps by stacking skills in a fixed order, batch after batch, with memory files to carry context between sessions. That project ended up with 41 architecture decision records, 18 product, spec and design documents, and a UI rebuilt in four batches. Partway through I noticed I was orchestrating the same chain every time, so I packaged it as one skill.

Its first real run rebuilt the UI of a legacy Laravel 7 app at work in four checkpointed batches (design system, motion, dialogs and undo, wording and accessibility), resumed across sessions, and fixed three bugs it found on the way.

Each stage of a project gets its own mode, gates and checks:

| Stage | The gap | With project-studio |
|---|---|---|
| Start (`new-project`) | Code starts before scope is agreed | A PRD, user journey, delivery plan and ADRs, each approved at a gate, then an ICM memory scaffold and graph tooling |
| ICM setup (`icm-setup`) | An existing repo has no agent rules or memory, or they drifted from the code | Graph tools installed and registered, Claude Code and Cursor rules, `docs/memory/01` to `05` built from your own docs with a source on every fact, ignore files, and graphs built from the code without AI |
| Structure (`ux-flow`) | Menus mirror tables, flows take too many clicks | Role-based menu trees, shell and container choices, transitions, and wireframes with five states per screen, all before any styling |
| First UI (`baseline-ui`) | The first screens look like a template | A named visual direction (optionally picked by you from rendered mockups), a design system recorded in `DESIGN.md`, and routes built from the user journey |
| Backend (`backend`) | Queries and rules end up in controllers and pages, so a redesign or a database change means a rewrite | A domain model, use-case contracts and ports and adapters, with a written principles record and ADRs; existing backends are untangled one test-pinned slice at a time |
| Rework (`redesign`) | A new look breaks navigation, or a navigation fix forces a new look | A new-world variant for a fresh look, or the Structure-only track: rebuilt menus, containers and states that keep the current look |
| Polish (`refine`) | Polish drifts into layout changes | Layout, section order and navigation stay fixed; anything structural is stopped and offered as a `redesign` |
| Review (`audit`) | You inherit an app and don't know which problem to fix first | A findings-only report with evidence, a severity and the mode that fixes each finding, in a suggested order; no file outside the report is touched |
| Document (`docs`) | Docs drift from the code, or never get written | A README in one of four styles, or user guides, SOPs and a manual, with every command, label, role and screenshot checked against the code |
| Continuity | Context is lost after `/clear` | A ledger in `docs/memory/04-current-sprint.md` records mode, answers and batch status; `/project-studio resume` picks up at the next open batch |
| Verification | Style rules live in your head | `scripts/rules_scan.py` fails a checkpoint on CDN links, banned gradients and dashes; `scripts/viewport_audit.py` fails the final batch on header overlap, text collisions, clipped text and horizontal scroll; `scripts/layer_check.py` fails a `backend` gate when business rules import the UI, framework or database |

## Works with your agent

project-studio is plain Markdown plus three Python scripts, packaged in the Agent Skills `SKILL.md` format. Agents that support that format can load it, including Claude Code, Cursor, Codex CLI, Windsurf, OpenCode and GitHub Copilot, as well as any setup that reads a shared `.agents/skills` folder.

`npx skills add` detects the agents on your machine and installs into each one's skills folder; pass `-a <agent>` to choose. The common user-level folders:

| Folder | Read by |
|---|---|
| `~/.claude/skills/` | Claude Code |
| `~/.cursor/skills/` | Cursor |
| `~/.agents/skills/` | Agents and setups that share the `.agents/skills` folder |

The instructions are written against Claude Code's tools (`AskUserQuestion`, `/clear`, the built-in `/code-review`), and that is where the skill has been run. Other agents follow the same steps with their own question prompt and context reset. Companion skills are looked up in `.claude/skills`, `.cursor/skills`, `~/.claude/skills`, `~/.cursor/skills` and `~/.agents/skills`; anything not found there uses its inline fallback.

## Quickstart

1. **Install** (all your projects):

   ```bash
   npx skills add bhurn02/project-studio -g
   ```

   Drop `-g` to install into the current project only. The same command works on Windows, Linux and macOS.

   **Fallback without Node.js** (Claude Code path shown; use your agent's folder from the table above):

   ```bash
   git clone https://github.com/bhurn02/project-studio.git ~/.claude/skills/project-studio
   ```

   In PowerShell, use `"$HOME\.claude\skills\project-studio"` as the target.

2. **Run it** inside a project:

   ```text
   /project-studio
   ```

   You can also just describe the job ("start a new project", "our admin menu is cluttered", "polish the pricing page"). The skill inspects the repo, proposes a mode with its evidence, and waits for your answers.

3. **Continue after a checkpoint:**

   ```text
   /clear
   /project-studio resume
   ```

## The ten modes

| Mode | Use it when | What you get |
|---|---|---|
| `new-project` | The repo is empty or has no docs | `docs/<slug>/01-prd.md`, `03-user-journey.md`, `02-delivery-plan.md`, ADRs, `CLAUDE.md` with ICM memory, `docs/memory/01` to `05`, ignore files, graphify and code-review-graph set up |
| `icm-setup` | Code exists but the ICM setup is missing, partial or outdated | `scripts/icm_check.py` shows what is missing or outdated; then graphify and code-review-graph installed if missing and registered for Claude Code and Cursor, `CLAUDE.md` and `.cursor/rules/icm-memory.mdc` created or merged section by section, `docs/memory/01` to `05` created or updated from `doc`, `docs` or `documentation` folders (an old root `.cursorrules` is read and imported, never written; a pre-ICM `memory-bank/` is never read), ignore files in a marked block, and `code-review-graph build` plus `graphify update .` (no AI) |
| `ux-flow` | Menus are cluttered, flows take too many clicks, or you want wireframes before styling | Role-based menu trees, shell and container choices, Mermaid transitions, ASCII wireframes with five states per screen (Populated, Loading, Empty, Inline Error, Permission-Restricted) |
| `baseline-ui` | Product docs exist but the UI does not | A first UI and design system, Public / Marketing or App / Admin track. Optional mockup batch: two to four candidate looks on one real screen, you pick one, and it is applied to every screen |
| `backend` | You want a backend that survives a front-end redesign or a database change, or an existing one has queries and rules tangled into controllers and pages | New track: `04-domain-model.md`, `05-api-contracts.md`, a principles record in `03-rules.md`, ADRs, then ports, use cases, adapters and a contract suite per port, approved before any code. Untangle track: a read-only assessment that rates each slice Safe, Careful or Leave, then one slice per batch, pinned by characterization tests before it moves. Both end with `.layers.json` enforced by `layer_check.py` |
| `redesign` | Screens exist and need a new look, or a new structure that keeps the current look | New world: rebuilt screens in a fresh visual direction, optionally picked from rendered mockups. Structure only: menus, shells, containers and states rebuilt from a confirmed user journey, current look kept. Both with before/after screenshots at three viewports |
| `refine` | Screens exist and need polish without layout changes | Spacing, type, contrast, motion, copy and missing states fixed in place |
| `audit` | You want to know what is wrong before changing anything | `docs/audit/<date>-audit.md`: findings on structure and flows, UI rules, accessibility and motion, and docs, each with evidence, severity and the mode that fixes it; viewport screenshots and gate results |
| `docs` | The project needs a README, user guides, SOPs or a manual | A README in a chosen style (visual, minimal, recruiter-friendly, design system), or role-based guides and SOPs with an index, or a manual packaged as `.docx` and `.pdf`; Playwright and VHS screenshots rendered from scripts; a fact-check of every claim against the code |
| `launch` | You want to open-source, publish, or promote a library, CLI, skill, template, or web app | `docs/<slug>/04-launch-plan.md` you sign first, a README or storefront checked against the code and live star, fork, and download counts, a sanitized GitHub repo and release, a directory checklist, and draft posts you approve before anything is submitted |

`icm-setup` ends by offering `audit`, `docs`, `ux-flow` or `backend`, whichever its assessment points to, and those modes then read the new memory files. `new-project` runs `ux-flow` after the PRD is locked, so the delivery plan is built from a confirmed screen inventory. A brownfield `ux-flow` hands off to `redesign` (Structure only by default), `refine` or `baseline-ui`, depending on what the confirmed blueprint changes. An `audit` report feeds the next mode: `ux-flow` starts from its structure findings and `refine` takes its polish findings as scope. `backend` derives its use cases from the PRD and the journey's screens, and `new-project` offers it before `baseline-ui` so screens are built on real use cases; an audit's backend findings start its Untangle assessment. `docs` reads what the other modes wrote (PRD, user journey, domain model and contracts, `DESIGN.md`, decisions, the audit) and lets the code settle every disagreement. A finished `baseline-ui`, `redesign`, or `refine` run offers `launch` when you want to open-source, publish, or promote. `launch` reads those same documents. The code settles every install command and technical claim, and a live star, fork, download, and external-use check settles every popularity claim. Posts, directory submissions, pull requests, and the GitHub Release stay drafts until you approve them.

## How a run flows

```mermaid
flowchart TD
  U["/project-studio"] --> I["Intake<br/>references/intake.md"]
  I -->|propose mode, ask| M{Mode}
  M --> NP["new-project<br/>references/new-project.md"]
  M --> AD["icm-setup<br/>references/icm-setup.md"]
  AD -->|hand off| AU
  M --> UX["ux-flow<br/>references/ux-flow.md"]
  M --> UI["baseline-ui, redesign, refine<br/>references/ui-chains.md"]
  M --> AU["audit<br/>references/audit.md"]
  M --> DO["docs<br/>references/docs.md"]
  M --> BE["backend<br/>references/backend.md"]
  M --> LN["launch<br/>references/launch.md"]
  NP -->|after the PRD| UX
  NP -->|before the UI| BE
  BE -->|use cases ready| UI
  UX -->|hand off| UI
  AU -->|suggested order| UX
  AU -->|suggested order| UI
  AU -->|backend findings| BE
  NP --> B["Batch"]
  AD --> B
  UX --> B
  UI --> B
  AU --> B
  DO --> B
  BE --> B
  LN --> B
  UI -->|publish or promote| LN
  B --> RS["scripts/rules_scan.py"]
  RS --> C["Checkpoint commit<br/>references/gate-and-wrap-up.md"]
  C --> L[("docs/memory/04-current-sprint.md<br/>ledger in your project")]
  L -->|"/project-studio resume"| B
  C -->|final UI batch| VA["scripts/viewport_audit.py<br/>1440, 834, 390 px"]
  VA --> G["Release gate: types, lint, tests, build"]
  C -->|final backend batch| LC["scripts/layer_check.py<br/>contract suites"]
  LC --> G
```

## Checkpoints and resume

Every batch ends the same way: the rules scan, a ledger update, a commit of that batch's files, and a question before any push. The ledger section in your project's `docs/memory/04-current-sprint.md` holds the mode, track, intake answers, batch table with commit hashes, rejected suggestions and open items. After `/clear`, `/project-studio resume` reads that section, restates where the run stands in one line, and starts the next open batch without asking again what the ledger already answers.

## Verification

Three scripts ship with the skill and run on Windows, Linux and macOS.

**`scripts/rules_scan.py`** runs at every checkpoint (Python 3.8+, standard library only):

```bash
python ~/.claude/skills/project-studio/scripts/rules_scan.py --changed
```

Adjust the path if your agent installed the skill elsewhere. Use `--since HEAD~1` after a commit, pass file or folder paths directly, or add `--scaffold` to also catch leftover `<placeholder>` text. On Linux and macOS, use `python3` if `python` is not on your PATH.

**`scripts/viewport_audit.py`** runs in the final batch of every UI mode and in the `audit` mode's runtime review. It loads each route at 1440x900, 834x1112 and 390x844 with Playwright, saves first-view and full-page screenshots, and fails on header overlap, text collisions, clipped text, horizontal scroll, em or en dashes, cool-hue gradients, requests to other hosts, and page errors. Run it with `--label before` and `--label after` to compare a redesign or refine.

**`scripts/icm_check.py`** runs in `icm-setup` (Python 3.8+, standard library only, read only). It finds the project's memory folder (`docs/memory/`, then `documents/`, `documentation/` or `documentations/`, never `memory-bank/`; `--memory-dir` overrides) and compares a project's `CLAUDE.md`, Cursor rule, memory files `01` to `05` and ignore files with the templates and marks each `ok`, `missing`, `outdated` (with the reason, such as a memory file the rules never load or a wrap-up without the graph commands) or `legacy` (`.cursorrules`). It also lists the doc folders memory is built from and whether the graph tools, graphs and MCP entries are in place. `--strict` exits 1 on a problem, so CI can keep a project's setup current:

```bash
python ~/.claude/skills/project-studio/scripts/icm_check.py --strict
```

**`scripts/layer_check.py`** runs in the `backend` gate (Python 3.8+, standard library only). It reads the project's `.layers.json` and fails when files in the core folders import the UI, the web framework or a database client, or when pages and controllers reach the database directly. It reads imports from TypeScript and JavaScript, PHP, C# and Python. `--init nextjs`, `--init laravel` or `--init dotnet` writes a starter rules file, and the project commits it so the boundary stays enforced after the session ends:

```bash
python ~/.claude/skills/project-studio/scripts/layer_check.py --init nextjs
python ~/.claude/skills/project-studio/scripts/layer_check.py
```

## Rules it enforces

Every file the skill writes follows these. `rules_scan.py` checks the first three at each checkpoint:

- **Offline Tailwind CSS.** npm packages or the standalone CLI. No `cdn.tailwindcss.com`, Google Fonts, unpkg, jsDelivr or cdnjs. Fonts come from `@fontsource/*` or local files.
- **No em or en dashes** in copy, docs, metadata or comments.
- **No blue to purple gradients.** The scan computes the hue of hex, `rgb()` and `hsl()` gradient stops and fails anything from 190 to 300 degrees. Solid brand blues pass.
- **Real timestamps** (`YYYY-MM-DD HH:mm:ss`) from the shell in memory files and ADRs.
- **No silent overwrites.** Existing files get a diff and a question.

## Companion skills

project-studio calls other skills at fixed points in each chain. **None is required.** When one is missing, the batch applies the inline fallback listed in `SKILL.md` and records `fallback: <skill>` in the ledger. The fallbacks are short checklists, so install at least the ones marked recommended.

| Skill | Status | Mode / batch | Install |
|---|---|---|---|
| `brainstorming` | Optional, recommended | new-project N1 (PRD) | `npx skills add obra/superpowers -g -s brainstorming` |
| `writing-plans` | Optional, recommended | new-project N2 (delivery plan) | `npx skills add obra/superpowers -g -s writing-plans` |
| `using-git-worktrees` | Optional | new-project N4, only if you want worktrees | `npx skills add obra/superpowers -g -s using-git-worktrees` |
| `frontend-design` | Optional, recommended | baseline-ui BM and B1, redesign RM and R1 | `npx skills add anthropics/skills -g -s frontend-design` |
| `ui-ux-pro-max` | Optional | mockup batch only (BM, RM): one labeled candidate | `npm install -g ui-ux-pro-max-cli`, then `uipro init --ai claude --global` ([repo](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)) |
| `baseline-ui` | Optional | B1, R1, refine F1 | `npx skills add ibelick/ui-skills -g -s baseline-ui` |
| `copywriting` | Optional | B2, R2, F1 (point edits) | `npx skills add coreyhaines31/marketingskills -g -s copywriting` |
| `copy-editing` | Optional | B2 (marketing), R2 | `npx skills add coreyhaines31/marketingskills -g -s copy-editing` |
| `cro` | Optional | B2, R2, marketing targets only | `npx skills add coreyhaines31/marketingskills -g -s cro` |
| `impeccable` | Optional, recommended | B2, R2, F1 (init, document, critique, polish) | `npx skills add pbakaus/impeccable -g -s impeccable` |
| `fixing-accessibility` | Optional | B2, R2, F2 | `npx skills add ibelick/ui-skills -g -s fixing-accessibility` |
| `fixing-motion-performance` | Optional | B2, R2, F2 | `npx skills add ibelick/ui-skills -g -s fixing-motion-performance` |
| `fixing-metadata` | Optional | B2, R2, marketing targets only | `npx skills add ibelick/ui-skills -g -s fixing-metadata` |
| `web-design-guidelines` | Optional | B2, R2, F2 | `npx skills add vercel-labs/agent-skills -g -s web-design-guidelines` |
| `webapp-testing` | Optional, recommended | smoke checks (B1, R1) and final batch (B3, R3, F2) | `npx skills add anthropics/skills -g -s webapp-testing` |
| `systematic-debugging` | Optional | final batch, on audit failures | `npx skills add obra/superpowers -g -s systematic-debugging` |
| `verification-before-completion` | Optional | final batch | `npx skills add obra/superpowers -g -s verification-before-completion` |
| `product-marketing` | Optional | docs D1, launch L1 | `npx skills add coreyhaines31/marketingskills -g -s product-marketing` |
| `dx-fact-check` | Optional | docs D3, launch L2 (code and live traction) | none listed; the fact-check checklist in `references/docs.md` and `references/launch.md` covers it |
| `stop-slop` | Optional | docs D4, launch L2 and L4 | `npx skills add hardikpandya/stop-slop -g` |
| `docx`, `pdf` | Optional | docs D4, Manual only | `npx skills add anthropics/skills -g -s docx`, then the same with `-s pdf` |
| `pricing` | Optional | launch L1, only when commercializing | `npx skills add coreyhaines31/marketingskills -g -s pricing` |
| `readme-studio` | Optional | launch L2, open-source README | none listed; the README checklist in `references/launch.md` covers it |
| `seo-audit` | Optional | launch L2, web apps | `npx skills add coreyhaines31/marketingskills -g -s seo-audit` |
| `manual-studio` | Optional | launch L2, only for multi-page docs | none listed; L2 keeps a single Markdown outline |
| `publish-project-to-github` | Optional | launch L3 | none listed; the sanitization steps in `references/launch.md` cover it |
| `launch` | Optional | launch L4 checklist | `npx skills add coreyhaines31/marketingskills -g -s launch` |
| `directory-submissions` | Optional | launch L4 directory rows | `npx skills add coreyhaines31/marketingskills -g -s directory-submissions community-marketing` |
| `community-marketing` | Optional | launch L4 community drafts | `npx skills add coreyhaines31/marketingskills -g -s directory-submissions community-marketing` |
| `social` | Optional | launch L4 drafts | `npx skills add coreyhaines31/marketingskills -g -s social` |
| `emails` | Optional | launch L4, only when you ask for email | `npx skills add coreyhaines31/marketingskills -g -s emails` |
| `influencer-marketing` | Optional | launch L4, only when you ask for outreach | none listed; L4 writes the one-line ask and does not send it |
| `hexagonal-architecture` | Optional, recommended | backend S2, S2.n | `npx skills add affaan-m/ecc -g -s hexagonal-architecture` |
| `clean-architecture` | Optional, recommended | backend S0 (scoring), S1 | `npx skills add wondelai/skills -g -s clean-architecture` |
| `domain-driven-design` | Optional | backend S1, Full depth | `npx skills add wondelai/skills -g -s domain-driven-design` |
| `api-and-interface-design` | Optional, recommended | backend S1 (contracts) | `npx skills add addyosmani/agent-skills -g -s api-and-interface-design` |
| `working-with-legacy-code` | Optional, recommended | backend S0, S2.n (Untangle) | `npx skills add wondelai/skills -g -s working-with-legacy-code` |
| `tdd` | Optional | backend S2, S2.n | `npx skills add mattpocock/skills -g -s tdd` |
| `laravel-patterns` | Optional | backend S2 on Laravel | `npx skills add affaan-m/ecc -g -s laravel-patterns` |
| `dotnet-backend-patterns` | Optional | backend S2 on .NET | `npx skills add wshobson/agents -g -s dotnet-backend-patterns` |
| `database-schema-designer` | Optional | backend S1 | `npx skills add softaworks/agent-toolkit -g -s database-schema-designer` |
| `db-normalization` | Optional | backend S1 | none listed; the 3NF fallback in `SKILL.md` covers it |
| `supabase`, `supabase-postgres-best-practices` | Optional | backend S2 on Supabase | `npx skills add supabase/agent-skills -g -s supabase`, then the same with `-s supabase-postgres-best-practices` |
| `explore-codebase`, `refactor-safely`, `review-changes` | Optional | backend S0, S3 | bundled with code-review-graph (below) |
| graphify (CLI) | Optional | new-project N4, icm-setup I2 and I5, wrap-up | `uv tool install graphifyy` |
| code-review-graph (CLI) | Optional | new-project N4, icm-setup I2 and I5, wrap-up | `uv tool install code-review-graph` |

`ui-ux-pro-max` stays out of every build chain on purpose: it steers designs toward its preset styles, and project-studio leaves the visual direction to `frontend-design` so each project gets its own look. Its only role is one labeled candidate in the optional mockup batch, and it becomes the direction only when you pick it.

## Roadmap

These are planned, not shipped. The goal is one skill that covers a project from the first idea to the public release.

| Planned | What it adds |
|---|---|
| Cross-mode orchestration | Intake shows the top open deliverables before proposing a mode, and a finished run names the next roadmap item, not only the next batch |

Watch the repo for releases, or open an issue to say which one you'd use first.

## Requirements

- An agent that loads `SKILL.md` skills (see [Works with your agent](#works-with-your-agent)).
- Git.
- Python 3.8+ for `rules_scan.py`, `layer_check.py` and `icm_check.py` (standard library only).
- For `viewport_audit.py`: `pip install playwright` and `playwright install chromium`. On a bare Linux host, `playwright install --with-deps chromium` also installs the system libraries.

**Git Bash on Windows:** the audit commands in `references/gate-and-wrap-up.md` need a `MSYS_NO_PATHCONV=1` prefix, or Git Bash rewrites `--route /pricing` into a Windows path. PowerShell, Linux and macOS need no prefix.

## Repository layout

```text
project-studio/
  SKILL.md                     entry point: intake, modes, rules, fallbacks
  references/
    intake.md                  repo inspection, mode evidence, question scripts, ledger format
    new-project.md             Mode 1 batches and tooling
    icm-setup.md                   Mode 9 states, I1 to I5, memory map, merge rules, AST-only graphs
    ux-flow.md                 Mode 5 UX laws, containers, five states, journey template
    ui-chains.md               Modes 2 to 4 batch tables, Structure-only variant
    audit.md                   Mode 6 audit areas, finding format, report template
    docs.md                    Mode 7 README vibes, guide and SOP layouts, capture, fact-check
    launch.md                  Mode 10 target types, L1 to L4, traction check, release gate, drafts
    backend.md                 Mode 8 tracks, principles record, shape by stack, slice loop, gate
    scaffold-templates.md      CLAUDE.md, Cursor rule, docs/memory files, ignore files
    gate-and-wrap-up.md        rules scan, checkpoint, resume, final gate, wrap-up
  scripts/
    rules_scan.py              cross-platform rules scan and package self-check
    viewport_audit.py          Playwright audit at three viewports
    layer_check.py             backend layer rules from the project's .layers.json
    icm_check.py               read-only report of a project's ICM setup against the templates
  docs/demo/page.html          rule-breaking fixture that the CI scan must fail
  docs/demo/layers/            layer-breaking fixture that the CI layer check must fail
```

## Local development

To edit a clone and have your agent load it live, link the clone into your skills folder (swap in `~/.cursor/skills` or `~/.agents/skills` for other agents).

Linux and macOS, from the clone:

```bash
ln -s "$PWD" ~/.claude/skills/project-studio
```

Windows PowerShell, from the clone (a directory junction needs no Administrator rights or Developer Mode):

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\project-studio" -Target "$PWD"
```

Before you open a pull request, run the package self-check. CI runs the same check on Ubuntu and Windows:

```bash
python scripts/rules_scan.py --self
```

It validates the `SKILL.md` frontmatter (description under 1,024 characters), checks that every referenced file exists, and fails on em or en dashes and CRLF line endings. `.gitattributes` keeps checkouts on LF.
## License

[MIT](LICENSE)
