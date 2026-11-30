# Mode 5: ux-flow (User Journey & Low-Fidelity Wireframing)

Structure before styling. This mode decides who sees which menu, which screen follows which action, which container each task lives in, and what every screen shows in its five states. It never picks fonts, colors, or a visual direction: that stays with `frontend-design` in the UI modes. Wireframes are grayscale ASCII.

Two entry points, one procedure:

| Entry | Source of truth | Runs as | Hands off to |
|---|---|---|---|
| Greenfield | the locked PRD `docs/<slug>/01-prd.md` | U1, U2 inside `new-project`, between N1 and N2 | N2 (Phase 1 of the delivery plan is built from the screen inventory) |
| Brownfield | existing routes, layouts, and navigation components | standalone mode: U1, U2 | `redesign` (navigation, shell, or container changes) or `refine` (missing states only) or `baseline-ui` (routes not built yet) |

Act as an opinionated UX architect, not an interviewer. Extract silently, propose a full blueprint with rationale, then ask only the 2 to 3 questions the evidence cannot settle.

---

## 1. UX laws (cite by name in every rationale)

Every blueprint decision carries a one-line rationale that names one of these laws. Use the exact names below so rationales stay consistent across projects.

| Law | Rule it enforces here |
|---|---|
| **Miller's Law** | Working memory holds a handful of chunks. Cap top-level navigation at 5 to 7 items per role; chunk the rest into groups; keep menu depth at 2 levels or less. |
| **Fitts's Law** | Time to hit a target grows with distance and shrinks with size. Put the primary action where the eye and pointer already are (sticky action bar, row actions, bottom tab bar in the thumb zone on mobile); targets at least 44 px. |
| **Jakob's Law** | Users spend most of their time in other products and expect yours to work the same way. Use conventional shells (sidebar for operational tools, top nav for portals, bottom tabs on mobile) and keep legacy conventions trained users rely on. |
| **Progressive Disclosure** | Show what the current step needs; defer the rest. Wizards and drawers for infrequent or public flows; advanced options behind an explicit toggle; detail on demand. |
| **Task-Based IA** | Organize by what people do, not by how data is stored. Menus follow roles, mental models, and workflow stages; never one menu item per database table. |

Rationale format, one line each: `<decision>: <why it fits this product> (<Law>)`.
Example: `Approvals queue auto-advances after each decision: approvers clear 40+ items per session and returning to the list costs a click per item (Fitts's Law).`

---

## 2. Menu taxonomy rules

1. **Group by task, then by stage.** Top-level items are jobs ("Approve requests", "Payroll runs"), or workflow stages ("Intake", "Review", "Released"), never tables ("tbl_requests", "Employees_Master"). (Task-Based IA)
2. **Role-scoped.** Each role gets its own tree. A role never sees an item it can never use; it sees a Permission-Restricted state only on deep links. (Task-Based IA)
3. **5 to 7 top-level items per role.** More than 7: chunk into labeled groups or move rare items into a "More" or Settings area. Fewer than 3: consider top navigation instead of a sidebar. (Miller's Law)
4. **Depth 2 at most.** A third level becomes tabs or filters on the page, not menu nesting. (Miller's Law)
5. **One home per destination.** No item appears in two groups. Cross-links go in page content, not duplicate menu entries.
6. **Plain labels.** Words the users say, never column names or internal codes (matches `03-rules.md` UI guardrail 6). (Jakob's Law)
7. **Order by frequency, then workflow.** The daily task sits first; Settings, Admin, and Help sit last, visually separated.
8. **More than 20 destinations** for any role: add a search or command palette in addition to the menu, never instead of it.

---

## 3. Shell selection

| Product shape | Shell | Law |
|---|---|---|
| Multi-module or multi-tenant operational tool, daily use, more than 7 destinations across roles | **Sidebar + context header** (tenant or workspace switcher, breadcrumb, page title, page actions) | Jakob's Law, Miller's Law |
| Flat portal or public site with 3 to 5 sections, low to medium frequency | **Top navigation** | Jakob's Law |
| Mobile-first product, or the mobile view of either shell | **Bottom tab bar, max 5 tabs**; overflow goes to a "More" tab | Fitts's Law, Miller's Law |
| Mixed: public marketing plus a signed-in app | Top nav for public routes, sidebar shell for the app, separate layouts | Jakob's Law |

On mobile, a sidebar shell collapses to a drawer plus a bottom tab bar holding the role's top 4 tasks.

---

## 4. Container selection

| Task | Container | Law |
|---|---|---|
| Quick inspection or inline edit of one record (up to about 8 fields) where the list's filters, sort, and scroll must survive | **Slide-over drawer** | Progressive Disclosure |
| Complex form: multiple tabs, parent-child records (header plus line items), more than about 8 fields, or work that needs its own shareable URL | **Dedicated full page** | Progressive Disclosure, Jakob's Law |
| Short confirmation, destructive-action check, or input of fewer than 4 fields | **Modal** | Fitts's Law |
| Infrequent, multi-step, or public flow where steps depend on earlier answers | **Step-by-step wizard** (full page, visible progress, back without data loss) | Progressive Disclosure |
| Single-value toggle or status change done many times a day | **Inline control in the table row** | Fitts's Law |

Hard rules:
- Never a modal over a modal. Never a form of 4+ fields in a modal.
- Every drawer and page that shows a record has a URL (`?id=` for drawers) so Back, refresh, and deep links work. (Jakob's Law)
- Closing a drawer or cancelling a form returns to the exact list state: filters, sort, page, scroll.

---

## 5. Density matching

Classify every screen by who uses it and how often.

| Usage class | Who | Pattern | Law |
|---|---|---|---|
| **High-frequency operator** | uses the screen many times a day | High-density table, sticky action bar, keyboard shortcuts, bulk actions, row actions, saved filters, minimal-click paths (target: the core task in 3 clicks or fewer from the landing screen) | Fitts's Law, Miller's Law |
| **Periodic** | weekly or monthly | Standard density, clear headings, inline help text on rare fields | Jakob's Law |
| **Infrequent or public** | first visit, once a year, or unauthenticated | Progressive disclosure, wizards, one primary action per screen, generous spacing, explanatory empty states | Progressive Disclosure |

---

## 6. Transitions

Define the landing point of every action. No action may leave the user on an ambiguous screen.

| Action | Default transition | When to override |
|---|---|---|
| Create a record | Go to the new record's detail page with a success toast | If users create many in a row: stay on a blank form ("Save and add another") |
| Save in a drawer | Stay on the list, close the drawer, highlight the updated row | |
| Decide on a queue item (approve, reject, assign) | **Auto-advance** to the next item in the queue; a "Back to queue" link stays visible; on the last item, return to the queue with an "All done" empty state | If decisions need cross-checking against the list: **return to list** |
| Delete | Return to the list with an Undo toast | Irreversible deletes get a confirmation modal first |
| Cancel or close | Return to the previous screen with its state preserved | |
| Session or permission loss mid-task | Keep the input, show the Permission-Restricted or sign-in state, return to the same step after recovery | |

---

## 7. The five required states

Every wireframed screen shows all five. When a state cannot occur on a screen, write `n/a: <reason>` instead of dropping it, so a missing state is always a decision, not an oversight.

| State | Must contain |
|---|---|
| **Populated** | Real-shaped data, the primary action, row or item actions |
| **Loading** | A skeleton shaped like the populated layout (not a lone spinner); the shell and navigation stay usable |
| **Empty** | Why it is empty and one **primary CTA**. Distinguish first-use empty ("No requests yet" + "Create request") from filtered empty ("No matches" + "Clear filters") |
| **Inline Error** | The error next to the region or field that failed, the user's input kept, a retry action; the rest of the screen keeps working |
| **Permission-Restricted** | What is restricted, why in plain words, and who to ask; no data leaks in counts or titles |

---

## 8. U1: Extract and propose (writes nothing except the ledger)

### Step 0, pick the source

Use the first that exists, and record it in the journey's **Source:** line:

1. PRD (`docs/<slug>/01-prd.md` or another PRD in `docs/`)
2. Specs in `docs/`, then `PRODUCT.md`
3. `README.md` (product purpose, audience, roles it names)
4. Code only: routes, layouts, navigation, role guards

Docs and code combine: a brownfield project with a README still gets the full code scan below; the README only fills in purpose, audience and role names.

**No docs and no routes:** there is nothing to extract. Stop and offer `new-project`, which writes the PRD and then runs U1 and U2 on it. Never run a from-scratch product interview inside `ux-flow`.

### Step 1, silent extraction

Do not ask what the sources answer.

**Greenfield:** read `docs/<slug>/01-prd.md` sections 3 (users and roles), 5 (scope), 6 (workflows), 8 (constraints). List roles, jobs per role, frequency per job, entities, and workflow stages.

**Brownfield:** follow the project's CLAUDE.md search protocol (code-review-graph and graphify first when they exist), then read in slices:
1. Routes, using the route discovery table in `intake.md`.
2. Layouts and shells: `layout.tsx` files, master pages, `_Layout.cshtml`, PHP header includes.
3. Navigation components: grep for `nav`, `sidebar`, `menu`, `tabs`, `breadcrumb` in component names and markup.
4. Role checks: middleware, guards, `[Authorize]`, session role checks, RLS policies that gate screens.
5. State coverage: grep for loading, empty, error, and forbidden handling per route.

When a `docs/audit/*-audit.md` report exists, read its "Structure and flows" findings first and confirm each against the code instead of re-deriving it.

Brownfield audit findings to report (one line each, with file references):
- Top-level items over 7 for any role, or depth over 2
- Items that mirror tables instead of tasks
- Orphan routes (no menu entry) and dead entries (menu item to a missing route)
- Duplicated destinations
- Modals with 4+ fields, nested modals, drawers or pages without a URL
- Screens missing any of the five states
- Actions with no defined landing point

### Step 2, blueprint proposal

Present in chat, in this order, compact:

1. **Role-to-menu taxonomy:** one tree per role, each item with route and usage class.
2. **Shell:** the choice and its rationale.
3. **Screen inventory:** table of route, role(s), container, density class, primary action.
4. **Transitions:** the key flows as a Mermaid `flowchart`, plus the non-default transitions with rationale.
5. **Brownfield only:** a current vs. target table (current item, target home, change, redirect needed).

Every decision carries a one-line rationale citing a law from section 1.

**Evidence tags.** Code proves structure (routes, menus, guards, containers, state handling) but not intent. When the source is code only, or the docs are silent on a point, tag the decision `[inferred]` and say what it was inferred from (`[inferred: route names]`, `[inferred: form labels]`). Usage class, landing page per role, task-based group names, and queue transitions are almost always `[inferred]` without a PRD.

### Step 3, targeted override check

Ask **2 to 3** questions, no more, only about what the sources leave open. Use AskUserQuestion, recommended option first.

**Priority when decisions are `[inferred]`:** spend the questions on the riskiest inferences first, before business rules: (1) each role's daily job and how often they do it, since it drives density, landing pages and transitions; (2) whether the inferred task groups match how users talk about their work. Business rules come only with questions left over.

Inferred items the user did not confirm stay tagged `[inferred]` in `03-user-journey.md` and are listed in its "Open questions" section. Downstream modes (`redesign`, `refine`, `baseline-ui`) treat them as proposals: build them, but list them in the Finish report for the user to verify.

Typical business-rule candidates:

- **Post-approval routing:** after approving a queue item, auto-advance (Recommended for queues over about 10 items) or return to the list?
- **Cross-tenant visibility:** can any role see records across tenants or branches? If yes, the context header gets a tenant switcher and lists get a tenant column.
- **Legacy menu conventions:** must trained users keep existing menu names or order (Jakob's Law), or may the target taxonomy replace them with redirects?
- **Default landing page per role:** dashboard or the role's daily queue?
- **Mobile priority:** which 4 tasks earn the bottom tab bar?

Never ask about something the PRD or code already settles; state the inference instead.

Record the answers in the ledger (brownfield) or hold them in the conversation (greenfield, where `docs/memory/` does not exist until N3). Brownfield without `docs/memory/04-current-sprint.md`: follow the "No ledger file yet" rule in `intake.md`.

---

## 9. U2: Write the user journey and checkpoint

1. Get the timestamp from the shell (`date "+%Y-%m-%d %H:%M:%S"`, PowerShell `Get-Date -Format "yyyy-MM-dd HH:mm:ss"`).
2. Write `docs/<slug>/03-user-journey.md` from the template below. Brownfield with no `docs/<slug>/` yet: use the existing product docs folder if there is one, otherwise ask for the slug (default: the repo folder name). If the file exists, show the difference and ask before merging.
3. Run the rules scan from `gate-and-wrap-up.md` on the file. Wireframes use plain ASCII (`+`, `-`, `|`, `[ ]`), so they never trip the dash check.
4. Collect ADR candidates: the shell choice, the navigation taxonomy, and any non-default transition rule. Greenfield: they join the ADR list that N2 drafts. Brownfield: they are written to `docs/memory/02-decisions.md` at wrap-up.
5. Checkpoint per `gate-and-wrap-up.md`.
   - Greenfield: if the folder is not a git repo yet, skip the commit; the N4 scaffold commit includes `03-user-journey.md`. Continue straight to N2.
   - Brownfield: commit `ux-flow U2: user journey for <scope>`, then hand off (section 10).

### `03-user-journey.md` template

````markdown
# <Product> User Journey

**Version:** 0.1 · **Updated:** <ts> · **Status:** Confirmed
**Source:** <PRD path | specs | PRODUCT.md | README.md | code only (existing app audit)>
**Evidence:** items tagged `[inferred: <basis>]` are proposals the user has not confirmed; they are listed in section 9
**Feeds:** <02-delivery-plan.md Phase 1 | redesign | refine | baseline-ui>

## 1. Roles and usage

| Role | Daily jobs | Usage class | Landing page |
|---|---|---|---|
| <role> | <jobs> | High-frequency operator | `/<route>` |

## 2. Shell

**Choice:** <shell>. <rationale> (<Law>)
**Mobile:** <bottom tabs and their 4 or 5 items, or n/a>

## 3. Menu trees

### <Role>

```text
<Group or item>            /<route>          [usage class]
  <Item>                   /<route>
<Item>                     /<route>
---
Settings                   /settings
```

Rationale: <one line per notable choice> (<Law>)

## 4. Screen inventory

| Route | Screen | Roles | Container | Density | Primary action |
|---|---|---|---|---|---|
| `/<route>` | <name> | <roles> | Full page | High | <action> |

## 5. Page transitions

```mermaid
flowchart LR
  Queue[Approvals queue] -->|open item| Detail[Request detail drawer]
  Detail -->|approve or reject| Next{More items?}
  Next -->|yes| Detail
  Next -->|no| Done[Queue: All done empty state]
  Detail -->|back to queue| Queue
```

Non-default transitions: <action: landing point, rationale (Law)>

## 6. Screen states

One block per screen in the inventory.

### <Screen> (`/<route>`)

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Populated: data
  Loading --> Empty: no rows
  Loading --> InlineError: request fails
  Loading --> Restricted: role lacks access
  InlineError --> Loading: retry
  Empty --> Populated: primary CTA creates first record
```

**Populated**

```text
+----------------------------------------------------------+
| [Context header: Tenant v]  Requests            [+ New]  |
+-----------+----------------------------------------------+
| Nav       | [Search........] [Status v] [Date v]         |
| > Queue   | +----+-----------+---------+--------+------+ |
|   Reports | | [] | Ref       | Owner   | Status | ...  | |
|   Settings| | [] | REQ-0012  | A. Cruz | Open   | [>]  | |
|           | +----+-----------+---------+--------+------+ |
|           | [Sticky bar: 2 selected  (Approve) (Reject)] |
+-----------+----------------------------------------------+
```

**Loading:** <skeleton description or wireframe>
**Empty:** <message> + primary CTA `<label>` (first use); filtered empty: "Clear filters"
**Inline Error:** <where it shows, retry action, input kept>
**Permission-Restricted:** <message, who to ask> or `n/a: <reason>`

## 7. Current vs. target (brownfield only)

| Current | Target | Change | Redirect |
|---|---|---|---|
| <menu item or route> | <new home> | moved / renamed / merged / removed | `/<old>` to `/<new>` |

## 8. Decisions for ADRs

- <decision> (<Law>)

## 9. Open questions

- `[inferred: <basis>]` <decision>: <what would confirm or change it>
````

Sample rows and the example wireframe show the shape only. Replace every `<...>` and every sample value with the project's own; never ship the sample `REQ-0012` or `A. Cruz` rows.

---

## 10. Handoff

**Greenfield:** continue to N2. Tell `writing-plans` that Phase 1 (baseline UI) is built from section 4 (screen inventory) and section 3 (menu trees) of `03-user-journey.md`, one task per shell and route group.

**Brownfield:** pick the next mode from what the blueprint changes, and offer it:

| The confirmed blueprint changes | Next mode |
|---|---|
| Menu taxonomy, shell, route structure, or containers, and the user is fine with the current look | `redesign`, **structure-only** variant (recommended default for cluttered menus and broken flows) |
| Menu taxonomy, shell, route structure, or containers, and the user also wants a new look | `redesign`, new-world variant (IA changes are in scope because this document approved them) |
| Only missing states, transitions inside existing screens, or labels | `refine` (states and point copy edits; no navigation changes) |
| Routes that do not exist yet | `baseline-ui` (B0 builds shells and routes from the screen inventory) |

> The user journey is confirmed and committed (<hash>). Next suggested mode: **<mode>**, because <one line>. Start it now?

On yes, continue at intake step 3 for that mode with `03-user-journey.md` already read; do not re-ask what it settles.
