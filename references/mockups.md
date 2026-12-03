# Mockups: pick the look before the build (BM, RM)

An optional batch in `baseline-ui` (BM) and `redesign` (RM, new world and look-only variants). It renders two to four candidate visual directions on the same screen with the same content, the user picks one, and the pick becomes the direction applied to every screen in scope. It never runs in the structure-only variant, `refine`, `ux-flow`, `audit` or `docs`, since none of them choose a look.

Intake turns it on or off and fixes the candidate count (default 3); the ledger records `Mockups: on (BM | RM, <n> candidates)` or `off`. With mockups off, B1 and R1 run as written in `ui-chains.md` and `frontend-design` picks the direction alone.

## Where it sits

| Mode | Order |
|---|---|
| `baseline-ui` | B0 (App / Admin, when it runs) → **BM** → B1 → B2 → B3. BM uses B0's shells as the mockup structure when they exist. |
| `redesign`, new world | **RM** → R1 (from row 1) → R2 → R3. RM opens with R1 row 0 (Recompose and its approval gate), so the mockups show the approved target structure. R1 then starts at row 1 and marks row 0 "done in RM". |
| `redesign`, look only | **RM** → R1 → R2 → R3. RM opens with R1 row 0 as the look-only variant defines it (current structure recorded as retained), and the mockups show the current structure in each new look. |

## Who proposes the candidates

| Slot | Source | Rule |
|---|---|---|
| A, B | `frontend-design` | Two directions that differ on at least two axes: type character, palette temperature and contrast, density, surface treatment. Not two shades of one idea. |
| C | `ui-ux-pro-max` | One candidate from its design-system search: `search.py "<product type> <industry> <2 to 3 keywords>" --design-system --tokens css`, with the query built from the PRD. Print only: never `--persist`, so no `design-system/` folder lands in the project. Labeled "catalog preset" on the board. |
| D (only when intake asked for 4) | `frontend-design` | A third direction on axes A and B did not take. |

`ui-ux-pro-max` is used here and nowhere else (D-031): it proposes one candidate, it never fills a build chain, and it never becomes the direction unless the user picks its card.

- **Binding constraints hold for every candidate.** An existing brand, logo, required fonts or colors from intake appear in all of them; candidates then differ on the remaining axes. When the constraints leave fewer than two free axes, say so and offer to turn mockups off.
- **Guardrails screen every candidate before it is rendered.** A banned gradient, a purple, violet, indigo or blue AI gradient, a hosted font stylesheet, or an em or en dash in its output is replaced (nearest self-hosted face, a solid surface, a colon) and logged under "Rejected suggestions" with the slot and source. The card shows the screened version only.
- **Missing companions:** without `ui-ux-pro-max`, slot C comes from `frontend-design` as a third distinct direction (`fallback: ui-ux-pro-max`). Without `frontend-design`, every slot uses its inline fallback in `SKILL.md`, still distinct on two axes.

Each direction is written down before rendering, in the ledger and on its card: a name, one line on why it fits the PRD's users, the type pairing (self-hosted), palette tokens with hex values, spacing scale, radius, surface treatment, motion character, and one signature detail.

## The frame (the same for every candidate)

The navigation shell (header, menus, view switch) is always part of the frame, so each candidate shows how the whole app is held together, not one panel.


1. **One screen by default, up to three when intake names them** (for example the navigation shell, the main view with its detail pane open, and a second view). Every candidate renders the same set. App / Admin default: the main role's most used screen from `03-user-journey.md` (or its busiest route in scope). Public / Marketing: the landing page's first viewport and the start of the section below it. Redesign: the route in scope with the most sections.
2. **Its structure:** the journey's wireframe for that screen, the approved Recompose table (RM, new world), the current layout (RM, look only) or B0's shell. Never a structure invented for the mockup.
3. **Real content** from the PRD, specs, seeds or the running app. No invented prices, metrics, customers or claims ("Truth in claims" in `ui-chains.md`). The mockups folder is committed, so records about real people or clients (tickets, customers, staff, amounts) are never copied in: use sample rows shaped like them, labeled "Sample data". Product copy, labels and navigation stay real.
4. **A kit strip** under the screen, so the pick carries across the app: primary and secondary buttons, a labeled input with an inline error, one table row or card, a status badge, and the screen's Empty state.

Fairness: equal fidelity for every card. If one candidate gets a detail (an icon set, a chart, a hover state), all get it.

## Steps

1. **Directions.** Invoke `Skill(skill: "frontend-design")` for slots A, B (and D), then run `ui-ux-pro-max` for slot C. Screen each against the guardrails, then write the direction notes to the ledger.
2. **Fonts.** Install each face from `@fontsource/*` (or the stack's local font route) and copy the `.woff2` files it needs into `docs/<slug>/mockups/fonts/`. A face that cannot be installed locally renders in the nearest system stack, and its card says `font not loaded: <name>`. No hosted font links, ever.
3. **Render.** One self-contained file per candidate, `docs/<slug>/mockups/<slot>-<direction-slug>.html`: inline `<style>` with the tokens as CSS variables, `@font-face` pointing at `fonts/`, no scripts, no requests to other hosts. Then `docs/<slug>/mockups/index.html`, the board: each candidate's desktop screenshot side by side with its name, source skill, fonts, palette chips and the one-line rationale. Board copy names the source plainly ("frontend-design", "ui-ux-pro-max catalog preset").
   - **Switcher on every candidate page.** Each candidate file opens with a switcher bar, `<nav class="mockup-switcher" aria-label="Mockups">`, above the frame: a link back to the board, one link per candidate (`A: <name>`, `B: <name>`, ...) with `aria-current="page"` on the one being viewed, and Previous and Next links that wrap around. It is plain links, no script, kept sticky at the top so it stays in reach while scrolling, and styled as neutral board chrome, not in the candidate's look. The user can then compare candidates without going back to the board. A mix (slot M) or a fresh round adds its links to every page's switcher and to the board.
4. **Check and capture.** Serve the folder and audit every candidate at three viewports:

   ```bash
   python -m http.server 8765 --directory docs/<slug>/mockups    # background
   python <project-studio-dir>/scripts/viewport_audit.py --base http://localhost:8765 \
     --route /a-<slug>.html --route /b-<slug>.html --route /c-<slug>.html --label mockups \n     --ignore .mockup-switcher
   python <project-studio-dir>/scripts/rules_scan.py docs/<slug>/mockups
   ```

   Fix every failure in the mockups before the user sees them. Screenshots land in `.audit/project-studio/mockups/`; copy the desktop first-view of each into `docs/<slug>/mockups/shots/` for the board.
5. **Present (open the board for the user).** Screenshots that Claude reads with the Read tool are not shown to the user, so a path in the reply is not a presentation. Open the board in the user's default browser, from the project root:

   ```bash
   python -c "import pathlib, webbrowser; webbrowser.open(pathlib.Path('docs/<slug>/mockups/index.html').resolve().as_uri())"
   ```

   The board is self-contained, so no server is needed. Also give the board as a clickable link (the absolute path and its `file:///` URI) in case the browser did not open, and say what each card shows in one line. If the browser cannot be opened (a remote or headless session), say so and give the link only.
6. **Pick (approval gate).** Ask only after the board is open. Ask with AskUserQuestion, with the board link in the question text, and add one option "Still reviewing" (description: "Keep the board open; ask me again when I say I'm ready"). When the user picks it, stop and wait for their next message instead of asking again. The other options: one per candidate (label `A: <name>`, description: source, type pairing, palette in words), plus "Other" for a mix or a rejection. Mark one as recommended only with a reason tied to the PRD's users, and keep the slots in A, B, C order whatever their source.
   - **Mix** ("A's type with C's palette"): render it as slot M on the same frame, re-run step 4 on it, reopen the board (step 5), and ask again. At most two mix rounds, then ask for a pick among what exists.
   - **None fits:** one fresh round of new candidates, built from what the user disliked (recorded in their words). After that, ask for the closest one and refine it in B1 or R1.
7. **Lock the direction.** Write `docs/<slug>/mockups/DIRECTION.md`, the direction contract: name, source, the user's reason in their words, every token with its value, the fonts and their files, spacing scale, radius, surfaces, motion character, signature detail, the chosen mockup path, and the rejected candidates with the user's reason for each. Unchosen mockups stay in the folder as history; they carry no approval. Ledger: `Direction: <slot> <name> (<source>), picked <ts>`. Add an ADR candidate for wrap-up.
8. **Checkpoint** per `gate-and-wrap-up.md`: rules scan, ledger, commit the mockups folder (fonts included), then "Batch BM (or RM) is committed. Run `/clear`, then `/project-studio resume` to start Batch B1 (or R1)."

## How the later batches use the pick

- **B1 or R1, row 1 (`frontend-design`):** do not design a new direction. Load `DIRECTION.md` as the direction and use `frontend-design` only to extend it to surfaces the mockup did not show (charts, dialogs, navigation states). A change to its tokens, type pairing or palette needs the user's yes, recorded in the ledger.
- **Build (row 2):** tokens from `DIRECTION.md` go into the project's token file first, then every route in scope is built on them. This is the "applied overall" step: no route keeps old or ad hoc colors, fonts or radii.
- **B2 or R2:** `impeccable document` writes `DESIGN.md` from the build as usual and cites `DIRECTION.md` as its origin. `impeccable critique` also compares the build against the chosen mockup.
- **B3 or R3, direction check:** every route in scope uses only the `DIRECTION.md` tokens and fonts; list any stray value as a failure to fix before the gate closes.
- **Wrap-up ADR:** the picked direction, its source skill, the user's reason, and the candidates it beat.
