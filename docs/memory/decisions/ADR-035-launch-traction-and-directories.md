# ADR-035: launch L2 checks live traction; L4 adds directory and community drafts

**Date:** 2026-12-08 18:21:51
**Status:** accepted

- **Context:** Mode 10 (ADR-034) fact-checked install commands and flags against the repo, and its L4 chain was `launch` then `social`. A README could still say "widely used" or "battle-tested" with no star count, download count, or outside user. Distribution stopped at a short channel list and did not name skill registries or community drafts.
- **Decision:** L2 `dx-fact-check` fetches stars, forks, package downloads, and external use in the same batch. A popularity claim or unsourced quote is removed when those counts are zero or only the owner's. A failed fetch is `UNVERIFIED` and still blocks L3. L4 chain is `launch`, `directory-submissions`, `community-marketing`, `social`, `copy-editing`, `stop-slop`. Agent-skill and AI-tool repos add `skills.sh`, `awesome-claude-skills`, Cursor directories, and MCP registries. Every launch lists stack `awesome-*` lists (pull-request summary only), `npm`, `PyPI`, `crates.io`, Product Hunt, and Show HN. `emails` and `influencer-marketing` stay optional. Nothing is posted, submitted, or opened as a pull request.
- **Rejected:** Renumbering Mode 10. Treating a remembered star count as a source. Letting `directory-submissions` submit forms inside the batch.
- **Consequences:** `SKILL.md`, `README.md`, `intake.md`, and `gate-and-wrap-up.md` name the new chain and the two fallbacks. The description was left unchanged. A real run of the mode is still open.
