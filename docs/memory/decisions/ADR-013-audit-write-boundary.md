# ADR-013: audit writes only the report, the ledger, and .audit/ screenshots

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-013 | `audit` has a hard write boundary: the report, the ledger and `.audit/` screenshots only; fixing companions run as checklists | A findings-only mode that edits "small things" stops being trustworthy; every fix goes through the mode the finding names |
