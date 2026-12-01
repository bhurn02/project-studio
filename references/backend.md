# Mode 8: backend (domain, contracts, ports and adapters)

Read during the `backend` mode. The goal is a backend whose business rules survive a front-end redesign and a database change, and a project that explains its own structure years later. The shape is ports and adapters: rules in the middle, the UI calling in from one side, the database, auth, storage and email plugged in from the other through small interfaces the core owns.

The mode is opinionated about **making and recording** each structural decision. The decision itself comes from the project's documents and needs, not from a template. Every principle it applies is explained in one plain sentence when it is applied, so a reader with no backend background can follow it.

## 1. Tracks and batches

The intake fixes the track and records it in the ledger.

| Track | When | Batches |
|---|---|---|
| **New** | Docs exist and the backend does not, or it is being started fresh. Also adding an adapter to ports that already exist (section 10) | S1 Model and contracts · S2 Build (S2a, S2b ... per feature when large) · S3 Gate |
| **Untangle** | An existing backend with database calls, permission checks and business rules mixed into controllers, views or UI code | S0 Assess (read-only) · S1 Principles and target contracts · S2.1, S2.2 ... one slice per batch · S3 Gate |

S1 always ends at an **approval gate**. No code is written before the user approves the principles record and the contracts.

## 2. Intake questions

Ask with AskUserQuestion, at most four, recommended option first. State what the inspection already shows and ask for confirmation instead of asking from scratch.

1. **Track:** New or Untangle (inferred: no backend code, or SQL and database clients found in controllers, views or components).
2. **Stack** (inferred from `package.json`, `composer.json`, `*.csproj`). Record the language version too (for example PHP 7.2, .NET 6): the stack sections in section 5 respect it.
3. **What must be swappable** (multi-select): **database and auth (Recommended)**, file storage, email, payments, external APIs. Offer only what the PRD or code shows.
4. **Untangle only, scope for S0:** the areas or modules to assess, or the whole backend (Recommended for small apps).

Depth (Light or Full, section 4) is not an intake question. S1 proposes it with a reason.

Ledger additions for this mode: `Track`, `Depth` (after S1), `Swappable`, and for Untangle a slice table:

```markdown
| Slice | Risk | Status | Commit | Notes |
|---|---|---|---|---|
| <endpoint, job or feature> | Safe / Careful / Leave | pending / done / reverted / left | | |
```

## 3. The principles record

S1 writes a `## Backend principles` section into `docs/memory/03-rules.md` (asking first when the file has rules it would contradict, per non-negotiable rule 5). Each entry has four parts: the principle, one plain sentence, where it applies in this project, and how it is checked.

```markdown
## Backend principles

Recorded YYYY-MM-DD HH:mm:ss by project-studio `backend` (<track>, <depth>).

| # | Principle | In plain words | Where it applies here | Checked by |
|---|---|---|---|---|
| P1 | Dependency rule | Business rules never import the screens, the web framework or the database, so either can change without touching them | `<core folders>` | `layer_check.py` rule "core stays pure" |
| P2 | A port for every outside dependency | The database, login, file storage and email each sit behind a small interface our code owns | `<ports folder>`: <list of ports> | contract tests per port |
| P3 | Permissions in use cases | Who may do what is checked in our code, so it moves with us if the database changes. <Supabase: RLS stays on every table as a second lock> | every use case with a caller other than the system | use-case tests for the forbidden case |
| P4 | The UI never touches the database | Pages, Server Actions, controllers and endpoints call use cases; only adapters run queries | `<inbound folders>` | `layer_check.py` inbound rule |
| P5 | Validate at the boundary | Input is checked once, where it enters; inside, the code trusts its own types | inbound adapters and use-case input types | tests on invalid input |
| P6 | One composition root | Adapters are wired to ports in one file, so swapping one is a one-line change | `<composition file>` | code review |
| P7+ | <SOLID, DRY, KISS or YAGNI, only where it shapes a real choice here> | <one sentence with a concrete example from this project> | | |
```

ADRs go to `docs/memory/02-decisions.md`, one per real decision. Always at least:

- **Ports and adapters, at <depth>.** Context, decision, and the cost: the interfaces add code up front (a YAGNI cost) that buys a UI or database change without a rewrite. State the cost plainly.
- **Where permissions live** (P3), and on Supabase, why RLS stays as a second lock.
- **Which dependencies are behind ports** and which are deliberately not (for example "logging is not a port: it never changes").

Name SOLID, DRY, KISS and YAGNI only where they decide something. A principle with no example from this project does not go in the record.

## 4. Depth

S1 proposes one, with the evidence, and the user confirms it at the approval gate.

| Depth | Fits | Shape |
|---|---|---|
| **Light** | CRUD-shaped apps: records are created, listed, edited and deleted with few rules between them | Use cases plus ports. Plain data types. No aggregates, no domain events |
| **Full** | Apps with real business rules: states and transitions, approvals, calculations, totals that must stay consistent, invariants | Light plus entities, value objects, aggregates (one per consistency boundary), a glossary in the project's own words, domain errors |

Signals for Full in the PRD: status fields with allowed transitions, approval chains, money or quantity math, "must never" rules. When in doubt, propose Light: moving from Light to Full later is an additive change, and the reverse is not.

## 5. Shape by stack

The same parts on every stack: **domain** (Full only), **application** (use cases and the ports they need), **adapters** (database, auth, storage, email, one folder per technology), **inbound** (the UI side: Server Actions, controllers, endpoints), and one **composition root**. Companions own the detail; these are the defaults and the fallback when a companion is missing.

### Next.js + Supabase

```
src/core/domain/          entities, value objects (Full)
src/core/application/     use cases, one file per use case, and ports/ (TypeScript interfaces)
src/adapters/supabase/    port implementations using @supabase/ssr or supabase-js
src/adapters/memory/      in-memory fakes, used by tests and as the second contract-suite target
src/server/composition.ts wires adapters to ports, per request (the Supabase client is per request)
src/app/                  pages, Server Actions and Route Handlers: parse input, call a use case, map the result
```

- Server Actions and Route Handlers import from `@/server/composition`, never from `@supabase/*` or `src/adapters`.
- Auth is a port (`Auth.currentUser()`), implemented by the Supabase adapter. `src/middleware.ts` may use `@supabase/ssr` for session refresh only.
- RLS stays on every table (`supabase` and `supabase-postgres-best-practices` own the policies). The use case still checks permissions (P3).
- No Supabase-generated types in `src/core`. Adapters map rows to core types.

### PHP (Laravel, or plain PHP) + MSSQL

```
app/Domain/               entities, value objects (Full)
app/Application/UseCases/ one class per use case, with a run() or __invoke() method
app/Application/Ports/    PHP interfaces
app/Infrastructure/       adapters: SqlServer/ (PDO or the query builder, parameterized only), Mail/, Storage/
app/Providers/BackendServiceProvider.php  the composition root: $this->app->bind(Port::class, Adapter::class)
app/Http/Controllers/     validate (FormRequest), call the use case, return the view or JSON
```

- **Respect the project's PHP version.** On PHP 7.x: no typed properties, no constructor promotion, no `match`, no enums, no `readonly`, no nullsafe operator, no `fn()` before 7.4, no trailing commas in calls. Use docblock types and `array()` if the codebase does. `laravel-patterns` targets current Laravel: keep its structure advice, drop its newer syntax, and log the rejection in the ledger.
- Facades (`DB::`, `Auth::`, `Storage::`, `Mail::`, `request()`) are allowed only in `app/Infrastructure` and controllers, never in `app/Domain` or `app/Application`.
- Eloquent models are adapters. Use cases receive and return plain objects or arrays, not models.
- Stored procedures stay valid: the adapter calls them with bound parameters, and the port hides that they are procedures.
- Plain PHP without a framework: the same folders under `src/`, and the composition root is the front controller or a small `container.php`.

### .NET + MSSQL

```
src/<App>.Domain/          entities, value objects (Full); references nothing
src/<App>.Application/     use cases (handlers or services) and port interfaces; references Domain only
src/<App>.Infrastructure/  EF Core or Dapper adapters, mail, storage; references Application
src/<App>.Web/ or .Api/    controllers, Razor Pages or minimal API endpoints; Program.cs is the composition root
tests/<App>.Application.Tests, tests/<App>.Infrastructure.Tests
```

- Project references enforce the direction at compile time; `layer_check.py` also catches `using` lines that slip through.
- The `DbContext` lives in Infrastructure. Application never sees `IQueryable` or EF types.
- `dotnet-backend-patterns` owns DI, options, async and the Result pattern details.

### Other stacks

Map the same five parts onto the stack's folders, write a `.layers.json` with its import prefixes, and record the mapping in `01-architecture.md`.

## 6. S1: Model and contracts

**Load:** `domain-driven-design` (Full depth), `clean-architecture`, `api-and-interface-design`, `database-schema-designer`, `db-normalization` (when found).

1. **Read the inputs** (D-014), in targeted slices: PRD sections 3, 6 and 7 (roles, workflows, data and integrations), `docs/<slug>/03-user-journey.md`, `docs/memory/02-decisions.md`, the latest `docs/audit/` report, and for Untangle the S0 report. The code settles disagreements. Anything taken only from code is tagged `[inferred]`.
2. **Derive the use cases.** Each user action on a journey screen becomes a use case (`PlaceOrder`, `ApproveLeave`, `ListOpenCounts`). Each PRD workflow step that changes data is one too. Name them in the users' words from the PRD.
3. **Map the five states to outcomes.** Populated and Empty: the result (an empty list is a result, not an error). Inline Error: validation and domain errors with a code and a message the UI can show. Permission-Restricted: a forbidden error. Loading: nothing on the backend.
4. **Find the ports.** Every outside dependency a use case touches: one repository port per aggregate or table group, plus Auth, Storage, Mail, Clock, and each external API. Only the dependencies marked swappable at intake must be ports; the rest may be ports when it keeps use cases testable (a Clock port usually earns its place).
5. **Data model.** Tables or collections from the entities, normalized to 3NF unless an ADR says why not; foreign keys and filter columns indexed. Use `database-schema-designer` and `db-normalization`. The schema belongs to the adapter; the core sees types, not tables.
6. **Propose the depth** (section 4) with its evidence.
7. **Write** the files below, then present a summary: use-case count, ports, depth, principles. Then the **approval gate**: "Approve the principles and contracts before S2 builds them?" Changes go back into the files; nothing is built until the user approves.

`docs/<slug>/04-domain-model.md`:

```markdown
# <Product> domain model

**Recorded:** YYYY-MM-DD HH:mm:ss · **Depth:** Light | Full · **Sources:** PRD v<x>, 03-user-journey.md (<ts>), <audit report or none>

## Glossary
| Term | Meaning in this product | Not to be confused with |

## Entities and value objects   (Full depth)
| Name | Kind | Holds | Rules it enforces |

## Aggregates   (Full depth)
<one line per aggregate: root, members, the invariant it protects>

## Ports
| Port | Methods | Adapter(s) | Swappable because |

## Diagram
<Mermaid classDiagram or erDiagram>
```

`docs/<slug>/05-api-contracts.md`:

```markdown
# <Product> use-case contracts

**Recorded:** YYYY-MM-DD HH:mm:ss

## Error shape
One shape for every use case: `{ code, message, field? }`. Codes: VALIDATION, NOT_FOUND, FORBIDDEN, CONFLICT, <domain codes>.

## <UseCaseName>
- **Who may call it:** <roles>
- **Input:** <fields and types, with validation rules>
- **Output:** <fields and types>
- **Errors:** <codes and when>
- **Screen:** <journey screen and action> · **States:** Populated, Empty, Inline Error, Permission-Restricted -> <outcomes>
- **Ports used:** <list>
```

Write an OpenAPI file (`docs/<slug>/openapi.yaml`) only when the app exposes a public HTTP API to other clients. Server Actions and in-app controllers are covered by the contracts file.

## 7. S2: Build (New track)

**Load:** `hexagonal-architecture`, `tdd`, the stack companion (`laravel-patterns`, `dotnet-backend-patterns`, or `supabase` with `supabase-postgres-best-practices`).

Large projects split S2 by feature or aggregate (S2a, S2b ...), one per batch, each ending in a checkpoint. Per feature:

1. **Ports first**, from the contracts file, as interfaces in the application layer.
2. **Use cases, test first.** One test per contract outcome (result, empty, each error, forbidden), running against in-memory fakes of the ports.
3. **Contract suite per port.** One shared set of tests that describes what any implementation must do (save then load returns the same thing, a missing id is NOT_FOUND, a duplicate key is CONFLICT). It runs against the in-memory fake **and** against every real adapter. This suite is the proof that a database swap works: a new adapter is done when it passes the same suite.
4. **Adapters** at the edge, mapping rows to core types and database errors to the error shape. Parameterized queries only.
5. **Composition root:** wire the real adapters. Tests wire the fakes.
6. **Inbound wiring:** Server Actions, controllers or endpoints parse input, call the use case, map the result and the error shape to the response. When `baseline-ui` B0 already built screens on "Sample data" view-models, replace those mocks with use-case calls here and remove the labels.
7. **Layer rules:** write `.layers.json` with `python <project-studio-dir>/scripts/layer_check.py --init <nextjs|laravel|dotnet>`, edit the paths to the real folders, then run `layer_check.py` until it is clean. Commit `.layers.json`: it keeps the boundary enforced after this session.

Checkpoint per batch (section 11).

## 8. S0: Assess (Untangle track, read-only)

**Write boundary:** like `audit` (D-013). S0 writes only the report and the ledger. No source, config, test or doc edits. `refactor-safely` runs in its read-only modes (`suggest`, `dead_code`, impact radius, affected flows, large functions); never `apply_refactor_tool`.

**Load:** `explore-codebase`, `refactor-safely`, `clean-architecture` (scoring), `working-with-legacy-code`.

1. Follow the project's CLAUDE.md search protocol (code-review-graph, graphify), then read in targeted slices.
2. **Find the slices.** A slice is one endpoint, job, command or feature that a user would name ("commit a count", "approve leave"). List them from routes, controllers and jobs.
3. **Per slice, record the tangle:** SQL or a database client in a controller, view or component; business rules in a controller or view; permission checks only in the database or only in the UI; the same rule copied in several places (DRY); one function doing several jobs (SRP). Evidence is `file:line`.
4. **Per slice, measure:** blast radius (callers and affected flows from the graph), test coverage (tests that exercise it today), and change frequency (`git log --format= --name-only -- <files> | sort | uniq -c`, last 12 months).
5. **Check where tests would run.** Read the test config (`phpunit.xml` and `.env.testing`, `vitest` or `jest` setup, `appsettings.Test.json`, test fixtures). If a test run can reach a real or production database (for example `DB_CONNECTION` is not overridden for tests, so tests use `.env`), record it as a **blocker** at the top of the report: no slice may run tests until S1 settles a test database plan. Options for that plan: an in-memory or local SQLite connection for code that uses only portable SQL; a local or container test instance of the same database for stored procedures and vendor SQL; or pinning at the adapter seam with a fake connection that records the SQL and bound values and returns fixed rows.
6. **Check protected areas.** Read the project's `03-rules.md`, `CLAUDE.md` and sprint file for frozen or protected files, layers or SQL. A slice that would change one is rated **Leave (protected)** unless the owner scopes it explicitly; S1 then records that scope as an ADR and in the project's sprint file. A move that keeps the protected SQL text and bound parameters byte for byte (only relocated into an adapter) still counts as changing the file.
7. **Rate each slice:**
   - **Safe:** tests exist or a characterization test is easy to write (the slice can be driven from outside with fixed inputs), small blast radius.
   - **Careful:** characterization tests must be written first and need a seam, medium blast radius.
   - **Leave:** no way to pin current behavior with a test without changing it first, or a blast radius that reaches most of the app. Recorded as known debt.
8. **Order:** high change frequency and small blast radius first. Slices other slices depend on go before their dependents.
9. **Write** `docs/backend/<YYYY-MM-DD>-assessment.md`:

```markdown
# <Product> backend assessment

**Date:** YYYY-MM-DD HH:mm:ss · **Scope:** <areas> · **Stack:** <stack and version>

## Blockers
<Test database: where tests run today and whether they can reach a real database. Protected areas that cover slices. Or "none".>

## Summary
<Three to five plain sentences: where the tangles are, what they cost today, what untangling would change.>

| Rating | Slices |
|---|---|
| Safe | |
| Careful | |
| Leave | |
| Leave (protected) | |

## Suggested order
1. <slice> · <why first>

## Slices
### <slice name>
- **Tangle:** <what is mixed with what> (`file:line`, ...)
- **Blast radius:** <callers, flows> · **Tests today:** <list or none> · **Changes, last 12 months:** <n>
- **Rating:** Safe | Careful | Leave · <reason>
- **Target:** <use case(s) and ports it would become>
```

10. Present the summary and ask the user to **pick the slices** for this run (multi-select, the suggested order preselected as the recommendation). Record the picks in the ledger slice table. Then S1 runs for the picked slices only: the principles record, ADRs, contracts for those use cases, and, when S0 found a blocker, the test database plan (an ADR) and any protected-area scope the owner granted. The approval gate covers both.

## 9. S2.n: One slice per batch (Untangle track)

**Load:** `working-with-legacy-code`, `hexagonal-architecture` (its migration playbook), `tdd`, the stack companion.

0. **Test safety first.** Before the first test run of the slice, confirm the test run uses the database plan approved in S1 and cannot reach a real or production database (print the resolved test connection name and host, not credentials). If it can, stop the batch.
1. **Pin current behavior.** Write characterization tests that drive the slice from the outside (HTTP request or controller call) with fixed inputs and assert what it does today, including its current errors. Run them green on the untouched code. Behavior that looks like a bug is pinned as it is and recorded in the ledger; fixing it is a separate, named change.
2. **No pin, no move.** If no characterization test can be written without first changing the code, re-rate the slice **Leave**, record why in the ledger and as known debt in `docs/memory/05-backlog.md`, and go to the next slice.
3. **Move.** Add the ports and the use case from the S1 contracts. Move the rules and queries out of the controller into the use case and an adapter. The controller now delegates to the use case. Keep the old route, URL and response shape.
4. **Rerun** the characterization tests and the existing suite. Add use-case tests against fakes and the port's contract suite.
5. **Stop on any failure.** Use `systematic-debugging` to find the cause. If the slice cannot be made green with behavior unchanged, revert the slice (`git revert` of its commit, or discard the uncommitted changes), mark it `reverted` in the slice table with the cause, and ask the user whether to retry or leave it.
6. **Ratchet the layer rules.** Add the slice's controller or endpoint file to the inbound rule's `paths` in `.layers.json` (create the file with `--init` on the first slice, core rule only). `layer_check.py` must be clean. Not-yet-migrated controllers stay out of the rule, so the gate never fails on code nobody touched yet.
7. **Edit boundary:** only the slice's files, its new port and use-case files, its tests, the composition root and `.layers.json`. Anything else that needs changing becomes a new slice or a backlog item. Protected files are touched only within the scope the owner granted in S1, and the moved SQL keeps its text and bound parameters unless that scope says otherwise.

The mode never quotes a success rate. Success is behavioral: the characterization tests pass before and after the move.

## 10. Adding an adapter (database or provider swap)

For a project whose ports already exist (built by this mode or equivalent), the New track runs short: S1 confirms the port contracts and records the swap as an ADR (why, and what does not move: for example the data itself, which is a separate migration task). S2 builds only the new adapter and runs the existing contract suite against it. The swap is done when the suite passes and the composition root points at the new adapter. Permissions checked in use cases (P3) need no change; database-side protections are rebuilt in the new database as its own second lock (for example SQL Server row-level security, or none).

## 11. S3: Gate, checkpoints and hand-off

**Every batch checkpoint** follows `gate-and-wrap-up.md`: rules scan, ledger row, commit by name, ask before pushing, then the `/clear` and resume line. S0 and S1 commit only their documents and the ledger.

**S3 (final batch)**, both tracks, all with real output shown:

1. The stack's release gate from `gate-and-wrap-up.md` (types, lint, tests, build).
2. `python <project-studio-dir>/scripts/layer_check.py` prints `layer check: clean`. A project that already enforces layers with a stack tool (dependency-cruiser, deptrac, NetArchTest, project references) may run that instead; record which in the ledger.
3. Every port's contract suite passes against every adapter, including the in-memory fake.
4. Untangle: every picked slice is `done`, `reverted` or `left`, with the characterization tests still green for the `done` ones.
5. Offer `/code-review` on the branch diff and `/security-review` (permissions moved into use cases are worth a second look). Apply confirmed findings, re-run the gate.
6. `verification-before-completion`, then wrap-up: the ADRs, `01-architecture.md` (the five parts and their folders, the composition root, `.layers.json`, links to `04-domain-model.md`, `05-api-contracts.md` and the assessment), and `05-backlog.md` (slices left, Leave-rated debt).

**Hand-off:** offer `baseline-ui` when screens are not built yet (B0 wires them to the use cases), `docs` to document the new structure, or another Untangle run for the next slices in the suggested order.
