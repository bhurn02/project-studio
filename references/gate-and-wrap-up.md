# Checkpoints, rules scan, final gate, wrap-up

## Rules scan (end of every batch)

Run on the files this batch created or changed, from the project root. The bundled script works the same on Windows, Linux and macOS (Python 3.8+, no packages):

```bash
python <project-studio-dir>/scripts/rules_scan.py --changed            # before committing: staged, unstaged, untracked
python <project-studio-dir>/scripts/rules_scan.py --since HEAD~1       # after the batch commit
python <project-studio-dir>/scripts/rules_scan.py path/one.tsx docs/x.md
```

It exits 1 on any failure and prints `rules scan: clean` otherwise. It skips `node_modules/`, `graphify-out/`, `.code-review-graph/` and `.next/`, and computes the hue of hex, `rgb()` and `hsl()` gradient stops, so only blue to purple stops (hue 190 to 300) fail. Use `--scaffold` on scaffold batches to also fail on leftover template placeholders.

Fallback when Python is unavailable (Git Bash, Linux or macOS shell). Replace `$FILES` with the list (for a committed batch: `git diff --name-only HEAD~1`; before committing: `git diff --name-only; git ls-files --others --exclude-standard`).

```bash
FILES=$( { git diff --name-only; git diff --name-only --cached; git ls-files --others --exclude-standard; } | sort -u | grep -vE '^(node_modules|graphify-out|\.code-review-graph|\.next)/' )

# 1. Em and en dashes (Git Bash needs the UTF-8 locale for -P)
LC_ALL=C.UTF-8 grep -nP "\x{2014}|\x{2013}" $FILES

# 2. External CDN links
grep -nE "cdn\.tailwindcss\.com|fonts\.googleapis\.com|fonts\.gstatic\.com|unpkg\.com|cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com|next/font/google" $FILES

# 3. Cool-hue gradients (Tailwind classes and raw CSS)
grep -nE "(from|via|to)-(blue|indigo|violet|purple|fuchsia|sky)-[0-9]{2,3}|bg-gradient-to-[a-z]+.*(blue|indigo|violet|purple)|linear-gradient\([^)]*(blue|indigo|violet|purple|#[0-9a-fA-F]{3,8})" $FILES

# 4. Leftover template placeholders (scaffold batches)
grep -nE "<(placeholder|Product|slug|ts|gate commands)>|<!-- /?stack" $FILES
```

For scaffold batches, also read each generated file once for any other `<...>` placeholder from `scaffold-templates.md` (`<priority>`, `<route>`, `<role>`); a pattern cannot catch them all without matching real HTML.

Every hit in 1, 2 and 4 is a failure: fix it before the checkpoint. A hit in 3 with a hex value needs a look: fail it only when the hex is a blue to purple hue used as a gradient stop. Report "rules scan: clean" or the fixes made.

## Checkpoint (end of every batch)

1. Rules scan clean.
2. Update the ledger table row: status `done`, a one-line note, rejected suggestions. Write the batch detail to `docs/memory/log/YYYY-MM.md` and link it from the note. Set `built <commit>` on any ADR row this batch shipped and drop it from "Now" in `00-index.md`.
3. Stage the batch's files by name (no `git add -A`) and commit: `<Mode> <batch id>: <what changed>`. End the message with the attribution lines the session requires.
4. Ask before pushing. Push only when the user says yes for this branch.
5. Tell the user, in one line: "Batch <id> is committed (<hash>). Run `/clear`, then `/project-studio resume` to start Batch <next>." Then stop.

The user may say "keep going" instead of clearing. Continue straight into the next batch then, but keep the checkpoint commit.

## Resume

On `/project-studio resume` (or "continue project-studio"):

1. Read the `## project-studio` section of `docs/memory/04-current-sprint.md`. If it is missing, run the intake again. The **active run** is the one at the top of the section (its `Mode / track` line and batch table); `### Parked run` and `### Earlier run` subsections below it are history (`intake.md`, "Ledger already has a run"). If the active run is finished and a parked run exists, say so in one line and offer to resume the parked run. `### Superseded run` subsections are never resumed. Sections outside `## project-studio` (handoff notes, older "next session" lists, "resume here" lines) do not decide the next batch, even when they look newer or say "resume": the active run's batch table does. When such a note contradicts the table, follow the table and close the note as `intake.md` 4a "Same mode, restart" says.
   - Before restating, check the active run's `Open items` against its batch notes and git log: drop or tick items a later batch already finished, so the recap reflects the data.
   - **Work routed to a batch from outside the table.** Search `docs/memory/02-decisions.md` and `05-backlog.md` for the next batch's id (for example `R3`, `in R3`, `project-studio R3`) and for `Status: accepted, not built`. Any hit that names the batch is part of that batch's scope: add it to the batch's ledger row before starting, and list it in the one-line restatement. Decisions logged between sessions do not edit the table themselves, so the table alone under-reports the batch.
   - When the user names a different mode with `resume` (for example `/project-studio resume backend`), do not start it from resume: run the intake for that mode, which handles the open run.
2. Load only the reference the next open batch names. Batch IDs: N1 to N5 (`new-project.md`), U1 and U2 (`ux-flow.md`), B0 to B3, R1 to R3, F1 and F2 (`ui-chains.md`), BM and RM (`mockups.md`), A1 to A3 (`audit.md`), D1 to D4 (`docs.md`), S0 to S3 including S2a ... and S2.1 ... (`backend.md`), I1 to I5 (`icm-setup.md`), L1 to L4 (`launch.md`).
3. Restate mode, track, and next batch in one line, and start it. Do not re-ask questions the ledger answers.
4. **The ledger's batch table is the plan.** Resume never inserts batches into a run that is already under way. A ledger written before `ux-flow` existed (no U1 or U2 rows) continues exactly as recorded. If its mode is `baseline-ui` (App / Admin) or `redesign` and its next batch has not started building yet (B0, B1 or R1), mention in one line that `ux-flow` is available and continue unless the user asks for it. A `redesign` run in the new world variant whose R1 is marked done but whose ledger shows only token, type or color changes (no structure table, no structure check) resumes by reopening R1 at row 0, after one line telling the user why. When the run finishes, list `ux-flow` among the suggested next modes if the project has no `03-user-journey.md`. When a `baseline-ui`, `redesign`, or `refine` run finishes and the user wants to open-source, publish, or promote the project, offer `launch` next (Mode 10, batches L1 to L4). Do not start it inside the UI run. That run's directory rows, pull-request summaries, and posts stay drafts.

## Final batch (Mode 2 B3, Mode 3 R3, Mode 4 F2)

`audit` (A3), `docs` (D4) and `icm-setup` (I5) do not use this section: they change no app code, so they have no release gate. `icm-setup` I5 ends on `icm_check.py` printing `icm check: current` (`icm-setup.md` section 6). Their final batches are defined in `audit.md` and `docs.md`; the rules scan, checkpoint and wrap-up below still apply.

`backend` S3 uses steps 4 to 7 below (release gate, `/code-review`, verify, wrap-up) and skips the viewport audit unless S2 rewired screens. It adds `python <project-studio-dir>/scripts/layer_check.py` (must print `layer check: clean`) and the contract suites against every adapter, as `backend.md` section 11 lists.

0. **Test data.** Before the viewport audit, name the data each route in scope is captured with: the period, the filters, and the record (for example "March 2026, all sites, invoice INV-1042"). Read it from the ledger's `Test data:` line. If the line is missing or does not cover a route, ask once, in one question for every uncovered route, and write the answer to the ledger before capturing. A route that shows no data (a static page, a settings form) is recorded as `n/a (static)`.

   **Populated data rule.** Every data-driven route needs at least one capture in the Populated state (the named data loaded, rows and panels filled) plus the Empty-state capture. A run where every capture of a data-driven route shows an empty state, a zero-row table or placeholder panels fails the gate: an empty screen hides the layout faults that only real content shows. When no populated data can be reached (no seed, no sample rows), stop and say so; the gate stays open until the data exists, never passed on an empty render.

1. **Viewport audit** with `webapp-testing`'s server helper:

   ```bash
   python <webapp-testing-dir>/scripts/with_server.py --server "npm run dev" --port 3000 -- \
     python <project-studio-dir>/scripts/viewport_audit.py --route <route> [--route <route> ...] --label after
   ```

   `<webapp-testing-dir>` is where intake step 4 found `webapp-testing` (usually `~/.claude/skills/webapp-testing`). Without it, start the dev server in the background yourself and run only the `viewport_audit.py` part.

   **Linux and macOS:** run as written (`python3` if `python` is missing). **Git Bash on Windows:** prefix the whole command with `MSYS_NO_PATHCONV=1` (otherwise `--route /pricing` is rewritten into a Windows path) and pass the helper as a Windows-form path, `"$(cygpath -m <webapp-testing-dir>/scripts/with_server.py)"`, since `~` is no longer converted for you. From PowerShell no prefix is needed. If `localhost` returns an empty response, use `--base http://127.0.0.1:<port>`.

   Non-Node stacks: swap the server command (`php -S localhost:8000 -t public`, `dotnet run --urls http://localhost:5000`) and pass `--base`. Use `--ignore "<selector>"` for dev-only toolbars. It captures 1440x900, 834x1112 and 390x844 and fails on header overlap, text collisions, clipped text, horizontal scroll, em or en dashes, cool-hue gradients, external (CDN) requests, and page errors. Needs `pip install playwright` and `playwright install chromium` once.

   **Interaction states are part of the gate.** A page that passes at load can break after a click: a composer that opens inside a pane, a drawer that docks, a menu that expands. Give one `--click NAME=STEP[;STEP...]` per button in scope that opens, expands or docks something (Playwright selectors, steps separated by `;`), and `--bottom-bar "<selector>"` for any sticky action bar. Each state reloads the route, clicks through, and reruns every check plus **scroll drift** (a clipping `overflow: hidden` box that got scrolled, which is what `scrollIntoView` and `focus()` do to frames: the fix is `overflow: clip`) and the bottom-bar position. Apps behind a sign-in take `--storage-state <state.json>` (save one with Playwright's `context.storage_state(path=...)` after signing in; keep it out of git). During `--click` runs non-GET requests are aborted, so it is safe on live data. Example:

   ```bash
   python <project-studio-dir>/scripts/viewport_audit.py --base http://localhost --route "/app/?view=work"      --storage-state state.json --bottom-bar '[aria-label="Log work on this ticket"]'      --click 'materials=tbody tr;role=region[name="Log work on this ticket"] >> role=button[name="Materials"]' --label after
   ```

   A shift you see in a screenshot is a finding to reproduce, never a capture artifact.
2. **Look at every screenshot** with the Read tool. The script checks geometry; only looking catches a weak hierarchy, text on a busy background, or a screen that reads as a template. When `03-user-journey.md` exists, also check each route in scope against it: its menu entries and shell, and its five states (trigger Empty and Inline Error through the UI or sample data where you can; list states you could not trigger).

   **Layout with real data.** On every populated capture, check what an empty render cannot show: gaps between stacked panels (a short panel next to a tall one leaving dead space below it), uneven columns (cards or grid columns of different heights or widths that should match), and long tables or lists pushing sibling panels down or off screen instead of scrolling inside their container. Each one is a failure for step 3, the same as a geometry check. In the summary, name for each route the screenshot that shows it populated.
3. **Failures:** invoke `Skill(skill: "systematic-debugging")`. Reproduce, find the root cause, fix it, re-run the audit. No magic margins to hide a collision.
4. **Release gate**, by stack. All must pass, with the real output shown:

   | Stack | Commands |
   |---|---|
   | Next.js | `npx tsc --noEmit` · `npm run lint` · `npm test` · `npm run build` |
   | PHP | `php -l` on changed files · `composer test` or `vendor/bin/phpunit` · Tailwind CLI build |
   | .NET | `dotnet build` · `dotnet test` |

   A missing script (for example no `test` script yet) is reported as missing, never as passing.
5. **Offer `/code-review`** on the branch diff: "Run `/code-review` on this branch before the final commit?" Apply confirmed findings, then re-run the gate.
6. **Verify:** invoke `Skill(skill: "verification-before-completion")`. Claim done only with the evidence in hand: audit summary, screenshot paths (with the populated capture per data-driven route), gate output.
7. **Wrap-up** (below), then the final checkpoint commit.

## Wrap-up (end of every mode)

Per the project's `CLAUDE.md` Session Wrap-Up Protocol, in order:

0. `docs/memory/00-index.md`: rewrite "Now" (active work, queued decisions, conventions such as test data).
1. `docs/memory/04-current-sprint.md`: completed items with `YYYY-MM-DD HH:mm:ss` timestamps, one line each, detail in `log/`; mark the project-studio ledger done.
2. `docs/memory/02-decisions.md`: a new `decisions/ADR-YYYYMMDD-<slug>.md` plus index row for each design or architecture choice made in this run (for example the visual direction from `frontend-design` or the mockup pick with its source and the user's reason, a redesign replacing the old world, the B0 sample-data boundary, the shell and navigation taxonomy from `ux-flow`). Update the Decision Index.
3. `docs/memory/01-architecture.md` (module map) and the matching `architecture/*.md`: new routes, shells, token files, copy modules, scripts, and a link to `docs/<slug>/03-user-journey.md` when `ux-flow` ran, to the audit report when `audit` ran, to the guide index or manual when `docs` ran, and to `04-domain-model.md`, `05-api-contracts.md`, the backend assessment and `.layers.json` when `backend` ran. An `audit` run adds no ADRs (it decides nothing); it adds its suggested fixing order to `05-backlog.md` when that file exists.
3b. `python <project-studio-dir>/scripts/icm_check.py --strict`: every memory row `ok` (sizes, links, queued decisions listed in Now). Fix what it names before the graphs.
4. Graphs, once, at the project root: `code-review-graph build`, then `graphify update .`. Never during active work. `icm-setup` builds them in I5 step 1 and skips this step. Both commands parse code locally with no AI; never swap in `graphify extract` or `graphify label` here.
