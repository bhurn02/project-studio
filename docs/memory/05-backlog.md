# project-studio backlog and roadmap

**Updated:** 2026-12-01 00:26:44

Goal: one skill that covers a project at any stage, from the first idea to the public release, for developers who code well but never learned product, UX, design and documentation practice, and for non-developers who start from an idea.

| Planned | What it adds | Notes |
|---|---|---|
| Docs phase | README and user-manual batches, folding in the owner's `readme-studio` and `manual-studio` skills | `SKILL.md` currently says "Not for manuals, SOPs or READMEs"; change that when this ships |
| `backend` mode | Domain modeling, API contracts, layering and tests, guided by SOLID, DRY, KISS, YAGNI and separation of concerns, with the same intake, batches, ledger and ADRs as the UI modes | Needs its own brainstorming session before design |
| `launch` mode | Positioning from what the repo proves, release notes, directory submissions, launch posts; every post a draft until approved | The project-studio launch itself is the trial run; turn `.claude/launch/launch-plan.md` into `references/launch.md` |
| `audit` mode | Findings-only review of structure, flows, UI and docs, no changes | Today audits exist only inside `ux-flow` (brownfield), `refine` and `viewport_audit.py` |

Constraint: the `SKILL.md` description is 1007 of 1023 characters. New modes need a description rewrite, probably by lifecycle stage instead of by mode.
