# ADR-20261227: UI modes follow five component rules, not full SOLID

**Date:** 2026-12-27 21:22:19
**Status:** accepted

- **Context:** `backend` records structural principles for the server side. The UI chains had no rule for component structure, and the "no database client in a component" rule applied only in B0 after `backend` ran.
- **Decision:** `references/ui-chains.md` gets a "Component rules" section: one job, no database access, pass only what is needed, reuse before creating, compose before adding options. They apply in `baseline-ui` (B0, B1) and `redesign` (R1). Look only restyles without splitting or merging. `refine` logs violations and changes nothing. `audit` reports them under "UI and visual rules".
- **Rejected:** Full SOLID on screens, because substitution and open/closed rarely pay off in layout code. A line-count limit for splitting components. Applying the rules in `refine`, which promises not to change structure.
- **Consequences:** B1 and R1 build steps point to the section. No real run with the rules yet.
