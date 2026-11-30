# project-studio

An agent skill that starts your project with a PRD, user journey and ADRs, then builds or reworks the UI in checkpointed batches. Bundled scripts check its design rules, and you can resume any run after `/clear`.

```bash
npx skills add bhurn02/project-studio -g
```

Then open a project in Claude Code and type `/project-studio`.

[![check](https://github.com/bhurn02/project-studio/actions/workflows/check.yml/badge.svg)](https://github.com/bhurn02/project-studio/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo-dark.gif">
  <source media="(prefers-color-scheme: light)" srcset="docs/demo-light.gif">
  <img alt="Terminal running rules_scan.py: the skill self-check passes, then the demo page fails on a Google Fonts link and two blue-to-purple gradients" src="docs/demo-light.gif">
</picture>

<!-- TODO(capture): record a clean <10s loop of a /project-studio intake in Claude Code (repo inspection, proposed mode, the question round) in Screen Studio or Kap, crop out desktop clutter, save as docs/intake.gif -->

## Why

Ask an agent to "build the dashboard" and it starts coding before anyone has written down who the users are. A `/clear` later, it has forgotten which step it was on. The result often looks like every other generated app: Tailwind from a CDN, Google Fonts links, a purple gradient hero, em dashes in the copy.

project-studio puts an order on that work:

| Without it | With project-studio |
|---|---|
| Code starts before scope is agreed | The intake inspects the repo and asks before writing a single file |
| Skills run in whatever order you remember | Each mode runs a fixed chain of skills in batches, with a commit and a checkpoint after each batch |
| Context is lost after `/clear` | A ledger in `docs/memory/04-current-sprint.md` records mode, answers and batch status; `/project-studio resume` reads it |
| Style rules live in your head | `scripts/rules_scan.py` fails a checkpoint on CDN links, banned gradients and dashes; `scripts/viewport_audit.py` fails the final batch on header overlap, text collisions, clipped text and horizontal scroll |

## Quickstart

1. **Install** (all your projects):

   ```bash
   npx skills add bhurn02/project-studio -g
   ```

   Drop `-g` to install into the current project only. The same command works on Windows, Linux and macOS.

   **Fallback without Node.js:**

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

## The five modes

| Mode | Use it when | What you get |
|---|---|---|
| `new-project` | The repo is empty or has no docs | `docs/<slug>/01-prd.md`, `03-user-journey.md`, `02-delivery-plan.md`, ADRs, `CLAUDE.md` with ICM memory, `docs/memory/01` to `05`, ignore files, graphify and code-review-graph set up |
| `ux-flow` | Menus are cluttered, flows take too many clicks, or you want wireframes before styling | Role-based menu trees, shell and container choices, Mermaid transitions, ASCII wireframes with five states per screen (Populated, Loading, Empty, Inline Error, Permission-Restricted) |
| `baseline-ui` | Product docs exist but the UI does not | A first UI and design system, Public / Marketing or App / Admin track |
| `redesign` | Screens exist and need a new look, or a new structure that keeps the current look | Rebuilt screens with before/after screenshots at three viewports |
| `refine` | Screens exist and need polish without layout changes | Spacing, type, contrast, motion, copy and missing states fixed in place |

`new-project` runs `ux-flow` after the PRD is locked, so the delivery plan is built from a confirmed screen inventory.

## How a run flows

```mermaid
flowchart TD
  U["/project-studio"] --> I["Intake<br/>references/intake.md"]
  I -->|propose mode, ask| M{Mode}
  M --> NP["new-project<br/>references/new-project.md"]
  M --> UX["ux-flow<br/>references/ux-flow.md"]
  M --> UI["baseline-ui, redesign, refine<br/>references/ui-chains.md"]
  NP -->|after the PRD| UX
  UX -->|hand off| UI
  NP --> B["Batch"]
  UX --> B
  UI --> B
  B --> RS["scripts/rules_scan.py"]
  RS --> C["Checkpoint commit<br/>references/gate-and-wrap-up.md"]
  C --> L[("docs/memory/04-current-sprint.md<br/>ledger in your project")]
  L -->|"/project-studio resume"| B
  C -->|final UI batch| VA["scripts/viewport_audit.py<br/>1440, 834, 390 px"]
  VA --> G["Release gate: types, lint, tests, build"]
```

## Rules it enforces

Every file the skill writes follows these. `rules_scan.py` checks the first three at each checkpoint:

- **Offline Tailwind CSS.** npm packages or the standalone CLI. No `cdn.tailwindcss.com`, Google Fonts, unpkg, jsDelivr or cdnjs. Fonts come from `@fontsource/*` or local files.
- **No em or en dashes** in copy, docs, metadata or comments.
- **No blue to purple gradients.** The scan computes the hue of hex, `rgb()` and `hsl()` gradient stops and fails anything from 190 to 300 degrees. Solid brand blues pass.
- **Real timestamps** (`YYYY-MM-DD HH:mm:ss`) from the shell in memory files and ADRs.
- **No silent overwrites.** Existing files get a diff and a question.

Run the scan yourself from any project root:

```bash
python ~/.claude/skills/project-studio/scripts/rules_scan.py --changed
```

Adjust the path if your agent installed the skill elsewhere. Use `--since HEAD~1` after a commit, pass file or folder paths directly, or add `--scaffold` to also catch leftover `<placeholder>` text. On Linux and macOS, use `python3` if `python` is not on your PATH.

## Companion skills

project-studio calls other skills at fixed points in each chain. **None is required.** When one is missing, the batch applies the inline fallback listed in `SKILL.md` and records `fallback: <skill>` in the ledger. The fallbacks are short checklists, so install at least the ones marked recommended.

| Skill | Status | Mode / batch | Install |
|---|---|---|---|
| `brainstorming` | Optional, recommended | new-project N1 (PRD) | `npx skills add obra/superpowers -g -s brainstorming` |
| `writing-plans` | Optional, recommended | new-project N2 (delivery plan) | `npx skills add obra/superpowers -g -s writing-plans` |
| `using-git-worktrees` | Optional | new-project N4, only if you want worktrees | `npx skills add obra/superpowers -g -s using-git-worktrees` |
| `frontend-design` | Optional, recommended | baseline-ui B1, redesign R1 | `npx skills add anthropics/skills -g -s frontend-design` |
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
| graphify (CLI) | Optional | new-project N4, wrap-up | `uv tool install graphifyy` |
| code-review-graph (CLI) | Optional | new-project N4, wrap-up | `uv tool install code-review-graph` |

`ui-ux-pro-max` is excluded from every chain on purpose: it steers designs toward its preset styles, and project-studio leaves the visual direction to `frontend-design` so each project gets its own look.

## Requirements

- An agent that loads `SKILL.md` skills. The workflow is written for Claude Code (slash commands, `AskUserQuestion`, the built-in `/code-review`). Companion discovery also checks `.cursor/skills` and `~/.agents/skills`.
- Git.
- Python 3.8+ for `rules_scan.py` (standard library only).
- For `viewport_audit.py`: `pip install playwright` and `playwright install chromium`. On a bare Linux host, `playwright install --with-deps chromium` also installs the system libraries.

**Git Bash on Windows:** the audit commands in `references/gate-and-wrap-up.md` need a `MSYS_NO_PATHCONV=1` prefix, or Git Bash rewrites `--route /pricing` into a Windows path. PowerShell, Linux and macOS need no prefix.

## Repository layout

```text
project-studio/
  SKILL.md                     entry point: intake, modes, rules, fallbacks
  references/
    intake.md                  repo inspection, mode evidence, question scripts, ledger format
    new-project.md             Mode 1 batches and tooling
    ux-flow.md                 Mode 5 UX laws, containers, five states, journey template
    ui-chains.md               Modes 2 to 4 batch tables
    scaffold-templates.md      CLAUDE.md, Cursor rule, docs/memory files, ignore files
    gate-and-wrap-up.md        rules scan, checkpoint, resume, final gate, wrap-up
  scripts/
    rules_scan.py              cross-platform rules scan and package self-check
    viewport_audit.py          Playwright audit at three viewports
  docs/                        demo tapes and fixture for this README
```

## Local development

To edit a clone and have your agent load it live, link the clone into your skills folder.

Linux and macOS, from the clone:

```bash
ln -s "$PWD" ~/.claude/skills/project-studio
```

Windows PowerShell, from the clone (a directory junction needs no Administrator rights or Developer Mode):

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\project-studio" -Target "$PWD"
```

Before you open a pull request, run the package self-check. CI runs the same check on Ubuntu, Windows and macOS:

```bash
python scripts/rules_scan.py --self
```

It validates the `SKILL.md` frontmatter (description under 1,024 characters), checks that every referenced file exists, and fails on em or en dashes and CRLF line endings. `.gitattributes` keeps checkouts on LF.

To re-render the demo GIFs, install [VHS](https://github.com/charmbracelet/vhs) and run `vhs docs/demo.tape` and `vhs docs/demo-light.tape` from the repo root.

## License

[MIT](LICENSE)
