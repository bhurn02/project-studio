# ADR-020: layer_check.py enforces a committed .layers.json

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-020 | `scripts/layer_check.py`, standard library only, reads a committed `.layers.json` per project; starters for Next.js, Laravel and .NET; a stack tool (dependency-cruiser, deptrac, NetArchTest) may replace it. CI proves it with a failing fixture in `docs/demo/layers/` | Keeps the boundary enforced after the session ends, on all three stacks, with no new dependency (same pattern as D-003) |
