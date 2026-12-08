# Mode 10: launch (Release, Storefront & Distribution)

Read during the `launch` mode. One target type per run:

- **Open-Source Git Project:** libraries, CLIs, developer tools, agent skills, templates.
- **Web App / Commercial Product:** a site or app with an offer and a conversion path.

Every install command, CLI flag, badge, price, technical claim, star count, download count, and popularity claim traces to the repo, to a live command from this run, or to an answer the user just gave. Anything that does not is corrected, deleted, or marked `UNVERIFIED(<what to check>)`. Posts, directory submissions, the semver tag, and the GitHub Release stay drafts until the user approves that item. Ask before any push, public visibility change, tag, or post. Never force-push. Never change visibility without an explicit yes.

A missing companion does not stall the batch. Apply the inline fallback in `SKILL.md`, record `fallback: <skill>` on the ledger row, and continue.

## 1. Intake questions

Ask with AskUserQuestion, recommended option first. State what the repo already proves and ask the user to confirm it.

1. **Target type:** Open-Source Git Project, or Web App / Commercial Product. Recommend Open-Source when the tree is a package, CLI, skill, or template and has no marketing site. Recommend Web App when there are public routes and an offer.
2. **Slug** for `docs/<slug>/04-launch-plan.md`. Confirm the slug already used for `01-prd.md` when one exists.
3. **Commercializing:** yes or no. Yes when the run adds paid tiers, open-core tiers, or paid services. Open-source with no paid offer is no, and L1 skips `pricing`.
4. **L4 channels** in this run. Recommend a short set. The checklist still lists the rest as later.

Record target type, commercializing yes or no, slug, and channels in the ledger.

## 2. Inputs

Read in slices, before writing the plan:

| Input | Used for |
|---|---|
| PRD (`docs/<slug>/01-prd.md`) | Audience, problem, first-release scope |
| `docs/<slug>/03-user-journey.md` | Who the product is for, the primary path |
| README, manifests, `LICENSE` | Install command, package name, license, current pitch |
| `docs/memory/02-decisions.md` | Trade-offs the plan may cite |
| Latest `docs/audit/*-audit.md` | Known issues: do not claim a broken flow works |

These are leads. The code wins when they disagree. A price, star count, or install count with no source is not written.

## 3. L1: Positioning and offer

Chain: `product-marketing`, then `pricing` only when commercializing is yes, then `cro`.

Write `docs/<slug>/04-launch-plan.md` with the fields for the target type. Cite a source file for each point. Ask 1 to 3 questions only when the audience, the pain, or the call to action is missing.

**Open-Source Git Project**

- Target developer persona (role, stack, where they look for tools).
- Core engineering pain this repo removes, in one sentence tied to a real command or module.
- Differentiation against named existing open-source alternatives. If the repo does not name them, ask. Do not invent a competitor list.
- Adoption goal: GitHub stars, package or CLI installs, or contributors. One primary goal.
- License and open-core model. Quote `LICENSE` when it exists. If it does not, record "no license file" and do not pick one here.

**Web App / Commercial Product**

- ICP: who buys or signs up, and who does not.
- Core outcome framing: the result after they use it, not a feature list.
- Offer tiers: name, who it is for, what is included. A price only when the repo or the user states it.
- Conversion CTA: the one action, the page it lives on, and what the click does.

`cro` checks that the plan has one primary call to action. `pricing` writes the tiers. When commercializing is no, skip `pricing` and say so in the ledger.

**Approval gate.** Stop after L1. The user signs the plan before L2. Do not edit `README.md`, public pages, metadata, or the git remote in L1.

## 4. L2: Storefront, OSS hygiene, and reality audit

Branch on the target type, then both tracks share the closing chain.

### Open-Source Git Project

`readme-studio` builds or upgrades `README.md`:

- Badges that carry a signal (CI, version, license). No empty badges.
- A one-line install command that matches the lockfile or the manifest.
- A quickstart a clean machine can run.
- A demo visual or a Mermaid diagram whose nodes are real files, folders, or commands. No hard-coded colors.
- A comparison table against the alternatives named in the signed plan.

Scaffold a missing community file only when it belongs in this repo, and ask before adding `LICENSE` (never invent the license text: use a standard license the user names). When the file is absent and the user wants it:

- `LICENSE`
- `CONTRIBUTING.md`
- `CHANGELOG.md`
- `.github/ISSUE_TEMPLATE/` (one bug template and one feature template)

Do not overwrite a file that already exists. Show the diff and ask.

### Web App / Commercial Product

Chain: `copywriting`, then `fixing-metadata`, then `seo-audit`.

- One primary CTA per public page, matching the signed plan.
- Title, meta description, canonical URL, Open Graph title, description, and image, per public route.
- Search indexing: pages that should be indexed have unique titles and readable text. Pages that should not (drafts, app shells behind sign-in) are marked noindex only when the code already has a switch for that, or the user asks for one.

### Both tracks

Closing chain: `copy-editing`, then `stop-slop`, then `dx-fact-check`, then `manual-studio`. Run `manual-studio` only when intake asked for multi-page user guides or SOPs. Otherwise skip it and say so. Guides it writes may repeat only claims already tagged confirmed or corrected. A new claim gets its own fact-check row before L2 ends.

`dx-fact-check` audits the files and the live project. Record each finding as `claim · source · confirmed | corrected | removed | unverified`. The source is a `file:line` or the live command and its output.

**Code.** Every CLI flag, install command, script path, env var, and technical claim against the repository.

| Area | Check |
|---|---|
| Install | The command exists for the lockfile's package manager. Package name matches the manifest. |
| CLI | Every flag and subcommand exists in the parser or `--help`. |
| Quickstart | Commands match `package.json`, the README's own examples, or a script in the repo. |
| Diagram | Every node is a real path, service, or command. |
| Web copy | Prices, plan names, and CTAs match the signed plan and the page source. |
| Metadata | Titles and Open Graph fields match the routes that were edited. |

**Live traction.** Fetch during this batch. Paste the command and the output into the launch plan. Do not estimate, round, or reuse a number from memory.

| Area | Check |
|---|---|
| Stars and forks | `gh api repos/OWNER/REPO --jq "{stars:.stargazers_count,forks:.forks_count}"`. No GitHub remote yet: write "no public repo yet" and do not invent a count. |
| Downloads | The registry the manifest actually publishes. npm: `https://api.npmjs.org/downloads/point/last-month/<package>`. PyPI: `https://pypistats.org/api/packages/<package>/recent`. crates.io: `https://crates.io/api/v1/crates/<package>`. No publish target: write "not published". |
| External use | `gh search code` for the package name and the repo URL. Drop hits in this repo and the owner's own forks. List the other repos, or "none found". |

When `gh` is missing, `gh auth status` fails, or a registry request fails, tag that row `unverified`. Do not fill in a number.

**Social-proof gate.** Remove "widely used", "battle-tested", "trusted by teams", "production-proven", and any user quote you cannot point at, when stars, downloads, or external citations are zero or only the owner's. A count may stay only when the sentence matches the output just pasted. A qualitative claim may stay only when that same sentence states the fetched count and names an external repo or user who is not the owner. Otherwise tag it `removed` and delete it from the README, the page, and the plan. A failed fetch tags the claim `unverified` and it still comes out of the public file.

Delete a claim the files contradict. Mark an ambiguous one `UNVERIFIED(<what to check>)`. **Do not start L3 while an `UNVERIFIED` tag remains without the user's acknowledgement.**

End L2 with `python <project-studio-dir>/scripts/rules_scan.py` on the files this batch wrote.

## 5. L3: Sanitization, discoverability, and release gate

Chain: `publish-project-to-github`, then `verification-before-completion`.

### Audit before any remote write

Search the tree that would be public. Block the tag and the release while any of these are in tracked files:

- A hardcoded local path (`C:\`, `/Users/`, `/home/`) required at runtime, or a private machine path in docs that would ship.
- Secrets: API keys, tokens, private keys, passwords.
- A tracked `.env` file, or a secret copied into an example env file.
- Private references: employer names, private client names, unreleased personal projects, or local-only URLs.

Show the hits. Fix or untrack them, then re-scan. A clean audit is a list of the patterns searched and the files checked, not a feeling.

### GitHub metadata

Only after the user confirms the owner, the repo, and public or private. When `gh` is missing or `gh auth status` fails, stop and say so. Do not invent an owner.

```bash
gh repo edit OWNER/REPOSITORY --description "CONCRETE_DESCRIPTION" --homepage "URL"
gh repo edit OWNER/REPOSITORY --add-topic TOPIC
```

Description: one concrete sentence from the signed plan. Topics: words a developer would search, taken from the stack and the plan, not a generic pile. Homepage: the public URL the user named, or omit the flag.

### Release gate

Run the project's CI, build, and test commands. Show the output. A missing script is reported as missing, never as passing. `verification-before-completion` may claim the gate passed only with that output.

### Release

Draft release notes from commits since the previous tag (`git tag --list "v*"`, then `git log <previous>..HEAD --oneline`). With no tag, say the notes cover the whole history and ask before using that as v1.

Propose the next semver (`vX.Y.Z`) from those commits: fix-level for fixes, minor for a compatible addition, major when a public command or export breaks. **Approval gate** before the tag. On yes:

```bash
gh release create vX.Y.Z --title "vX.Y.Z" --notes-file RELEASE_NOTES.md
```

The notes file is the draft the user approved. Do not push the tag by any other command. Ask before the push if the release command would push and the user has not already said yes for this branch.

## 6. L4: Distribution and community launch kit

Chain: `launch`, then `directory-submissions`, then `community-marketing`, then `social`, then `copy-editing`, then `stop-slop`. Add `emails` or `influencer-marketing` only when the user asked for email or outreach in intake.

`launch` and `directory-submissions` append a prioritized checklist to `docs/<slug>/04-launch-plan.md`. Order it for this target type. Each row is `channel · why this one · ready or later · draft`. `ready` means the draft is written and the destination exists. `later` means a prerequisite is missing, and the row says which one. A `later` row may still hold a draft.

`directory-submissions` fills these rows. It does not submit a form or open a pull request. Do not copy that skill's own statistics into this project's files.

When the repo is a Claude Code skill, an agent skill, or an AI tool (a `SKILL.md`, an MCP manifest, or the signed plan says so), include:

- `skills.sh` / Skills CLI index
- `awesome-claude-skills`
- Cursor directories
- MCP registries

Other repos omit those four and say why.

Every open-source and product launch also includes:

- Stack-specific `awesome-*` lists, each with a pull-request summary draft (one sentence plus the link to add). Do not open the pull request.
- Package registries `npm`, `PyPI`, and `crates.io`. Mark `later` when the manifest does not publish that registry, and name the missing manifest.
- Product Hunt. Mark `later` when there is no public page yet.
- Hacker News (`Show HN`).

`community-marketing` adds one row per community it will draft for: `r/opensource`, `r/commandline` for a CLI, or the stack subreddit the plan names. It does not create a Discord, Slack, or other community. `copy-editing` and `stop-slop` then pass over every draft below.

- `community-marketing`: one Reddit post written to that subreddit's rules, and a `Show HN` title and body.
- `social`: one X/Twitter post, plus a short thread that can carry a visual. The visual is named (a screenshot or a terminal recording that exists), not described as if it were attached. Also one Dev.to or Hashnode outline with a first paragraph.

Cut filler and contrastive reveals ("it's not X, it's Y"). Every draft says `DRAFT` at the top. The user approves a draft word for word before anything leaves the machine. Do not post, submit a form, send an email, or open a pull request.

## 7. Checkpoint

Rules scan on every written file. Ledger row done, with fallbacks named. Commit the batch's files by name (`Launch L<n>: <what>`), and ask before pushing. The launch plan under `docs/<slug>/` is part of the commit. Local-only marketing context (`.claude/`, `.agents/product-marketing.md`) is not, unless the user asks to commit it.
