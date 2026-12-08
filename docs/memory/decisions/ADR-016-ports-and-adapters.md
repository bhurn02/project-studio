# ADR-016: backend shape is ports and adapters

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-016 | `backend` shape is ports and adapters: business rules import nothing from the UI, framework or database; permissions are checked in use cases, with Supabase RLS kept as a second lock | The owner's goals: no spaghetti, survive a front-end redesign, and survive a database change (for example Supabase to MSSQL) without recoding |
