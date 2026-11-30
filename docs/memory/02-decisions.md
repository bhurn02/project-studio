# project-studio decisions

**Updated:** 2026-12-01 09:28:54

| ID | Decision | Why |
|---|---|---|
| D-001 | Standalone public repo, MIT, `SKILL.md` at the repo root | `npx skills add bhurn02/project-studio` finds a root skill; one repo is the source of truth |
| D-002 | Every companion skill is optional, with an inline fallback in `SKILL.md` | A missing skill must never stall a batch |
| D-003 | Rules scan in Python (`scripts/rules_scan.py`), standard library only | Same command on Windows, Linux and macOS; Git Bash `grep -P` was unreliable |
| D-004 | CI runs the self-check on Ubuntu and Windows (macOS dropped 2026-12-01, see D-010) | Proves the owner's Windows and Linux requirement; catches a broken edit before people install it |
| D-005 | LF line endings enforced by `.gitattributes` | Windows checkouts stay identical to Linux ones; the self-check fails on CRLF |
| D-006 | `ui-ux-pro-max` excluded from every chain | It pulls designs toward preset styles; `frontend-design` owns the direction |
| D-007 | No hero GIF until there is a recording of a real intake | The rules_scan GIF showed a helper script, not the skill |
| D-008 | Public copy claims only what a repo or ledger proves; private projects and the employer are never named | Trust, and the owner's work and employer privacy |
| D-009 | Quiet, written launch (Threads, Instagram carousel, Facebook groups, awesome lists, one Reddit post); no X, LinkedIn, Product Hunt or Show HN for v1 | Fits the owner: day job, introvert, audience is on Meta platforms |
| D-010 | Drop macOS from CI | macOS was not an owner requirement; its runner sat 15 minutes in GitHub's queue and was cancelled, turning the badge red with no code failure. The scripts passed on macOS in four earlier runs. |
| D-011 | `SKILL.md` description is organized by lifecycle stage (Start, Plan, Build, Rework, Review, Document), one clause per mode | Listing every mode's details hit 1007 of 1023 characters; by stage, seven modes fit in 882 and leave room for `backend` and `launch` |
| D-012 | The `docs` mode carries its whole workflow in `references/docs.md` instead of calling `readme-studio` and `manual-studio` | Those two skills live in the owner's private repo, so public users cannot install them. Their stack-specific profile names were generalized to "whatever switch the code defines" |
| D-013 | `audit` has a hard write boundary: the report, the ledger and `.audit/` screenshots only; fixing companions run as checklists | A findings-only mode that edits "small things" stops being trustworthy; every fix goes through the mode the finding names |
| D-014 | Modes read what earlier modes wrote (PRD, journey, `DESIGN.md`, decisions, audit report) as inputs, and the code settles disagreements | Keeps modes composable without regenerating artifacts, and keeps docs honest when the journey has `[inferred]` items |
