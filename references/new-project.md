# Mode 1: new-project

Batches in order: N1, U1, U2, N2, N3, N4, N5. U1 and U2 are the `ux-flow` batches (`ux-flow.md`), run between the PRD and the delivery plan so Phase 1 is planned from a confirmed screen inventory. Finish each before starting the next, and checkpoint (see `gate-and-wrap-up.md`) after N2, N3 and N4. Until N3 creates `docs/memory/04-current-sprint.md`, the ledger lives in the conversation and `01-prd.md` and `03-user-journey.md` on disk are the record; stay in the session through N3.

The batch IDs N1 to N5 keep their original meaning (N3 is always the scaffold), so ledgers written before `ux-flow` existed still resume correctly.

## Document layout

This skill overrides the default output paths of `brainstorming` (`docs/superpowers/specs/`) and `writing-plans` (`docs/superpowers/plans/`). Tell each skill the path below when you invoke it.

```text
docs/
  <slug>/
    01-prd.md               PRD (from brainstorming)
    02-delivery-plan.md     phased delivery plan (from writing-plans, written after the journey)
    03-user-journey.md      menu trees, transitions, containers, wireframes (from ux-flow)
    specs/<deliverable>.md  one standalone spec per deliverable, only when needed
  memory/
    01-architecture.md
    02-decisions.md         every ADR lives here
    03-rules.md
    04-current-sprint.md    includes the project-studio ledger section
    05-backlog.md
```

## N1: Discovery and PRD (`brainstorming`)

1. Invoke `Skill(skill: "brainstorming")`. Feed it the intake answers so it does not re-ask them.
2. Follow its one-question-at-a-time flow for what intake left open: users and roles, the jobs they do, the first-release scope, what is explicitly out of scope, constraints.
3. When it reaches the design write-up, write it to `docs/<slug>/01-prd.md` with this outline (drop sections that do not apply; do not pad):

```markdown
# <Product> PRD

**Version:** 0.1 · **Updated:** YYYY-MM-DD HH:mm:ss · **Status:** Draft

## 1. Summary
## 2. Problem and current state
## 3. Users and roles
## 4. Goals and non-goals
## 5. First release scope
### 5.1 Deliverables (link specs/ files here)
## 6. Workflows (one subsection per core flow; Mermaid where it helps)
## 7. Data and integrations
## 8. Constraints (security, compliance, parity, accessibility, deployment)
## 9. Success measures
## 10. Open questions
```

4. Keep a running list of **ADR candidates**: every choice with a real alternative (stack, auth model, tenancy, data store, deployment, UI track order).
5. Rules: no invented numbers, customers, or claims. Unknowns go in "Open questions". No em or en dashes.
6. **PRD lock.** Show the PRD outline and ask the user to approve it or change it. Apply their edits. `ux-flow` starts only from an approved PRD; later changes to roles, scope or workflows send you back here before U1.

## U1, U2: User journey (`ux-flow`)

**Load:** `ux-flow.md`.

Run U1 (silent extraction from the locked PRD, blueprint proposal with law-cited rationale, 2 to 3 override questions) and U2 (write `docs/<slug>/03-user-journey.md`, rules scan) exactly as `ux-flow.md` describes. Add the journey's ADR candidates (shell, navigation taxonomy, non-default transitions) to the running list. No commit if the folder is not a git repo yet; N4 commits it with the scaffold.

## N2: Delivery plan and ADRs (`writing-plans`)

1. Invoke `Skill(skill: "writing-plans")` against `docs/<slug>/01-prd.md` and `docs/<slug>/03-user-journey.md`. Save to `docs/<slug>/02-delivery-plan.md`. Keep its phase and task structure; each phase should produce working, testable software.
2. The first phases are fixed by this skill: Phase 0 is the scaffold and tooling (N3, N4); Phase 1 is the baseline UI (Mode 2), with one task per shell and route group taken from the journey's screen inventory and menu trees. Phase 1 lists no route the journey does not contain. Product phases follow.
3. Turn the ADR candidates into ADR drafts (format in `scaffold-templates.md`, section `02-decisions.md`). Id each one `ADR-YYYYMMDD-<slug>` from its approval date (never sequential numbers, which collide across branches).
4. **Approval gate.** Show the phase list (Phase 1 route list called out) and the ADR titles with one-line decisions. The PRD and journey were confirmed earlier; mention them only if planning exposed a conflict with either. Ask the user to approve or change each. Polish the docs with their edits. Do not start N3 without an explicit approval.

## N3: ICM scaffold

**Load:** `scaffold-templates.md`.

1. Get the timestamp once: `date "+%Y-%m-%d %H:%M:%S"` (PowerShell: `Get-Date -Format "yyyy-MM-dd HH:mm:ss"`).
2. Create, in this order: `docs/memory/00-index.md` to `05`, `CLAUDE.md`, `.cursor/rules/icm-memory.mdc`, `.gitignore`, `.graphifyignore`, `.code-review-graphignore`.
3. Fill every placeholder from the PRD, plan and ADRs. Pick the stack blocks that match the confirmed stack.
4. For each target that already exists: show the difference, ask, then merge. Never drop the user's existing lines.
5. Add the ledger section to `04-current-sprint.md` (format in `intake.md`).
6. Run the rules scan from `gate-and-wrap-up.md` on every created file.

### Stack scaffolding (only when the user asks for app scaffolding in this run)

The default stack is **Next.js + Supabase + offline Tailwind CSS**. Confirmed during intake; an override replaces it cleanly.

| Stack | Scaffold | Tailwind (offline) |
|---|---|---|
| Next.js + Supabase (default) | `npx create-next-app@latest . --ts --eslint --app --src-dir --tailwind --import-alias "@/*" --use-npm`, then `npm i @supabase/supabase-js @supabase/ssr` | `--tailwind` installs `tailwindcss` and `@tailwindcss/postcss` from npm (local, no CDN). Then remove the template's `next/font/google` import from `src/app/layout.tsx` and replace it with `@fontsource/<family>` or `next/font/local`. Verify `globals.css` starts with `@import "tailwindcss";` |
| PHP + MSSQL | Composer project or plain `public/` + `src/`; `pdo_sqlsrv` with parameterized queries only | Tailwind standalone CLI binary in `tools/`, `tools/tailwindcss -i assets/css/input.css -o public/assets/css/app.css --minify`; pages link only `/assets/css/app.css` |
| .NET (ASP.NET Core) | `dotnet new webapp` or `dotnet new razor` | Standalone CLI, output to `wwwroot/css/app.css`, run from an MSBuild `BeforeBuild` target |

Fonts: `@fontsource/<family>` packages or font files under `public/fonts/` with `next/font/local` (Next.js) or `@font-face` (other stacks). Never `next/font/google` in an offline project, never a Google Fonts `<link>`.

Before the scaffold commands run, confirm them with the user; they write many files. Never run `create-next-app` over a non-empty directory without asking.

## N4: Tooling

Run from the project root. Ask before each step that changes global state.

1. **Git.** If not a repo and the user agreed: `git init -b main`. Never add a remote or push without asking.
2. **graphify.** Load the `graphify` skill only for its Step 1 (install check). If `graphify` is not on PATH, install with `uv tool install graphifyy` (fallback `pipx install graphifyy`, then `pip install graphifyy`). Build the first graph: `graphify update .` (code extraction only, no LLM key needed). Confirm `graphify-out/GRAPH_REPORT.md` exists.
3. **code-review-graph.** If missing: `uv tool install code-review-graph` (or `pipx install code-review-graph`). Register the MCP server without letting it rewrite our CLAUDE.md: `code-review-graph install --platform claude-code --no-instructions -y`. Preview first with `--dry-run` and show the user. Then `code-review-graph build` and `code-review-graph status`.
4. **Built-in `/code-review`.** Nothing to install. Note in the summary that `/code-review` runs on the branch diff before commits (offered at every final gate).
5. **Worktrees** (only if the user said yes at intake): invoke `Skill(skill: "using-git-worktrees")`. Default `.worktrees/`; the scaffold `.gitignore` already ignores it. Verify with `git check-ignore -q .worktrees`.
6. **Commit.** `git add` the scaffold explicitly (no `-A`), including `docs/<slug>/01-prd.md`, `02-delivery-plan.md` and `03-user-journey.md` if they are not committed yet, then commit with a message like `Scaffold <Product>: PRD, user journey, ADRs, ICM memory, graph tooling`. Never commit `.env*.local`, `graphify-out/`, or `.code-review-graph/`.

## N5: Handoff

Report the created files, ADR list, tool status (`graphify` node count, `code-review-graph status`), and commit hash. Then ask:

> The docs are approved and the scaffold is committed. Start `baseline-ui` now? Pick the first track: Public / Marketing or App / Admin.

On yes, continue at intake step 3 for `baseline-ui` with the PRD and `03-user-journey.md` already read; do not re-ask what Mode 1 settled. The journey answers the "which routes or shells" question.

When the PRD has workflows or data beyond static content (PRD sections 6 and 7), offer `backend` (New track) first, in the same message:

> Recommended first: `backend`, so the screens are built on real use cases instead of "Sample data" mocks. It writes the domain model, the use-case contracts and the backend principles, and asks for approval before building. Start `backend`, or go straight to `baseline-ui`?

`backend` then skips the track and stack questions (Mode 1 settled them) and asks only what must be swappable.
