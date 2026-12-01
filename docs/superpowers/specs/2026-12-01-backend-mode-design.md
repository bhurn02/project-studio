# Design: `backend` mode (Mode 8)

**Recorded:** 2026-12-01 10:15:58
**Status:** Built 2026-12-01 at the owner's request to complete it without further questions (the builder check was skipped). Section 15 lists the calls the owner has not reviewed yet.
**Roadmap item:** `docs/memory/05-backlog.md`, row `backend` mode

## 1. Intent and why

project-studio's audience started as developers and, since `new-project`, includes people with no coding background. The owner is a senior solo developer. With no reviewer, backend choices fall back to habit, and habits change as skills grow. A project written 1 to 5 years ago follows patterns the owner no longer uses and gives no record of why it is shaped the way it is.

The mode exists to:

1. **Prevent spaghetti code.** Business rules, data access, permissions and UI stay in separate, named places.
2. **Survive a front-end change.** Redesigning or replacing the UI does not touch business rules.
3. **Survive a database change.** Moving, for example, from Supabase to MSSQL means writing a new adapter, not recoding the app.
4. **Make the project explain itself later.** The principles a project follows, where they apply and why, are written down in plain words, so the owner (or anyone) reading it years later sees deliberate choices instead of past habits.

The core shape is ports and adapters (hexagonal, clean architecture): rules in the middle know nothing about screens or SQL; the UI calls in from one side; the database, auth, file storage and email plug in from the other through small interfaces ("ports").

## 2. Goals

- One mode, `backend`, with two tracks fixed at intake: **New** and **Untangle**.
- A written **principles record** per project in `docs/memory/03-rules.md` and ADRs in `docs/memory/02-decisions.md`: each principle named, explained in one plain sentence, tied to where it applies in this project, and tied to how it is checked.
- Domain model and API contracts **derived from what earlier modes wrote** (PRD, `03-user-journey.md`, ADRs, latest audit report), with the code settling disagreements (D-014).
- Business rules that do not import UI, framework request objects or database clients.
- A **contract test suite per port**, run against every adapter, which is the proof that a database swap works.
- For existing projects, change **one slice at a time**, each slice pinned by tests before it moves and revertible with one commit.
- Reuse public skills as companions, each with an inline fallback (D-002). No private skills in the chain (D-012).
- Works for non-developers: every principle is explained in a sentence at the moment it is applied.

## 3. Non-goals

- Moving data between databases. A database swap here means the code side (a new adapter that passes the contract suite). Data migration is a separate task.
- Choosing a database, cloud or hosting for the user.
- Microservices, message buses, CQRS or event sourcing as defaults.
- Rewriting a whole existing project in one pass.
- Mandating an ORM, or a new framework on an existing project.
- UI work of any kind (the UI modes own that).

## 4. Anti-goals (failure even if it works)

- Architecture for its own sake: five layers and aggregates around a three-table CRUD app.
- Breaking working behavior in an existing project.
- Jargon a non-developer cannot follow, or principles stated with no reason.
- Edits outside the slices the user picked.
- Removing the database's own protections (for example turning off Supabase RLS) in the name of portability.

## 5. Constraints

- All rules in `SKILL.md` "Non-negotiable rules" apply (no em or en dashes, timestamps from the shell, never overwrite silently, guardrails beat later skills).
- `SKILL.md` description stays under 1,024 characters. It is at 882 now; the new clause and any change to the closing "Use to ..." sentence must fit in the 141 left.
- Context-budget rule: one batch at a time, load only the companions and reference the batch names.
- Stacks: the three intake stacks (Next.js + Supabase, PHP/Laravel + MSSQL, .NET + MSSQL) plus "other". Older framework versions keep their own syntax limits (for example PHP 7); the stack guidance must not push newer-language syntax onto them.
- Public repo: no owner project names, employer or private paths in any tracked file.
- Write boundary in S0: the assessment writes only its report, the ledger and the principles draft in the ledger, like `audit` (D-013).

## 6. Approaches considered

| | Approach | Trade-off |
|---|---|---|
| **A (picked)** | One `backend` mode, two tracks (New, Untangle) fixed at intake, like `redesign`'s two variants | One description clause (about 90 of 141 characters) and one reference file. Both goals share one principles set, one chain and one gate |
| B | Two modes, `backend` (new) and `untangle` (existing) | Clearer names, but two clauses do not fit the budget comfortably, and principles, chain and gate would be duplicated |
| C | Spread across modes: a backend batch in `new-project`, a backend area in `audit`, only untangling as a new mode | Most reuse, but a project that started outside project-studio has no clear entry, and it touches the most files |

The owner picked **A** on 2026-12-01. Two small hooks from C are kept as hand-offs (section 11).

Also decided in the conversation: opinionated about **asking for and recording** a decision; the decision itself comes from the project's documents and needs. Reuse public skills where they fit, including ones not installed on the owner's machine.

## 7. Principles the mode applies (decided)

Defaults, written into the project's principles record in S1 and confirmed by the user:

1. **Dependency rule.** Business rules (domain and use cases) import nothing from the UI, the framework's request and response types, or any database or vendor SDK.
2. **A port for every outside dependency.** Database, auth, file storage, email, payment and external APIs each sit behind a small interface owned by the core.
3. **Permissions are checked in the app's use cases.** On Supabase, RLS stays on as a second lock, never the only one. Reason: rules stored only in Postgres are lost in a database move.
4. **The UI never imports a database client.** Server Actions, controllers and route handlers call use cases.
5. **Validate at the boundary.** Input is checked where it enters; the core trusts its own types.
6. **One composition root.** Wiring of adapters to ports happens in one place per app.
7. **SOLID, DRY, KISS, YAGNI** are named where they actually shape a choice, each with one example from this project, not as a lecture.
8. **YAGNI vs portability is recorded, not hidden.** The extra interfaces cost code up front; the ADR states that cost and why it is accepted.

**Depth scales with the project.** S1 proposes one of two depths with a reason, and the user confirms:
- **Light:** use cases plus ports for each outside dependency. No aggregates or domain events. For CRUD-shaped apps.
- **Full:** adds entities, value objects, aggregates and a ubiquitous-language glossary. For apps with real business rules (states, approvals, calculations, invariants).

## 8. Track: New

For a project with docs and no backend yet, or a backend that is being started fresh. Also the entry for **adding an adapter** to a project that already has ports (for example a database swap): intake confirms the ports exist, S1 shrinks to confirming the contract, S2 builds only the new adapter.

| Batch | Goal | Companions |
|---|---|---|
| S1 Model and contracts | Read the PRD, journey, ADRs and audit report. Write the domain model, the use-case contracts, the principles record and the ADRs. **Approval gate** before S2 | `domain-driven-design`, `clean-architecture`, `api-and-interface-design`, `database-schema-designer`, `db-normalization` (optional) |
| S2 Build | Ports, use cases, in-memory fakes, the chosen adapter(s), the contract suite, the composition root, inbound wiring (Server Actions, controllers, endpoints). Test first. Large projects split S2 per feature or bounded context (S2a, S2b ...), one per batch | `hexagonal-architecture`, `tdd`, stack companion (section 10), `supabase` and `supabase-postgres-best-practices` on Supabase |
| S3 Gate | Release gate plus the layer check and the contract suite against every adapter. Offer `/code-review` and `/security-review` | `review-changes`, `systematic-debugging`, `verification-before-completion` |

**How S1 derives from earlier modes:**
- PRD sections 3, 6 and 7 (roles, workflows, data) give the entities, use cases and outside dependencies.
- Each user action on a journey screen becomes a use case.
- The journey's five states map to contract outcomes: Populated and Empty to results, Inline Error to validation and domain errors, Permission-Restricted to a forbidden error, Loading to nothing on the backend.
- ADRs give fixed choices (stack, auth provider). The audit report gives known problems.
- Anything the code contradicts is corrected, and anything taken only from code is tagged `[inferred]`, as in `ux-flow`.

**S1 outputs:**
- `docs/<slug>/04-domain-model.md`: glossary, entities and value objects (Full depth), a Mermaid diagram, and the list of ports.
- `docs/<slug>/05-api-contracts.md`: one entry per use case (input, output, errors, who may call it), plus an OpenAPI file only when the app exposes a public HTTP API.
- A "Backend principles" section in `docs/memory/03-rules.md` and ADRs in `docs/memory/02-decisions.md`.

## 9. Track: Untangle

For an existing backend where database calls, permission checks and business rules are mixed into controllers, views or UI code.

| Batch | Goal | Companions |
|---|---|---|
| S0 Assess (read-only) | Map where the tangles are and score each slice. Writes only the assessment report and the ledger (write boundary as in `audit`, D-013). The user picks the slices | `explore-codebase`, `refactor-safely` (impact radius, affected flows, large functions, dead code; no edits), `clean-architecture` (scoring), `working-with-legacy-code` |
| S1 Principles and target contracts | The principles record and ADRs, plus contracts for the picked slices only. **Approval gate** | as New S1 |
| S2.n One slice per batch | Pin current behavior with characterization tests; add the port and use case; make the old controller delegate to it; rerun the tests; commit. Stop on any failure | `working-with-legacy-code`, `hexagonal-architecture` (migration playbook), `tdd`, stack companion |
| S3 Gate | As New S3 | as New S3 |

**S0 report** at `docs/backend/<YYYY-MM-DD>-assessment.md`. For each slice (an endpoint, job or feature):
- what is tangled, with file and line evidence
- blast radius from the graph
- current test coverage
- a risk rating: **Safe** (tests exist or are easy to write, small blast radius), **Careful** (tests must be written first, medium radius), **Leave** (cannot be pinned by tests, or radius too large)
- a recommended order: high change frequency and small blast radius first

**Slice rules:**
- No characterization test, no move. A slice that cannot be pinned is re-rated **Leave** and recorded as known debt in `05-backlog.md`.
- A failing test after the move means the slice commit is reverted, the cause is recorded in the ledger, and the user decides whether to retry or leave it.
- No edits outside the picked slice, apart from the composition root and the new port files.
- The success measure is behavioral: the characterization tests pass before and after the move. The mode never quotes a success percentage.

## 10. Companion chain

Public companions found on skills.sh on 2026-12-01 (all MIT, updated in the last week). Each gets a line in `SKILL.md` "Missing companion skills" with an inline fallback.

| Companion | Source | Used in | Fallback when missing |
|---|---|---|---|
| `hexagonal-architecture` | affaan-m/ecc | S2, Untangle S2.n | Section "Shape" of `references/backend.md`: ports owned by the core, adapters at the edge, one composition root, contract tests per port |
| `clean-architecture` | wondelai/skills | S1, S0 scoring | Apply the dependency rule and score each slice by hand with the S0 rubric in `backend.md` |
| `domain-driven-design` | wondelai/skills | S1 (Full depth) | Glossary, entities vs value objects, one aggregate per consistency boundary |
| `api-and-interface-design` | addyosmani/agent-skills | S1 | Contract first, one error shape, validate at the boundary, prefer adding over changing |
| `working-with-legacy-code` | wondelai/skills | S0, S2.n | Characterization test first, find the seam, break one dependency at a time |
| `tdd` | mattpocock/skills | S2 | Red, green, refactor per use case; tests at the port seam |
| `laravel-patterns` | affaan-m/ecc | S2 on Laravel | Stack section in `backend.md`; respect the project's PHP version |
| `dotnet-backend-patterns` | wshobson/agents | S2 on .NET | Stack section in `backend.md` |
| `database-schema-designer`, `db-normalization` | softaworks/agent-toolkit (4.5K installs); `db-normalization` has no well-used public source (81 installs), so it is listed without an install line | S1 | Normalize to 3NF unless an ADR records why not; index foreign keys and filter columns |
| `supabase`, `supabase-postgres-best-practices` | Supabase | S2 on Supabase | Keep RLS on every table; no service-role key in client code |
| `explore-codebase`, `refactor-safely`, `review-changes` | code-review-graph (already installed by N4) | S0, S3 | `graphify query` and targeted reads |
| `systematic-debugging`, `verification-before-completion`, `/code-review`, `/security-review` | existing | S3 | existing fallbacks |

No reputable public skill covers SQL Server, older Laravel or Next.js Server Actions well. `backend.md` carries short stack sections for those.

## 11. Hand-offs with other modes

- **Intake:** a mode-evidence row for `backend` (the user asks for domain, API or database work; or the inspection finds SQL or database clients in controllers, views or UI components), plus the intake questions (section 12).
- **`audit`:** a fifth area, "Backend structure" (static only: database clients imported by UI code, SQL in controllers or views, permissions only in the database, use cases with no tests). Its findings name `backend` (Untangle) as the fixing mode.
- **`new-project`:** N5 offers `backend` (New) before `baseline-ui` when the PRD has workflows or data beyond static content, so the UI is built on real ports instead of "Sample data" mocks.
- **`baseline-ui` B0:** when `05-api-contracts.md` exists, wire screens to its use cases; the "Sample data" view-models stay the fallback when it does not.
- **`docs`:** reads `04-domain-model.md` and `05-api-contracts.md` as inputs, like the other mode outputs.

## 12. Intake questions (at most four per round, recommended option first)

1. Track: **New** or **Untangle** (inferred from the inspection and stated for confirmation).
2. Stack confirmation (inferred).
3. Which outside dependencies must be swappable: **database and auth (Recommended)**, plus file storage, email, payments, external APIs as found in the code or PRD.
4. Untangle only: which areas are in scope for S0, or the whole backend.

Depth (Light or Full) is not an intake question. S1 proposes it with a reason.

## 13. Files the build touches

- New: `references/backend.md` (track batches, S0 rubric and report template, principles record template, contract template, stack sections, fallbacks).
- New (my call, see section 15): `scripts/layer_check.py`.
- `SKILL.md`: description clause, mode line, Scope, Bundled files, Mode 8 section, companions list, fallback rows, Finish report lines.
- `references/intake.md`: evidence row, question script, ledger fields (track, depth, slice table).
- `references/audit.md`: the Backend structure area and report subsection.
- `references/new-project.md`: N5 hand-off line.
- `references/ui-chains.md`: B0 line about `05-api-contracts.md`.
- `references/scaffold-templates.md`: the Next.js + Supabase rule line (section 15).
- `references/gate-and-wrap-up.md`: `backend` S3 in the final-batch list, plus the layer check and contract suite.
- `README.md`: modes list, flow diagram, companion table, roadmap row.
- `docs/memory/`: sprint, decisions (new D-0xx entries), architecture, backlog.

## 14. Verification before release

- `python scripts/rules_scan.py --self` prints `rules scan: clean`.
- CI green on Ubuntu and Windows.
- One real run of each track on a small sample app (New on a fresh Next.js + Supabase app; Untangle on a small app with SQL in its controllers). Same release rule as `audit` and `docs`: no release until each has had a real run.
- The contract suite in the New run passes against two adapters (the real one and an in-memory one) to show the swap proof works.

## 15. Calls made by Claude (owner to check)

- Batch letter **S** (free; N, U, B, M, R, F, A, D are taken). Mode number 8.
- Output paths `docs/<slug>/04-domain-model.md`, `docs/<slug>/05-api-contracts.md`, `docs/backend/<date>-assessment.md`.
- Light vs Full depth, proposed in S1 rather than asked at intake.
- `scripts/layer_check.py`: a standard-library Python check (same pattern as D-003) that fails when files in the core folders import UI, framework or database packages listed per stack. It works on all three stacks without new dependencies, and keeps "no spaghetti" enforced after the session ends. If a project already uses a stack tool for this (dependency-cruiser, deptrac, NetArchTest), the gate runs that instead.
- Scaffold template change: the Next.js + Supabase rule becomes "Server Actions and Route Handlers call use cases; permission checks live in use cases; RLS stays on every table as a second lock; UI code never imports the Supabase client." This changes the default for every new project, not only ones that run `backend`.

## 16. Left to the builder

- Exact wording of the `SKILL.md` clause, within the character budget.
- Exact S0 scoring rubric wording and the stack sections' examples.
- The default import lists per stack for `layer_check.py`.
- Whether Untangle S2.n batches are numbered S2.1, S2.2 or named after the slice in the ledger.
