# project-studio Architecture

**Product:** project-studio · an agent skill that runs product, UX, design and documentation practice on a project at any stage
**Updated:** 2026-12-08 18:21:51 (launch traction and directories)
**Repo:** github.com/bhurn02/project-studio (public, MIT)

---

## 1. Surfaces

| Surface | Path | Audience | Status |
|---|---|---|---|
| Skill entry point | `SKILL.md` | the agent | shipped (v1.0.1) |
| Mode references | `references/*.md` | the agent, loaded per batch | shipped |
| Scripts | `scripts/rules_scan.py`, `scripts/viewport_audit.py`, `scripts/layer_check.py`, `scripts/icm_check.py` (unreleased) | the agent and contributors | shipped |
| Design specs | `docs/superpowers/specs/` | contributors | `2026-12-01-backend-mode-design.md` |
| Public pitch | `README.md` | people deciding to install | shipped, rewritten 2026-12-01 |
| CI | `.github/workflows/check.yml` | contributors | shipped |

## 2. Stack

- **Format:** Agent Skills `SKILL.md` (Markdown with YAML frontmatter)
- **Scripts:** Python 3.8+, standard library only (`rules_scan.py`, `layer_check.py`); Playwright for `viewport_audit.py`
- **CI:** GitHub Actions on Ubuntu and Windows
- **Install:** `npx skills add bhurn02/project-studio -g`, or `git clone` into an agent's skills folder

## 3. Code Structure

```text
SKILL.md                 intake, ten modes by lifecycle stage, non-negotiable rules, companion fallbacks
references/
  intake.md              repo inspection, mode evidence, question scripts, ledger format
  new-project.md         Mode 1 batches N1 to N5 and tooling
  icm-setup.md               Mode 9 icm-setup: none, partial or outdated ICM onto the templates, I1 to I5, AST-only graphs
  ux-flow.md             Mode 5 UX laws, containers, five states, journey template
  ui-chains.md           Modes 2 to 4 batch tables, Structure-only variant
  mockups.md             optional BM and RM batches: candidate looks on one screen, user pick, DIRECTION.md
  audit.md               Mode 6 audit: write boundary, A1 to A3, finding format, report template
  docs.md                Mode 7 docs: README vibes, Diataxis map, SOP layout, capture, fact-check, D1 to D4
  launch.md              Mode 10 launch: two target types, L1 to L4, live traction check, directory drafts
  backend.md             Mode 8 backend: New and Untangle tracks, principles record, depth, shape by stack, S0 to S3
  scaffold-templates.md  CLAUDE.md, Cursor rule, docs/memory, ignore files (new-project N3, icm-setup I3 and I4)
  gate-and-wrap-up.md    rules scan, checkpoint, resume, final gate, wrap-up
scripts/
  rules_scan.py          project scan (--changed, --since, paths) and package self-check (--self)
  viewport_audit.py      Playwright audit at 1440, 834 and 390 px
  layer_check.py         backend layer rules from a project's .layers.json; --init nextjs|laravel|dotnet
  icm_check.py           read-only ICM state report (ok, missing, outdated, legacy); --strict for CI
docs/demo/page.html      rule-breaking fixture that CI must fail
docs/demo/layers/        layer-breaking fixture that CI's layer check must fail
docs/superpowers/specs/  design documents for new modes
docs/memory/             layered ICM memory: 00-index.md and 03-rules.md always loaded; 02-decisions.md is an index; detail in decisions/
```

Flow: intake reads the repo and proposes a mode; each mode runs batches; every batch ends with `rules_scan.py`, a ledger update in the target project's `docs/memory/04-current-sprint.md`, and a commit; the final UI batch runs `viewport_audit.py` and the release gate; the final `backend` batch runs the release gate, `layer_check.py` and the contract suites.

## 4. Related Memory

Layered layout (source: `references/scaffold-templates.md`, checked by `scripts/icm_check.py`). `00-index.md` and `03-rules.md` load every session. The other indexes stay under 10 KB. Decision text is in `decisions/`.

- Index: `docs/memory/00-index.md`
- Decisions: `docs/memory/02-decisions.md` and `docs/memory/decisions/`
- Rules: `docs/memory/03-rules.md`
- Sprint: `docs/memory/04-current-sprint.md` (detail in `docs/memory/log/`)
- Backlog and roadmap: `docs/memory/05-backlog.md`
