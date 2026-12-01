# Gap: project-studio does not orchestrate across modes

**Recorded:** 2026-12-01 15:51:32
**Status:** open, for a separate fix session
**Found in:** a brownfield internal app (Laravel 7, PHP 7.2, SQL Server, Blade with local Tailwind), run through `baseline-ui`, then `ux-flow`, then `redesign` over two days.

## What happened

The owner ran three UI modes in a row. Each run was chosen correctly at its own intake, and each finished well. Meanwhile the project's largest deliverable sat untouched in the project's own backlog: offline field counting (service worker, IndexedDB catalog and scan queue, a client UUID per scan, and a batch sync endpoint that inserts each scan once). It existed only as a planning prompt, with no PRD, no mapping document and no code. The skill never named it.

When the owner asked "what's next", the agent answered from the ledger section alone: the next batch of the current mode (R3), plus backlog items that looked like UI work. The offline deliverable was left out of that list. The `backend` mode was never proposed, although the intake evidence for it was present (SQL in controllers) and the offline feature needs a server-side sync use case.

The owner's words: "why is the backend mode missing? also the offline mode which is the major deliverable as supposedly project-studio should orchestrate but wasted a lot of time in the frontend?"

## Root causes in the skill

1. **Intake proposes a mode from the request, not from the project.** `SKILL.md` "Intake & Mode Detection" step 2 maps evidence to a mode for the request at hand. Nothing reads `docs/memory/05-backlog.md` (or the project's equivalent) for unscheduled deliverables, priorities or planning prompts, so the biggest open item never reaches the person choosing.
2. **The ledger is per run, not per project.** `references/intake.md` (ledger format, "Ledger already has a run") tracks one mode's batches and parked runs. There is no project-level view: which deliverables exist, which modes each needs, which are done. "Resume" and "what's next" can only see the current run.
3. **Handoffs stay inside the UI chain.** `ux-flow` U2 offers `redesign`, `refine` or `baseline-ui`; R3 and B3 end with `/code-review` and wrap-up. No handoff asks "is a non-UI deliverable more urgent than the next UI batch?"
4. **`backend` evidence is dropped when project rules freeze the layer.** The intake trigger "SQL or database clients in controllers" fired in substance, but the project's rules protect that SQL unless a sprint scopes it. The skill has no step that says "backend Untangle fits here; it is blocked by rule X; the owner must scope it", so the option silently disappears instead of being offered with its precondition.
5. **No shape for a feature that spans backend and frontend.** `new-project` is whole-project, `backend` is server only, the UI modes are UI only. A feature such as offline sync needs PRD and mapping, then backend contracts and slices, then UI states, then one gate. Today that means three separate runs that nothing ties together.
6. **Planning prompts are not recognized as inputs.** The inspection checklist in `references/intake.md` looks for PRDs, specs, `PRODUCT.md`, `DESIGN.md` and journeys. A `prompt-draft.md`, or a backlog row that says "planning prompt only, PRD not written", is not a signal it reads.
7. **The final gate cannot be deferred to the end of the work.** In this project the `redesign` run had only R3 left (before and after audit, release gate). The sensible order is to run that audit once, last, after the next mode's work, because it re-audits everything anyway. "Park" in `intake.md` 4a assumes the parked run resumes batch by batch later; there is no "gate-only remainder runs as the closing audit before merge" state.

## Proposed fixes

| # | Change | Where |
|---|---|---|
| 1 | Add a **project scan** to intake step 1: read the backlog and sprint files, list unscheduled deliverables with their priority and stage (idea, planning prompt, PRD, partly built), and show the top three before proposing a mode. When a higher-priority deliverable needs a different mode than the request, say so in one line and let the owner choose. | `SKILL.md` intake steps 1 and 2; `references/intake.md` inspection checklist |
| 2 | Add a **project roadmap block** to the ledger (above the run sections): each deliverable, the modes it needs in order, and their status. Resume and "what's next" read this block first, then the current run. | `references/intake.md` ledger format; `references/gate-and-wrap-up.md` checkpoint and resume |
| 3 | At the end of every mode, the Finish report lists the next two roadmap items across all modes, not only the next batch of the same chain. | `SKILL.md` "Finish"; `references/gate-and-wrap-up.md` |
| 4 | When mode evidence fires but a project rule blocks the work (frozen layers, protected files), report it as "fits, blocked by <rule>, needs owner scope" instead of dropping it. | `SKILL.md` intake step 2; `references/backend.md` S0 |
| 5 | Add a **feature track** (or a `new-project`-style sequence scoped to one feature slug): feature PRD and data mapping, then `backend` S1 to S3 for its contracts and slices, then the UI states in `refine` or `baseline-ui`, then one combined gate. One ledger run, batches named per phase. | `SKILL.md` modes table; new `references/feature.md` or a section in `references/new-project.md` |
| 6 | Treat planning prompts and "PRD not written" backlog rows as intake evidence that points to a planning batch (N1 style) before any build mode. Check the prompt for collisions (ADR numbers already taken, output paths that would overwrite templates) and list them. | `references/intake.md` inspection checklist and mode evidence table |
| 7 | Add a **deferred gate** state: a run whose only open batch is its audit and gate can be parked as "closing audit"; it runs after the next mode finishes, covers every route touched since, and must pass before the branch merges. | `references/intake.md` 4a; `references/gate-and-wrap-up.md` final batch |

## Check after the fix

Replay this case on a fixture repo: a UI-complete app, a backlog with one high-priority unscheduled feature at "planning prompt only", SQL in controllers under a frozen-layer rule, and a `redesign` run with only R3 open. `/project-studio resume` should (a) show the feature as the top roadmap item, (b) offer the feature track with `backend` named and its rule precondition stated, and (c) offer to park R3 as the closing audit.
