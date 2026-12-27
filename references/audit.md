# Mode 6: audit (findings only)

Read during the `audit` mode. The audit reports; it never repairs. Every finding names the mode that would fix it, so the user chooses what to change next.

## 1. Write boundary

The audit writes exactly three things:

1. The ledger section in `docs/memory/04-current-sprint.md` (or keeps it in the conversation, per "No ledger file yet" in `intake.md`).
2. Screenshots and `report.json` from `viewport_audit.py`, under `.audit/<YYYY-MM-DD>/`. Check `git check-ignore -q .audit` first; if it is not ignored, ask before adding `.audit/` to `.gitignore` in a marked block, or keep the screenshots out of the commit.
3. The report, `docs/audit/<YYYY-MM-DD>-audit.md` (or chat only, if the intake said so).

Nothing else. No source, config, style, copy, test or doc edits, including "while I'm here" fixes and fixes a companion skill offers to apply. When a companion skill wants to edit, record its proposed change as a finding and move on. A build or test command that writes to its own output folder (`.next/`, `bin/`, `coverage/`) is allowed only after the user agreed at intake.

## 2. Intake questions

Ask with AskUserQuestion, at most four, recommended option first:

1. **Areas** (multi-select): structure and flows · UI and visual rules · accessibility and motion · docs and memory · backend structure. (Recommended: all five; backend structure only when the project has server code.)
2. **Routes in scope:** offer the discovered route list grouped by role or route group. (Recommended: every route a primary role uses daily, plus the public landing page.)
3. **Running the app:** confirm the inferred dev command and port (`npm run dev` on 3000, `php -S localhost:8000 -t public`, `dotnet run`), or "cannot run here" (A2 then covers only what runs without a server and says so in the report).
4. **Report destination:** **`docs/audit/<date>-audit.md`, committed (Recommended)**, or chat only.

Also confirm at intake whether the release-gate build may run (it writes build output). Tests and type checks run without asking when they do not write tracked files.

## 3. A1: Static review

Follow the project's CLAUDE.md search protocol first (code-review-graph and graphify when they exist), then read in targeted slices. Record findings in the ledger as you go; write no report yet.

### Structure and flows

Run the brownfield extraction in `ux-flow.md` section 8, step 1, and report its audit list: top-level items over 7 or depth over 2, items that mirror tables instead of tasks, orphan routes and dead menu entries, duplicated destinations, modals with 4+ fields or nested modals, drawers or pages without a URL, screens missing any of the five states, actions with no landing point. When `03-user-journey.md` exists, add every place the code differs from it (menu tree, shell, container, transition, state).

### UI and visual rules

- `python <project-studio-dir>/scripts/rules_scan.py <paths>` on the UI source folders in scope (pass folders or files; the scan skips `node_modules/`, `.next/` and graph outputs). Each hit is a finding.
- Typography and tokens: hard-coded colors, font sizes and spacing that bypass the token file or `DESIGN.md`; more than one H1 per page; figures without `tabular-nums`.
- Copy: marketing strings inlined in components instead of copy modules; invented prices, limits, metrics, logos or testimonials (Truth in claims, `ui-chains.md`).
- Components that break the component rules in `ui-chains.md`: mixed loading and display, whole records passed for a few fields, or duplicated shared pieces.
- `impeccable` (if found): `Skill(skill: "impeccable", args: "audit <target>")`, findings only.
- `web-design-guidelines` (if found): run it against the files in scope and record its findings.

### Accessibility and motion (static part)

`fixing-accessibility` (if found) as a checklist, or the WCAG 2.2 AA fallback row in `SKILL.md`: labels on every control, visible focus, keyboard reach, dialog focus handling, alt text, contrast from token values. Motion: animated properties other than `transform` and `opacity`, missing `prefers-reduced-motion` paths, scroll-linked layout work.

### Docs and memory

- README: every install and run command, script name, env var, path and badge against the repo. A claim the repo does not prove is a finding.
- `docs/memory/`: sprint file older than the last few commits, decisions in code with no ADR, architecture file naming routes or modules that no longer exist.
- PRD and specs vs. code: features documented but missing, or built but undocumented.
- `CLAUDE.md`: rules the code visibly breaks.

### Backend structure

Static only. Use the tangle search in `intake.md` (`backend` question script) and the graph, then confirm each hit in the source.

- SQL, a query builder, an ORM call or a database client imported in a controller, view, page, component or Server Action.
- Business rules (status changes, calculations, approval logic) inside controllers or views instead of a use case.
- Permissions enforced only in the database (for example RLS with no check in app code) or only in the UI (a hidden button with no server check).
- The same rule copied in several places; functions or controllers far over the project's usual size (`refactor-safely` large-function finder, read-only).
- Use cases or controllers with no tests.
- When `.layers.json` exists: run `python <project-studio-dir>/scripts/layer_check.py` and record each violation.
- When `docs/memory/03-rules.md` has a `## Backend principles` section: every place the code breaks a listed principle.

Every finding in this area names `backend` (Untangle track) as the fixing mode, except a missing permission check on the server, which is a Critical "code change" fix first.

## 4. A2: Runtime review

Skip any part the intake ruled out, and say which in the report.

0. **Test data:** name the data each route in scope is captured with (period, filters, record), from the ledger's `Test data:` line. If it is missing or does not cover a route, ask once for every uncovered route and write the answer to the ledger (the ledger is inside the write boundary). The populated data rule in `gate-and-wrap-up.md` step 0 applies: every data-driven route gets at least one Populated capture plus the Empty capture. When only empty renders can be reached, the runtime review of that route is incomplete: record it as a finding ("populated state not reviewed: no test data") instead of reporting the layout as clean.
1. Start the app as the intake confirmed (through `webapp-testing`'s `with_server.py` when found; otherwise in the background yourself), then:

   ```bash
   python <project-studio-dir>/scripts/viewport_audit.py --route <route> [--route <route> ...] --out .audit/<YYYY-MM-DD> --label audit
   ```

   The platform notes in `gate-and-wrap-up.md` apply (`MSYS_NO_PATHCONV=1` in Git Bash, `--base` for non-Node stacks, `--ignore` for dev toolbars). Add `--click` states for every button that opens, expands or docks something and `--bottom-bar` for sticky bars (`gate-and-wrap-up.md`, "Interaction states"), and `--storage-state` behind a sign-in. Its failures are findings, not something to fix.
2. **Look at every screenshot** with the Read tool. Record weak hierarchy, text on busy backgrounds, screens that read as a template, and anything the geometry checks cannot see. On populated captures, also record layout faults that only real data shows: gaps between stacked panels, uneven columns, and long tables or lists pushing sibling panels down instead of scrolling inside their container (`gate-and-wrap-up.md`, "Layout with real data").
3. **Five states:** for each route in scope, try to trigger Loading, Empty, Inline Error and Permission-Restricted (sample data, a bad input, a lower-privileged role). Each state you could not reach is listed, not guessed.
4. **Release-gate commands** from `gate-and-wrap-up.md` for the stack (types, lint, tests, and build if agreed). Record each command's pass or fail with the first relevant lines of output. A missing script is a finding.

## 5. Finding format and severity

One row per finding. Merge duplicates: one finding per root cause, with every location listed.

| Field | Content |
|---|---|
| ID | `A-<area letter><number>`: S structure, U UI, X accessibility and motion, D docs, B backend (for example `A-S3`) |
| Severity | **Critical:** a role cannot finish a core task, data is exposed to the wrong role, or the gate fails. **Major:** a task is slowed or confusing, a WCAG 2.2 AA failure, a guardrail break (CDN, banned gradient), a docs claim that is false. **Minor:** inconsistency, polish, a missing non-blocking state. |
| Evidence | `file:line`, a screenshot path, or the command and its output. No finding without evidence. |
| Basis | The rule, UX law or document it breaks (`ux-flow.md` Miller's Law, `03-user-journey.md` section 3, WCAG 2.4.7, `rules_scan` CDN) |
| Fix with | The mode that owns the fix: `ux-flow` (structure needs a decision first), `redesign` structure only (menus, containers, transitions), `redesign` new world (the look), `refine` (polish, missing states inside the layout), `docs` (README, guides), `backend` Untangle (tangled data access, rules or permissions), or "code change" (a bug outside project-studio's modes) |

Code proves structure, not intent. When a finding depends on how users work (a menu that mirrors tables may be what a trained team expects), tag it `[inferred]` and say what it rests on.

## 6. A3: Report template

Write `docs/audit/<YYYY-MM-DD>-audit.md`:

```markdown
# <Product> Audit

**Date:** YYYY-MM-DD HH:mm:ss
**Areas:** <list> · **Routes:** <list or count> · **Measured against:** <03-user-journey.md | DESIGN.md | PRD | project-studio rules only>
**Not covered:** <parts skipped and why, or none>

## Summary

| Area | Critical | Major | Minor |
|---|---|---|---|

<Three to five sentences: the biggest problems, in plain language, and what fixing them would change for users.>

## Suggested order

1. `<mode>`: <finding IDs> · <why first>
2. ...

## Findings

### Structure and flows
| ID | Severity | Finding | Evidence | Basis | Fix with |
|---|---|---|---|---|---|

### UI and visual rules
### Accessibility and motion
### Docs and memory
### Backend structure

## Gate results

| Command | Result | Notes |
|---|---|---|

## Screenshots

`.audit/<YYYY-MM-DD>/audit/` (not committed) · routes and viewports captured

## Open questions
```

The suggested order follows dependencies: `ux-flow` before `redesign` when the structure needs decisions, `redesign` before `refine`, `backend` Untangle before a `redesign` that rewires the same screens (the screens then call use cases instead of queries), `docs` last (it documents the fixed app).

## 7. Checkpoint and hand off

Rules scan on the report, ledger rows done, commit only the report and the ledger (`Audit A3: <product> audit report`), ask before pushing. Then offer the first mode in the suggested order. A later run of that mode reads the report as an input: `ux-flow` takes the structure findings as its brownfield audit, `refine` takes the Minor UI and accessibility findings as its scope, and `backend` Untangle takes the backend findings as the starting list for its S0 assessment.
