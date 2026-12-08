# ADR-026: Graphs are built with code-review-graph build and graphify update only

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-026 | `icm-setup` builds graphs with `code-review-graph build` and `graphify update .` only, never `graphify extract`, `graphify label` or `code-review-graph embed` | Owner's requirement: no AI for graphify. `graphify update` is AST extraction with hub-named communities and needs no key (checked in graphify 0.9.123) |
