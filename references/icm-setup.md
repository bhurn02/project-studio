# Mode 9: icm-setup (an existing project onto the ICM workflow)

`icm-setup` gives an existing project the same working setup `new-project` scaffolds: the graph tools installed and registered, project rules that Claude Code and Cursor both follow, `docs/memory/01` to `05` built from the project's own docs and code, the ignore files, and the first graphs. It works from any starting state, and the same run creates what is missing and updates what is outdated:

| State | What `icm_check.py` shows | What `icm-setup` does |
|---|---|---|
| None | every rules and memory row `missing` | creates everything from the docs and the code |
| Partial | some rows `ok`, others `missing` | creates the missing pieces and links them to the existing ones |
| Outdated | rows `outdated` (old sections, memory files not loaded, stale timestamps, wrap-up without graph commands) or `legacy` (`.cursorrules`) | updates section by section, imports the legacy rules, keeps every line the project wrote |

What it never does: write product docs (PRD, user journey, delivery plan; that is `new-project`), move, rename or rewrite the project's docs (memory files point at them where they are), change source code, run anything that needs an AI model to build the graphs, or read a `memory-bank/` folder (a pre-ICM memory format: not a source, never opened, never imported, kept out of the graphs).

**Memory folder:** the project's memory folder is the first of `docs/memory/`, `documents/memory/`, `documentation/memory/` or `documentations/memory/` that holds memory files (`icm_check.py` prints it on the `memory folder` row; `--memory-dir` overrides). Every `docs/memory/` below means that folder. Keep it where it is; a project with none gets `docs/memory/`. When the check reports a second memory folder, list it in the I1 plan and ask which one is live; never merge or delete either without a yes.

Batches in order: I1, I2, I3, I4, I5. Checkpoint (see `gate-and-wrap-up.md`) after I3, I4 and I5. When the project has no `docs/memory/04-current-sprint.md` yet, the ledger lives in the conversation until I3 writes it; stay in the session through I3. When the file exists, write the ledger section at intake (`intake.md` sections 4a and 5).

## 1. Intake questions

Ask after the mode is confirmed, at most four per round, recommended option first. State what the inspection found and ask for confirmation rather than asking from scratch.

1. **Agents:** Claude Code and Cursor **(Recommended)**, Claude Code only, or Cursor only. Decides which rule files I4 writes and which MCP registrations I2 runs.
2. **Doc sources:** "I found <folders and root files from `icm_check.py` [sources]>. Read all of them, or skip some (vendored manuals, generated API docs, archives)?"
3. **Guardrails:** add project-studio's UI guardrails (offline Tailwind and self-hosted fonts, no em or en dashes, no blue to purple AI gradients) to `03-rules.md`, with the current violations logged to `05-backlog.md` **(Recommended when the project will run the UI modes)**, or keep only the project's own rules. Files this run writes follow rule 2 of `SKILL.md` either way.
4. **Installs:** install a missing `graphify` or `code-review-graph` with `uv tool install` **(Recommended)**, or skip the installs and the graph steps (the `graphify`, `code-review-graph` fallback row in `SKILL.md`). Ask only when `icm_check.py` shows a CLI missing.

Also confirm the product name and the stack the inspection inferred (from the README title, `package.json`, `composer.json` or `*.csproj`). Record agents, sources, the guardrails choice and the installs choice in the ledger's `Mode / track` and `Scope` lines.

## 2. I1: Assess (read only)

Writes nothing, not even the ledger, until the approval at the end.

1. From the project root: `python <project-studio-dir>/scripts/icm_check.py`. Keep its output for the plan and the Finish report.
2. Read the doc sources in targeted slices: headings first (`grep -n "^#" <file>`), then only the sections that answer a row of the memory map in section 4. Markdown and text files are read directly. For `.docx` and `.pdf`, use the `docx` or `pdf` skill, or `pandoc -t plain <file>` when `pandoc` is on PATH (check first); otherwise list the file as unread in the open items.
3. Read the code for what docs rarely say, the same way intake does: stack and versions from the manifests, top-level folders, routes (`intake.md` section 1), gate commands from `package.json` scripts, `composer.json` scripts or the solution, and the CDN check when the guardrails were chosen.
4. Read every existing ICM file in full: `CLAUDE.md`, `AGENTS.md`, `.cursor/rules/*.mdc`, `.cursorrules`, each memory file, each ignore file. Note what the project wrote itself (custom sections, extra rules, protected areas) so I3 and I4 keep it.
5. **Plan and approval gate.** Show one table, then ask the user to approve or change it:

   | Target | State | Action | Sources |
   |---|---|---|---|
   | `docs/memory/02-decisions.md` | missing | create: 4 ADRs from the docs, 2 `[inferred]` from the code | `docs/architecture.md`, `package.json` |
   | `CLAUDE.md` | outdated | update 2 sections (graph protocol, wrap-up); keep 3 custom sections | template |
   | `.cursorrules` | legacy | import 7 rules into `03-rules.md`; delete only if you say so | itself |

   Under the table: conflicts between the docs and the code (the code wins, D-014; each one becomes an open item), files that will not be touched, and the unread sources. Do not start I2 without an explicit approval.

## 3. I2: Tools

Run from the project root. Each install and registration changes state outside the project, so ask before each one, and skip a step whose `icm_check.py` row is already `ok`.

1. **graphify.** If the CLI is missing: `uv tool install graphifyy`, then `pipx install graphifyy`, then `pip install --user graphifyy` as fallbacks. Do not run `graphify claude install` (it writes its own `CLAUDE.md` section and a hook that would compete with I4), `graphify hook install` or `graphify install` unless the user asks.
2. **code-review-graph.** If the CLI is missing: `uv tool install code-review-graph` (fallback `pipx install code-review-graph`). Then register it for each agent chosen at intake:
   - Claude Code: `code-review-graph install --platform claude-code --no-instructions -y`
   - Cursor: `code-review-graph install --platform cursor --no-instructions -y`

   `--no-instructions` is required: I4 writes the rule files, and without it the tool appends to `CLAUDE.md` and creates `AGENTS.md` and `.cursorrules`. Its `--dry-run` still lists those injections; the real run skips them.
3. **Tell the user what registration writes**, before running it:
   - Claude Code, in the project: `.mcp.json`, `.claude/settings.json` (a PostToolUse hook that runs `code-review-graph update` after edits, a SessionStart status hook), `.claude/skills/` (`explore-codebase`, `refactor-safely`, `review-changes`, `debug-issue`), and a `.git/hooks/pre-commit` block.
   - Cursor: `.cursor/mcp.json` in the project, plus user-level hooks in `~/.cursor/hooks.json` and `~/.cursor/hooks/crg-*.sh` that run in every Cursor workspace. Offer `--no-hooks` for Cursor when the user does not want global hooks.
   - Both MCP files hold an absolute `cwd` for this machine. Recommend git-ignoring `.mcp.json` and `.cursor/mcp.json` when they hold only code-review-graph (each machine runs the install itself); when they already hold other shared servers, ask. Record the answer for I4.
4. No commit in I2. The files it wrote are staged in I4 per the answers above.

## 4. I3: Memory

**Load:** `scaffold-templates.md` (the `docs/memory/` sections).

Get the timestamp once: `date "+%Y-%m-%d %H:%M:%S"` (PowerShell: `Get-Date -Format "yyyy-MM-dd HH:mm:ss"`).

### Memory map

Layout: "Memory layout (layered, like a skill)" in `scaffold-templates.md`. Index files hold one line per item; detail goes to `decisions/`, `architecture/`, `log/` and `archive/`.

| File | What goes in | Sources, in order |
|---|---|---|
| `00-index.md` | The files table, "Now" (active work, every `queued` decision with its target, open item count) and conventions (test data, gate). Written last, from the other five | the other memory files |
| `01-architecture.md` | Product line and priorities, surfaces and routes with status, stack and versions, code structure, links to the project's product docs where they are | README, overview or architecture docs, manifests, route files, top-level folders |
| `02-decisions.md` | Index rows (ADR, date, title, status, target) linking `decisions/ADR-YYYYMMDD-<slug>.md`, one file per ADR the docs record (ADR files, "Decision" sections, design docs), with their original dates and a `Source:` line. Choices the code makes but no doc records (framework, database, auth, hosting) as `Proposed` and tagged `[inferred]` | ADR folders, design docs, changelogs, then the code |
| `03-rules.md` | Rules the project already states, each with its source: existing `CLAUDE.md` and `AGENTS.md`, `.cursorrules`, other `.cursor/rules/*.mdc`, CONTRIBUTING, style guides; lint and format configs named, not copied. Then the guardrails, if chosen at intake | rule files first, then contributor docs |
| `04-current-sprint.md` | Branch, the latest 15 commits summarized (`git log --oneline -15`), work in progress the docs name (TODO, roadmap "now", CHANGELOG "Unreleased"), open items, and the ledger section | git, then docs |
| `05-backlog.md` | Later roadmap items, PRD non-goals and later phases, known issues, findings from the latest `docs/audit/` report, and the guardrail violations from the CDN check when the guardrails were chosen | roadmap and TODO docs, the audit report, I1's CDN check |

### Rules for every memory file

1. **Every fact traces to a file.** End the line or section with `(source: <path>)`. A fact with no source is not written; it becomes an open item in `04-current-sprint.md`. No invented numbers, dates, users or rationale: an ADR whose reasoning the docs do not give says `**Rationale:** not recorded in the project's docs`.
2. **The code settles disagreements.** When a doc says one thing and the code another (a stack version, a route, a role), write what the code shows and add an open item naming the doc to correct.
3. **Existing memory files:** keep every line the project wrote and its order. Add the template sections that are missing, fill the empty ones, and change a line only when the code contradicts it, after showing the change. Set the `Updated:` line to `<ts> (project-studio icm-setup)`. A file in another layout (for example `Last updated: 3/2/2025`) keeps its body; only the `Updated:` line is rewritten to the house format.
4. **Extra files in `docs/memory/`** (the `info` row): read them as sources like any doc and cite them. Leave them in place. Never read `memory-bank/`, even when the docs point to it.
5. **Product docs stay where they are.** Link them from `01-architecture.md` section 4 and from `CLAUDE.md` (I4). When there is no PRD, add an open item: "No PRD: `ux-flow`, `backend` and `docs` will read the code only."
6. **Flat files over the cap** (`icm_check.py` reports `oversized` or `flat layout`): split them, never summarize them away.
   - Move content **verbatim** into detail files: each decision to `decisions/<its existing id>-<slug>.md` (keep ids the docs already use, such as `ADR-007`; new ones get `ADR-YYYYMMDD-<slug>`; oldest first; status from its own Status line or the old index; `queued` when it is accepted and nothing shows it built, with the target it names), finished sprints and runs to `archive/`, batch-level notes to `log/YYYY-MM.md`, architecture sections to `architecture/<module>.md`. Each moved file starts with a `**Moved:** <ts> from <old path>, verbatim.` line.
   - Rewrite the index file as one line per item linking the detail files.
   - Carry every unchecked item and open item into the new sprint file or a backlog row; never leave one only in `archive/`.
   - Prove nothing was lost: every non-empty line of the old file (from `git show HEAD:<path>`) appears in the new index or its detail files, headings excepted. Show the count (`0 missing`).
   - Show the user the status column for the ADRs before writing the index; the `queued` rows are what the next batch must not miss.
7. Add the ledger section to `04-current-sprint.md` (format in `intake.md` section 5) when it is not there yet.
8. Run the rules scan with `--scaffold` on the memory files, read each once for leftover `<...>` placeholders, then checkpoint: `ICM setup I3: ICM memory from <n> sources`.

## 5. I4: Rules and ignore files

**Load:** `scaffold-templates.md` (`CLAUDE.md`, Cursor rule, `.gitignore`, ignore files).

### `CLAUDE.md`

Start from the template, with these changes for an existing project:

- **Product Specifications** lists the project's real docs at their real paths, not `docs/<slug>/01-prd.md` to `03-user-journey.md`. Drop a line for a document the project does not have.
- **Protected areas** come from the project's rules and docs, or "none yet".
- **Gate commands** are the scripts the project defines. A script it lacks (no `test`, no `lint`) is named as missing in the Definition of Done, not invented.
- **Stack guardrail:** the template block for the detected stack, or, when no block fits, one line from `03-rules.md` section 2.

When `CLAUDE.md` exists, merge by section: a template section that is missing is added; a template section that `icm_check.py` marks outdated is replaced after showing the difference; every section the template does not have stays, in place. When the file has a section another tool wrote (from `graphify claude install`, or `code-review-graph` run without `--no-instructions`), ask whether to keep it; recommend removing it when it repeats the graph protocol. When only `AGENTS.md` exists, create `CLAUDE.md` from the template with `@AGENTS.md` under "Required Context", and leave `AGENTS.md` unchanged.

### Cursor (when chosen at intake)

The Cursor rule this mode writes is always `.cursor/rules/icm-memory.mdc`. It never creates or writes a root `.cursorrules` file: that is Cursor's old single-file format, handled below only when a project still has one.

- `.cursor/rules/icm-memory.mdc` from the template; the one-line stack rule matches the one in `CLAUDE.md`. When the check found the ICM rule under another `.mdc` name, update that file instead of adding a second one.
- Other `.mdc` rules stay untouched. Read them once; when one contradicts `03-rules.md`, list it as an open item.
- `.cursorrules`: its rules went into `03-rules.md` in I3. Cursor still loads it, so recommend deleting it once the user has checked `03-rules.md`; delete only on a yes.

### Ignore files

- `.gitignore`: add the missing lines from the template's common block and the stack block inside `# >>> project-studio` and `# <<< project-studio`; when a marked block exists from an earlier run, update inside it. Never reorder or remove the project's lines, and do not repeat a line that is already present. Add `.mcp.json` and `.cursor/mcp.json` when the user chose that in I2.
- `.graphifyignore` and `.code-review-graphignore`: create from the template, or add the missing template lines in the same marked block. Keep the two files identical; if they differ, show the difference and ask. When the project has a `memory-bank/` folder, add it to both files so the graphs never index it. Offer to add heavy folders I1 found (generated code, vendored libraries, uploads, data dumps).
- Check the result: `git check-ignore -q` on each doc source folder and on `docs/memory/` must fail (they stay tracked), and `git status --short` must not list `graphify-out/` or `.code-review-graph/`.

Run the rules scan with `--scaffold`, then checkpoint: `ICM setup I4: CLAUDE.md, Cursor rule, ignore files`. Stage by name: the rule files, the ignore files, and the I2 files the user chose to commit (`.claude/settings.json`, `.claude/skills/`, the MCP files).

## 6. I5: Graphs and hand-off

1. **Build without AI**, from the project root:

   ```bash
   code-review-graph build
   graphify update .
   ```

   Both parse the code locally with no model and no API key; `graphify update` names communities after their most connected node. Never run `graphify extract`, `graphify label`, the `/graphify` skill's full pipeline, or `code-review-graph embed` in this mode: they call a model. When `graphify-out/` already holds nodes from an earlier AI run, `graphify update` keeps them and re-extracts only the code; say so. If it refuses because the new graph has fewer nodes, ask before adding `--force`. Its closing hint to run `/graphify --update` for docs is the AI path: do not follow it.
2. **Verify:** `graphify-out/GRAPH_REPORT.md` exists, `code-review-graph status` shows nodes, and `python <project-studio-dir>/scripts/icm_check.py` ends with `icm check: current`. When the user chose to keep `.cursorrules`, run it with `--allow-legacy` and name the kept files in the report. A `tools` row may stay `missing` only when the user skipped that install or agent. Show the output.
3. **Wrap-up:** mark the ledger done and update `04-current-sprint.md` with the run's completed items. This mode's ADR is the ICM setup itself (which agents, which guardrails, MCP files tracked or ignored); add it to `02-decisions.md`. The graphs were built in step 1, so the wrap-up does not rebuild them. Checkpoint: `ICM setup I5: graphs built, ICM current`.
4. **Hand off.** Report, then offer the next mode from what I1 found, most useful first:
   - `audit`, for a large or inherited app, or when I1 found many conflicts between the docs and the code
   - `docs`, when there is no README or it disagrees with the code
   - `ux-flow`, for an App / Admin product with no `03-user-journey.md`
   - `backend` (Untangle), when the inspection found SQL or database clients in controllers, views or components

On yes, continue at intake step 3 for that mode with the memory files already read; do not re-ask what this run settled.
