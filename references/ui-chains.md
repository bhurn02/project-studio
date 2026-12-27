# UI chains (Modes 2, 3, 4)

Invoke every listed skill with the `Skill` tool, one call per skill, in table order. A skill intake did not find is not invoked: apply its row in `SKILL.md`, "Missing companion skills", and note `fallback: <skill>` in the ledger. Apply each skill's guidance through the project rules (`SKILL.md` non-negotiables plus `docs/memory/03-rules.md`). A later skill never overrides a guardrail: record the rejection in the ledger and move on.

`ui-ux-pro-max` is not part of any build chain. `frontend-design` owns the visual direction. The one exception is the optional mockup batch (BM, RM in `mockups.md`), where `ui-ux-pro-max` proposes one labeled candidate and the user's pick decides.

## Shared rules for every UI batch

- **Read first, in slices:** the ledger section, `PRODUCT.md`, `DESIGN.md` (if present), `docs/<slug>/03-user-journey.md` (if present: the menu tree, screen inventory and state blocks for the routes in scope), the spec for the routes in scope, and the components those routes import.
- **The user journey is binding when present.** Menus, shells, containers, transitions and the five states (Populated, Loading, Empty, Inline Error, Permission-Restricted) follow it. A design skill that suggests a different structure is logged as a rejected suggestion; a real problem with the journey goes to "Open items" and a `ux-flow` rerun, not a silent change.
- **Styling stays offline:** Tailwind classes compiled by the local build, tokens in CSS variables (`@theme` in Tailwind v4, or the project's token file). No CDN tags, no Google Fonts links. New fonts come from `@fontsource/*` or `next/font/local`.
- **Copy lives in typed modules**, one per surface (pattern: `src/components/<surface>/copy.ts`), so `copywriting` and `copy-editing` edit one place. Components never inline marketing strings.
- **Truth in claims:** never invent prices, limits, SLAs, customer names, logos, testimonials, certifications, or metrics. Ask for real values or use a clearly marked placeholder only when the user says so, and list every placeholder in the Finish report.
- **Figures** (currency, counts, IDs, dates) use `tabular-nums`.
- **Motion:** compositor-only properties (`transform`, `opacity`), a settled state for `prefers-reduced-motion`, and no scroll-jacking.

## Component rules (Modes 2 and 3)

Apply when creating or rebuilding components. The backend's SOLID principles, reduced to what helps on screens.

1. **One job.** A component loads data or displays it, not both. Split it when its parts change for different reasons, not because of its line count.
2. **No database access.** Pages, components and Server Actions call the project's use cases or existing data layer, never a database client. Hiding a button is not a permission check.
3. **Pass only what is needed.** A display component receives the fields it shows, not a whole record.
4. **Reuse before creating.** Check the existing components first. Share one money format, status badge and table style. Keep look-alikes separate when they change for different reasons.
5. **Compose before adding options.** When a shared component needs another on/off prop, consider passing the content in instead.

Keep it simple: no wrapper, hook or shared component for a single use unless it makes the code clearer.

By mode:

- `baseline-ui`: applies to every component built in B0 and B1.
- `redesign`: applies to components R1 rebuilds. In look only, restyle components without splitting or merging them.
- `refine`: does not apply. Log violations under "Open items".

## impeccable init check (Modes 2, 3, 4)

Intake recorded whether `PRODUCT.md` carries `<!-- impeccable:product-schema`. When the chain reaches impeccable and it is not initialized:

1. Invoke `Skill(skill: "impeccable", args: "init")`. Init writes `PRODUCT.md` only. It interviews for product truth, so feed it the PRD and intake answers to keep the questions short.
2. If it offers a build path (`comp` or `code`) and the user answers, it records the answer in `.impeccable/config.json`. Do not record a value the user did not choose.
3. Update the ledger: `impeccable initialized: yes (<ts>)`.
4. Commit `PRODUCT.md` and the `.impeccable/` files init names. `.impeccable/config.local.json` stays ignored.

Run impeccable's own setup (`<skill-base-dir>/scripts/impeccable context`) once per session as its SKILL.md instructs. On Windows without `sh`, use `impeccable.cmd`. If the launcher fails, follow impeccable's "Launcher unavailable" fallback and say so once.

## Smoke check (end of the first batch in each mode)

Use `webapp-testing`. Start the server through its helper and load each route at one desktop viewport: no page errors, no 404s for assets, the main heading renders. This is a smoke test; the full audit runs in the final batch.

```bash
python <webapp-testing-dir>/scripts/with_server.py --server "npm run dev" --port 3000 -- \
  python <project-studio-dir>/scripts/viewport_audit.py --route / --label smoke
```

In Git Bash, apply the `MSYS_NO_PATHCONV=1` note from `gate-and-wrap-up.md`. Without `webapp-testing`, start the dev server in the background and run only the `viewport_audit.py` part. Treat smoke-run failures as the to-do list for the next batch, not as a gate. When the batch built drawers, panes, composers or menus, add a `--click` state for each (see `gate-and-wrap-up.md`, "Interaction states"), with `--storage-state` behind a sign-in.

---

## Mode 2: baseline-ui

### B0: Functional baseline (App / Admin track only, no design skills)

Skip on the Public / Marketing track, or when the shells already exist.

1. Build the route tree and shells from `03-user-journey.md` when present (menu trees per role, shell, screen inventory, containers, transitions), otherwise from the specs: layouts per role, navigation, auth guards (middleware protecting the private shells, public routes open), and the five states per screen (Populated, Loading, Empty with its primary CTA, Inline Error, Permission-Restricted).
2. Wire real data through the project's existing layers. When `backend` ran (`docs/<slug>/05-api-contracts.md` exists), call its use cases through the composition root, never a database client from a page or component. Where a backend port does not exist yet, use typed mock view-models clearly labeled "Sample data" in the UI, shaped like the contract's output so `backend` S2 can swap them in.
3. Plain, unstyled-but-tidy Tailwind: system font stack, one neutral palette, no visual direction yet. That decision belongs to B1.
4. Gate: types, lint, and tests pass. Checkpoint.

### BM: Mockups (optional)

When intake turned mockups on, run `mockups.md` after B0 (or first, when B0 is skipped). B1 then starts from the picked direction in `docs/<slug>/mockups/DIRECTION.md`.

### B1: Design and build

| # | Call | What to get from it |
|---|---|---|
| 1 | `Skill(skill: "frontend-design")` | A named visual direction for this product and track: type pairing (self-hosted), palette (no purple/blue AI gradients), spacing scale, surface treatment, one signature detail. Write it to the ledger before coding. **After BM:** do not design a new direction; load `DIRECTION.md` and use `frontend-design` only to extend it to surfaces the mockup did not show. Changing its tokens, type or palette needs the user's yes. |
| 2 | (build) | Implement tokens in CSS variables, then the shells and routes in scope with the direction applied. After BM, every route in scope uses only the `DIRECTION.md` tokens and fonts. Follow "Component rules" above. |
| 3 | `Skill(skill: "baseline-ui")` | Spacing on the scale, one H1 per page, hierarchy, 44 px minimum targets, no orphan styles. |
| 4 | `Skill(skill: "webapp-testing")` | Smoke check (above). |

Marketing track: Persuade mode. Earn the first viewport: a visitor knows what it is, who it is for, and what to click within three seconds. App / Admin track: Operate mode. Scanability, density that fits the task, consistent components, familiar patterns.

### B2: Copy and craft

| # | Call | Track |
|---|---|---|
| 1 | `Skill(skill: "copywriting")` | both (App / Admin: labels, headings, empty states, onboarding copy) |
| 2 | `Skill(skill: "copy-editing")` | Marketing |
| 3 | `Skill(skill: "cro")` | Marketing |
| 4 | impeccable init check (above) | both |
| 5 | `Skill(skill: "impeccable", args: "document")` | both: records the B1 design system in DESIGN.md |
| 6 | `Skill(skill: "impeccable", args: "clarify <target>")` | both |
| 7 | `Skill(skill: "impeccable", args: "critique <target>")` | both |
| 8 | `Skill(skill: "impeccable", args: "polish <target>")` | both |
| 9 | `Skill(skill: "fixing-accessibility")` | both |
| 10 | `Skill(skill: "fixing-motion-performance")` | both |
| 11 | `Skill(skill: "fixing-metadata")` | Marketing |
| 12 | `Skill(skill: "web-design-guidelines")` | both |

### B3: Audit and gate

Run `gate-and-wrap-up.md` section "Final batch". After BM, add the direction check from `mockups.md`: no route uses a color, font or radius outside `DIRECTION.md`.

---

## Mode 3: redesign

**Before R1:** capture "before" screenshots of every target route (`viewport_audit.py --label before`; failures are expected and fine here). Write the overhaul scope to the ledger: routes, what survives (content, functions, routes, data contracts), and the target type (public/marketing or internal app/admin). The old look and the old layout are evidence and anti-reference; do not polish either. If a confirmed `03-user-journey.md` came from `ux-flow`, IA and routes do not survive by default: build its target menu trees, shell and containers, and add a redirect for every row of its "Current vs. target" table.

**A redesign changes structure, not only paint.** Recoloring, swapping fonts or restyling components on the old section order, grid and card stack is a reskin, and a reskin is not a finished R1 in the new world variant. Only the look-only variant allows it, and only when the user picked it at intake.

**Variant.** Intake fixed one of three variants; the ledger records it.

- **New world** (default): a new look **and** a new structure. The R1 to R3 tables below as written. Structure comes from a confirmed `03-user-journey.md` when one exists (recommended: run `ux-flow` first), otherwise from R1 step 0 (Recompose). Ledgers written before this rule that say `new world` mean this variant.
- **Structure only** (recommended after `ux-flow` when the look is fine): the current visual world stays. Requires a confirmed `03-user-journey.md`; without one, run `ux-flow` first. The differences are listed in "Structure-only variant" after R3.
- **Look only** (opt-in, never the default): new tokens, type, color and component styling on the current layout and section order. Only when the user says the structure is fine. The ledger records the user's words. Differences in "Look-only variant" after R3.

### RM: Mockups (optional, new world and look only)

When intake turned mockups on, run `mockups.md`. RM opens with row 0 below (Recompose and its approval gate, or the look-only record), renders the candidates on that structure, and ends with the user's pick in `docs/<slug>/mockups/DIRECTION.md`. R1 then starts at row 1 and marks row 0 "done in RM". Never in the structure-only variant.

### R1: Direction and build

| # | Call | Notes |
|---|---|---|
| 0 | Recompose (no skill) | **With a confirmed user journey:** list the journey's target layout per route (shell, section order, containers, the five states) and skip to row 1. **Without one:** for each route, write a structure table (current order of sections and containers, target order, what is merged, moved, demoted or dropped, and why, tied to the PRD or the users' main job) plus a low-fidelity ASCII wireframe of the target. Name what the old structure gets wrong. **Approval gate:** the user approves the target structure before any code. If the user says the structure is fine, stop and switch the ledger to the look-only variant. |
| 1 | `Skill(skill: "frontend-design")` | A replacement world, not a variation of the old one. Name what is being discarded and why. The direction is designed for the approved target structure, not the old page. **After RM:** the world is the picked `DIRECTION.md`; extend it to surfaces the mockup did not show, and change its tokens, type or palette only with the user's yes. |
| 2 | (build) | Build the approved structure and the new world together, route by route: reorder and regroup sections, replace containers and the component styling, and build every state the target defines. Keep behavior, API calls and data flow intact. Follow "Component rules" above. |
| 3 | `Skill(skill: "baseline-ui")` | |
| 4 | `Skill(skill: "webapp-testing")` | Smoke check, plus "after" screenshots at the desktop viewport. |
| 5 | Structure check (no skill) | Put before and after desktop screenshots side by side and compare them against the row 0 structure table. R1 is not done while any route still has its old section order and container stack, unless row 0 recorded that the route keeps it and why. Write the result in the ledger row. |

### R2: Copy and craft

| # | Call | Condition |
|---|---|---|
| 1 | `Skill(skill: "copywriting")` | always; ask before replacing factual copy or adding claims |
| 2 | `Skill(skill: "copy-editing")` | always |
| 3 | `Skill(skill: "cro")` | public/marketing targets only |
| 4 | impeccable init check | always |
| 5 | `Skill(skill: "impeccable", args: "document")` | always: replaces DESIGN.md with the new world |
| 6 | `Skill(skill: "impeccable", args: "critique <target>")` | always |
| 7 | `Skill(skill: "impeccable", args: "polish <target>")` | always |
| 8 | `Skill(skill: "fixing-accessibility")` | always |
| 9 | `Skill(skill: "fixing-motion-performance")` | always |
| 10 | `Skill(skill: "fixing-metadata")` | public/marketing targets only |
| 11 | `Skill(skill: "web-design-guidelines")` | always |

For internal app or admin screens, skip rows 3 and 10 and say so in the ledger.

### R3: Audit and gate

Run `gate-and-wrap-up.md` section "Final batch" with `--label after`, then put the before and after screenshots side by side in the report, at all three viewports. After RM, add the direction check from `mockups.md`. Repeat the R1 structure check: for each route, name the structural changes visible in the pair (section order, containers, navigation). A route that shows only a color or type change fails R3 in the new world and structure-only variants.

### Structure-only variant

Rebuild information architecture, navigation, containers and states from `03-user-journey.md`; keep tokens, type, color, surfaces and component styling as they are. New UI pieces (drawers, sticky action bars, empty and restricted states) are built from the existing components and tokens, never a new style.

| Batch | Change from the tables above |
|---|---|
| R1 | Skip row 1 (`frontend-design`). Build (row 2): menus and shells per the journey's menu trees, containers per its screen inventory, post-action transitions, all five states per screen, and a redirect for every row of its "Current vs. target" table. Run `baseline-ui` (row 3) for spacing and hierarchy only, no restyling. Smoke check (row 4) as usual. |
| R2 | Run `copywriting` for menu labels, headings, empty, error and restricted states (point edits elsewhere). Skip `impeccable document` (row 5): DESIGN.md does not change; if new components were added, append them to its component list only. Rows 6 to 11 run as written, with `impeccable polish` limited to the new and moved pieces. |
| R3 | As written, plus: every route in the journey is reachable from its role's menu, every old URL in the redirect table redirects, and each role sees no menu item it cannot use. |

Stop rule: a token, font or color change is out of scope in this variant. List it under "Open items" and offer a later `redesign` with a new world on the new structure.

Wrap-up ADR: the navigation taxonomy and shell from the journey, and "visual world retained" with the reason.

### Look-only variant

New tokens, type, color, surfaces and component styling; the current layout, section order, containers and navigation stay. Allowed only when the user chose it at intake, in their own words (recorded in the ledger).

| Batch | Change from the tables above |
|---|---|
| R1 | Row 0: record the current structure per route as "retained by user choice" and skip the approval gate. Row 5: check that the look changed on every route (tokens, type, surfaces, components), not the structure. |
| R2, R3 | As written. |

Stop rule: a change to section order, grid, containers or navigation is out of scope here. List it under "Open items" and offer `ux-flow`, then a new world redesign.

Wrap-up ADR: the new visual world, and "structure retained by user choice" with the user's reason.

---

## Mode 4: refine

**Before F1:** when a `docs/audit/*-audit.md` report exists, offer its findings marked "Fix with `refine`" as the scope. Capture "before" screenshots (`--label before`). Write the scope (routes and components) and the "do not touch" list to the ledger: layout grid, section order, navigation, component structure, copy meaning.

Stop rule: if a fix needs a layout or structural change, do not make it. List it under "Open items" and offer `redesign`. Exception: a missing state defined in a confirmed `03-user-journey.md` (Loading, Empty, Inline Error, Permission-Restricted) is added in F1, inside the existing layout.

### F1: Polish

| # | Call | Notes |
|---|---|---|
| 1 | impeccable init check | Runs first in this mode. |
| 2 | `Skill(skill: "impeccable", args: "polish <target>")` | Preserve identity. Follow with `audit`, `typeset`, or `layout` (spacing and rhythm only) when polish findings call for them. |
| 3 | `Skill(skill: "baseline-ui")` | |
| 4 | `Skill(skill: "copywriting")` | Point edits only: labels, microcopy, error and empty states. No rewrites. |

### F2: Fix and audit

| # | Call |
|---|---|
| 1 | `Skill(skill: "fixing-accessibility")` |
| 2 | `Skill(skill: "fixing-motion-performance")` |
| 3 | `Skill(skill: "web-design-guidelines")` |
| 4 | Final batch from `gate-and-wrap-up.md` (`webapp-testing` with `--label after`, `systematic-debugging`, `verification-before-completion`) |

Compare before and after for every route: anything that moved more than a few pixels in layout, outside spacing fixes, is a regression to explain or revert.
