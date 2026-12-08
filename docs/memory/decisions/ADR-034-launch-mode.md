# ADR-034: launch is Mode 10, with two target types and draft-only promotion

**Date:** 2026-12-08 18:01:00
**Status:** accepted

- **Context:** The skill stopped at documentation. Mode 6 is already `audit`, so a new release mode cannot take that number. The description was 1019 of 1023 characters, which left no room for another clause (source: `docs/memory/05-backlog.md` before this change).
- **Decision:** `launch` is Mode 10. One run is either an Open-Source Git Project or a Web App / Commercial Product. Batches are L1 positioning (signed plan), L2 storefront and fact-check, L3 sanitization and GitHub release, L4 draft distribution. Every companion has an inline fallback in `SKILL.md`. Posts, submissions, the tag, and the GitHub Release stay drafts until the user approves that item.
- **Rejected:** Numbering it Mode 6 and shifting `audit`, `docs`, `backend`, and `icm-setup`. Those numbers are already in ledgers and in the references.
- **Consequences:** The description was shortened to 855 of 1023 characters so the Release clause fits. A real run of the mode is still open.
