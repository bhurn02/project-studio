# ADR-032: Mockups are an optional batch, not a new mode

**Moved:** 2026-12-08 17:54:05 from docs/memory/02-decisions.md, verbatim.
**Status:** accepted

| D-032 | Mockups are an optional batch (BM in `baseline-ui` after B0, RM in `redesign` new world and look only, opening with Recompose), not a new mode: same screen, same real content and structure for every candidate, rendered as self-contained offline HTML, audited with `viewport_audit.py`, picked at an approval gate, and locked in `docs/<slug>/mockups/DIRECTION.md` that B1 or R1 applies to every screen in scope | A new mode would cost description budget and duplicate the UI chains; a fixed frame makes the look the only variable, so the pick is fair. HTML over image comps keeps it offline and runnable without image generation; impeccable's own comp board stays available inside its own runs |
