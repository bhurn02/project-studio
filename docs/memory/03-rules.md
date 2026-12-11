# project-studio Engineering Rules

**Updated:** 2026-12-08 17:54:05 (project-studio icm-setup)
**Apply before changing any file.** Review every session.

---

## 1. Skill Package

1. `SKILL.md` frontmatter: `name` is kebab-case; `description` stays under 1,024 characters and has no angle brackets.
2. Every `references/` and `scripts/` path that `SKILL.md` names must exist.
3. A companion skill is never required: each one keeps an inline fallback row in `SKILL.md`.
4. `ui-ux-pro-max` is never added to a build chain. Its only use is one labeled candidate in the optional mockup batch (D-031).

## 2. Scripts

1. Scripts run the same on Windows, Linux and macOS. No shell-specific commands inside them.
2. `rules_scan.py` uses the Python standard library only.
3. `docs/demo/page.html` keeps its rule breaks; CI checks that the scan fails on it.

## 3. Writing

1. No em or en dashes in any file.
2. Public files claim only what a repo or ledger proves. No time-saved or user-count claims.
3. Never name the owner's private projects or employer, or write their paths, in a tracked file.
4. LF line endings (`.gitattributes`).

## 4. Documentation & Memory

1. Timestamps use `YYYY-MM-DD HH:mm:ss` from the shell.
2. Every decision with a real alternative becomes `decisions/ADR-YYYYMMDD-<slug>.md` plus one row in `02-decisions.md`. An accepted decision not built yet is `queued`, with a Target, and is listed under "Now" in `00-index.md`.

## 5. Knowledge Graph & Session Wrap-Up

1. Query the graphs before broad file reads.
2. Run `code-review-graph build` and `graphify update .` only at wrap-up.

## 6. Quick Pre-Commit Checklist

- [ ] `python scripts/rules_scan.py --self` prints `rules scan: clean`
- [ ] No private names, paths or dashes in the diff
- [ ] Memory files updated
- [ ] Graphs rebuilt at wrap-up
