"""
project-studio ICM check (icm-setup mode): report how a project's ICM setup compares with the
current project-studio templates. Read only: it never writes a file.

Cross-platform: Python 3.8+, standard library only. Same command on Windows, Linux and macOS.

What it checks, from the project root:

  rules     CLAUDE.md, .cursor/rules/icm-memory.mdc (or another Cursor rule that loads
            the memory folder), and the legacy .cursorrules file
  memory    <mem>/00-index.md to 05-backlog.md, their `Updated:` timestamps and size
            caps (layered layout: 00 and 03 at most 6 KB, the other indexes 10 KB), links in
            the index files, the decision index (status vocabulary, targets, files, queued
            rows listed under "Now" in 00-index.md), and extra files in the memory folder.
            <mem> is the first of docs/memory, documents/memory, documentation/memory,
            documentations/memory (any case) that holds memory files; --memory-dir overrides.
            A pre-ICM memory-bank/ folder is never read and never taken as the memory folder
  ignores   .gitignore, .graphifyignore, .code-review-graphignore
  sources   doc folders (doc, docs, document, documents, documentation, any case) and root
            Markdown files that the memory files are built from
  tools     graphify and code-review-graph on PATH, built graphs, MCP registration for
            Claude Code (.mcp.json) and Cursor (.cursor/mcp.json)

Statuses: ok, missing, outdated (with reasons), legacy (replaced by the current layout),
info (facts for the plan, never a failure). Tool rows depend on the machine, so --strict
ignores them.

Usage:
  python icm_check.py                  # report on the current folder
  python icm_check.py --root path      # another project root
  python icm_check.py --memory-dir documentation/memory   # skip the folder search
  python icm_check.py --json           # machine-readable output
  python icm_check.py --strict         # exit 1 when a rules, memory or ignore file is
                                       # missing, outdated or legacy
  python icm_check.py --allow-legacy   # legacy files the owner keeps on purpose count as ok
  python icm_check.py --stale-days 45  # flag memory older than the last commit by this many days (default 30)

Exit code 0 unless --strict finds a problem (1), or the root does not exist (2).
Use python3 on Linux and macOS if python is not on PATH.
"""

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys

MEMORY_FILES = [
    "00-index.md",
    "01-architecture.md",
    "02-decisions.md",
    "03-rules.md",
    "04-current-sprint.md",
    "05-backlog.md",
]

CLAUDE_HEADINGS = [
    ("knowledge graph search protocol", "Mandatory Knowledge Graph Search Protocol"),
    ("required context", "Required Context & Documentation Hierarchy"),
    ("guardrails", "Engineering & Architectural Guardrails"),
    ("definition of done", "Mission & Definition of Done"),
    ("wrap-up protocol", "Session Wrap-Up Protocol"),
]

GRAPH_COMMANDS = ["code-review-graph build", "graphify update ."]

# Layered memory: files loaded every session stay small; indexes stay scannable.
SIZE_CAPS = {"00-index.md": 6, "03-rules.md": 6}
DEFAULT_CAP_KB = 10
ALWAYS_LOADED = ["00-index.md", "03-rules.md"]
DETAIL_DIRS = ["decisions", "architecture", "log", "archive"]
STATUS = re.compile(r"^(proposed|accepted|queued|rejected|built [0-9a-f]{7,40}(, [0-9a-f]{7,40})*|superseded( by ADR-\d{3,}[a-z]?(?:-[a-z0-9]+)*)?)$")
ADR_ROW = re.compile(r"^\|\s*\[(ADR-\d{3,}[a-z]?(?:-[a-z0-9]+)*)\]\(([^)]+)\)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")

GITIGNORE_LINES = ["graphify-out/", ".code-review-graph/"]
GRAPH_IGNORE_LINES = ["node_modules/", ".git/", "graphify-out/", ".code-review-graph/", ".env"]

DOC_DIR = re.compile(r"^(docs?|documents?|documentations?)$", re.I)
# Where a project keeps its memory folder, in order of preference. Only a folder named exactly
# `memory` counts, so a pre-ICM `memory-bank/` is never taken for it.
MEMORY_PARENTS = ["docs", "documents", "documentation", "documentations"]
DEFAULT_MEMORY = "docs/memory"
ROOT_DOCS = ["README.md", "CONTRIBUTING.md", "CHANGELOG.md", "ROADMAP.md", "TODO.md",
             "AGENTS.md", "PRODUCT.md", "DESIGN.md", "ARCHITECTURE.md"]
SKIP_DIRS = {"memory-bank", "node_modules", "graphify-out", ".code-review-graph", ".next", ".git", ".worktrees",
             "dist", "build", "out", "vendor", "bin", "obj", "__pycache__"}

TS = re.compile(r"\*{0,2}Updated:?\*{0,2}:?\s*(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2}(?::\d{2})?))?", re.I)
TS_FULL = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}")
BACKTICK_PATH = re.compile(r"`((?:docs|documents|documentations?|\.cursor|scripts|src)/[^`\s<>*]+)`")


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return None


def lines_of(text):
    return {ln.strip() for ln in (text or "").splitlines() if ln.strip() and not ln.strip().startswith("#")}


def row(group, target, status, reasons=None, detail=""):
    return {"group": group, "target": target, "status": status,
            "reasons": reasons or [], "detail": detail}


def last_commit_date(root):
    try:
        out = subprocess.run(["git", "-C", root, "log", "-1", "--format=%cs"],
                             capture_output=True, text=True, timeout=15)
        if out.returncode == 0 and out.stdout.strip():
            return datetime.date.fromisoformat(out.stdout.strip())
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return None


def child_dir(parent, name):
    """The child folder of `parent` whose name matches `name` in any case, or None."""
    try:
        names = os.listdir(parent)
    except OSError:
        return None
    for n in sorted(names):
        if n.lower() == name.lower() and os.path.isdir(os.path.join(parent, n)):
            return n
    return None


def memory_candidates(root):
    """Existing <parent>/memory folders, in MEMORY_PARENTS order, as project-relative paths."""
    found = []
    for parent in MEMORY_PARENTS:
        p = child_dir(root, parent)
        m = child_dir(os.path.join(root, p), "memory") if p else None
        if m and m.lower() != "memory-bank":
            rel = p + "/" + m
            if rel not in found:
                found.append(rel)
    return found


def resolve_memory(root, override=None):
    """Return (rel, candidates): the memory folder to check and every memory folder found.

    Preference: --memory-dir, then the first candidate that holds a memory file, then the
    first candidate that exists, then docs/memory (a project that has none yet)."""
    cands = memory_candidates(root)
    if override:
        rel = override.replace(os.sep, "/").strip("/")
        if rel.split("/")[-1].lower() == "memory-bank":
            raise SystemExit("icm check: memory-bank/ is pre-ICM memory and is never checked")
        return rel, cands
    for rel in cands:
        if any(os.path.isfile(os.path.join(root, rel, n)) for n in MEMORY_FILES):
            return rel, cands
    return (cands[0] if cands else DEFAULT_MEMORY), cands


def check_claude(root, rel):
    path = os.path.join(root, "CLAUDE.md")
    text = read(path)
    rows = []
    if text is None:
        detail = "AGENTS.md exists; keep it and create CLAUDE.md" if os.path.exists(
            os.path.join(root, "AGENTS.md")) else ""
        rows.append(row("rules", "CLAUDE.md", "missing", detail=detail))
        return rows
    reasons = []
    headings = [ln.lstrip("#").strip().lower() for ln in text.splitlines() if ln.startswith("#")]
    for key, name in CLAUDE_HEADINGS:
        if not any(key in h for h in headings):
            reasons.append("no section: " + name)
    for name in MEMORY_FILES:
        if name in ALWAYS_LOADED:
            if not re.search(r"^@" + re.escape(rel + "/" + name) + r"\s*$", text, re.M):
                reasons.append("does not @-import %s/%s (always loaded in the layered layout)" % (rel, name))
        elif rel + "/" + name not in text:
            reasons.append("does not name %s/%s" % (rel, name))
    for cmd in GRAPH_COMMANDS:
        if cmd not in text:
            reasons.append("wrap-up lacks `%s`" % cmd)
    for ref in sorted(set(BACKTICK_PATH.findall(text))):
        if not os.path.exists(os.path.join(root, ref.rstrip("/"))):
            reasons.append("names a path that does not exist: " + ref)
    rows.append(row("rules", "CLAUDE.md", "outdated" if reasons else "ok", reasons))
    return rows


def check_cursor(root, rel):
    rules_dir = os.path.join(root, ".cursor", "rules")
    target = ".cursor/rules/icm-memory.mdc"
    path = os.path.join(root, target.replace("/", os.sep))
    rows = []
    if not os.path.exists(path) and os.path.isdir(rules_dir):
        for name in sorted(os.listdir(rules_dir)):
            if name.endswith(".mdc") and rel in (read(os.path.join(rules_dir, name)) or ""):
                target, path = ".cursor/rules/" + name, os.path.join(rules_dir, name)
                break
    text = read(path)
    if text is None:
        rows.append(row("rules", ".cursor/rules/icm-memory.mdc", "missing"))
    else:
        reasons = []
        front = text.split("---")[1] if text.startswith("---") and text.count("---") >= 2 else ""
        if not re.search(r"^alwaysApply:\s*true\s*$", front, re.M):
            reasons.append("frontmatter lacks `alwaysApply: true`")
        for name in MEMORY_FILES:
            if rel + "/" + name not in text:
                reasons.append("does not load %s/%s" % (rel, name))
        for cmd in GRAPH_COMMANDS:
            if cmd not in text:
                reasons.append("wrap-up lacks `%s`" % cmd)
        rows.append(row("rules", target, "outdated" if reasons else "ok", reasons))
    if os.path.isfile(os.path.join(root, ".cursorrules")):
        rows.append(row("rules", ".cursorrules", "legacy",
                        ["Cursor's old single-file rules; import its rules into %s/03-rules.md" % rel]))
    return rows


def check_memory(root, stale_days, rel, cands):
    rows = []
    mem = os.path.join(root, *rel.split("/"))
    last = last_commit_date(root)
    for name in MEMORY_FILES:
        target = rel + "/" + name
        text = read(os.path.join(mem, name))
        if text is None:
            rows.append(row("memory", target, "missing"))
            continue
        reasons = []
        m = TS.search(text)
        if not m:
            reasons.append("no `Updated:` line")
        else:
            if not TS_FULL.search(text[m.start():m.end() + 1]):
                reasons.append("`Updated:` is not YYYY-MM-DD HH:mm:ss")
            try:
                updated = datetime.date.fromisoformat(m.group(1))
                if last and (last - updated).days > stale_days:
                    reasons.append("updated %s, last commit %s" % (updated, last))
            except ValueError:
                reasons.append("`Updated:` date does not parse")
        cap = SIZE_CAPS.get(name, DEFAULT_CAP_KB)
        size_kb = len(text.encode("utf-8")) / 1024.0
        if size_kb > cap:
            reasons.append("oversized: %.1f KB, cap %d KB; move detail to %s and keep one line per item"
                           % (size_kb, cap, ", ".join(d + "/" for d in DETAIL_DIRS)))
        if name == "04-current-sprint.md" and "## project-studio" not in text:
            detail = "no project-studio ledger section yet"
        else:
            detail = ""
        rows.append(row("memory", target, "outdated" if reasons else "ok", reasons, detail))
    if os.path.isdir(mem) and not os.path.isfile(os.path.join(mem, "00-index.md")):
        for r in rows:
            if r["target"] == rel + "/00-index.md":
                r["detail"] = "flat layout: add the index and split oversized files (icm-setup I3 rule 6)"
    rows += check_layers(root, rel)
    if os.path.isdir(mem):
        extra = sorted(n for n in os.listdir(mem) if n.endswith(".md") and n not in MEMORY_FILES)
        if extra:
            rows.append(row("memory", rel + "/ (other files)", "info",
                            detail=", ".join(extra)))
    others = [c for c in cands if c != rel]
    rows.insert(0, row("memory", "memory folder", "info",
                       detail=rel + ("" if os.path.isdir(mem) else " (not created yet)")
                       + ("; also found " + ", ".join(others) + " (one memory folder per project)"
                          if others else "")))
    return rows


def check_layers(root, rel):
    """Links in the index files and the decision index of the layered layout."""
    mem = os.path.join(root, *rel.split("/"))
    if not os.path.isfile(os.path.join(mem, "00-index.md")):
        return []
    rows = []
    broken = []
    for name in MEMORY_FILES:
        text = read(os.path.join(mem, name)) or ""
        for link in MD_LINK.findall(text):
            if re.match(r"^[a-z]+:", link) or link.startswith("#"):
                continue
            target = link.split("#", 1)[0]
            if target and not os.path.exists(os.path.join(mem, target.replace("/", os.sep))):
                broken.append("%s links %s" % (name, link))
    rows.append(row("memory", rel + " links", "outdated" if broken else "ok",
                    ["broken: " + b for b in broken]))

    dec = read(os.path.join(mem, "02-decisions.md")) or ""
    index = read(os.path.join(mem, "00-index.md")) or ""
    now = index.split("## Now", 1)[1].split(chr(10) + "## ", 1)[0] if "## Now" in index else ""
    reasons, listed, queued = [], set(), 0
    for line in dec.splitlines():
        m = ADR_ROW.match(line)
        if not m:
            continue
        adr, path, status, target = m.group(1), m.group(2), m.group(5).strip(), m.group(6).strip()
        listed.add(os.path.normpath(path))
        if not os.path.isfile(os.path.join(mem, path.replace("/", os.sep))):
            reasons.append("%s: file missing (%s)" % (adr, path))
        if not STATUS.match(status):
            reasons.append("%s: status `%s` is not in the vocabulary" % (adr, status))
        if status == "queued":
            queued += 1
            if not target:
                reasons.append("%s: queued without a Target" % adr)
            if not re.search(r"(?<![-/\w])" + adr + r"(?![-\w])", now):
                reasons.append("%s: queued but not listed under \"Now\" in 00-index.md" % adr)
    ddir = os.path.join(mem, "decisions")
    if os.path.isdir(ddir):
        for fn in sorted(os.listdir(ddir)):
            if fn.endswith(".md") and os.path.normpath("decisions/" + fn) not in listed:
                reasons.append("decisions/%s has no row in 02-decisions.md" % fn)
    rows.append(row("memory", rel + " decisions", "outdated" if reasons else "ok", reasons,
                    "%d rows, %d queued" % (len(listed), queued)))
    return rows


def check_ignores(root):
    rows = []
    gi = read(os.path.join(root, ".gitignore"))
    if gi is None:
        rows.append(row("ignores", ".gitignore", "missing"))
    else:
        have = lines_of(gi)
        miss = [ln for ln in GITIGNORE_LINES if ln not in have and ln.rstrip("/") not in have]
        rows.append(row("ignores", ".gitignore", "outdated" if miss else "ok",
                        ["lacks " + ln for ln in miss]))
    texts = {}
    for name in (".graphifyignore", ".code-review-graphignore"):
        text = read(os.path.join(root, name))
        texts[name] = text
        if text is None:
            rows.append(row("ignores", name, "missing"))
            continue
        have = lines_of(text)
        miss = [ln for ln in GRAPH_IGNORE_LINES if ln not in have and ln.rstrip("/") not in have]
        rows.append(row("ignores", name, "outdated" if miss else "ok", ["lacks " + ln for ln in miss]))
    a, b = texts[".graphifyignore"], texts[".code-review-graphignore"]
    if a is not None and b is not None and lines_of(a) != lines_of(b):
        for r in rows:
            if r["target"] == ".code-review-graphignore":
                r["reasons"].append("differs from .graphifyignore (the two should match)")
                r["status"] = "outdated"
    return rows


def count_files(folder):
    counts = {}
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        rel = os.path.relpath(dirpath, folder).replace(os.sep, "/")
        if rel == "memory" or rel.startswith("memory/"):
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower() or "(none)"
            counts[ext] = counts.get(ext, 0) + 1
    return counts


def check_sources(root, rel):
    rows = []
    for name in sorted(os.listdir(root)):
        p = os.path.join(root, name)
        if os.path.isdir(p) and DOC_DIR.match(name):
            counts = count_files(p)
            total = sum(counts.values())
            top = ", ".join("%d %s" % (n, ext) for ext, n in
                            sorted(counts.items(), key=lambda kv: -kv[1])[:6])
            rows.append(row("sources", name + "/", "info",
                            detail="%d file%s (%s), memory excluded" % (total, "" if total == 1 else "s", top)
                            if total else "no files besides memory"))
    present = [n for n in ROOT_DOCS if os.path.isfile(os.path.join(root, n))]
    if present:
        rows.append(row("sources", "root files", "info", detail=", ".join(present)))
    if not rows:
        rows.append(row("sources", "doc folders", "info",
                        detail="none found; memory comes from the code and git history"))
    return rows


def mcp_has(root, rel):
    text = read(os.path.join(root, rel.replace("/", os.sep)))
    return text is not None and "code-review-graph" in text


def check_tools(root):
    rows = []
    for tool in ("graphify", "code-review-graph"):
        found = shutil.which(tool)
        rows.append(row("tools", tool + " (CLI)", "ok" if found else "missing",
                        detail=found or "not on PATH"))
    rows.append(row("tools", "graphify-out/GRAPH_REPORT.md",
                    "ok" if os.path.isfile(os.path.join(root, "graphify-out", "GRAPH_REPORT.md"))
                    else "missing"))
    rows.append(row("tools", ".code-review-graph/",
                    "ok" if os.path.isdir(os.path.join(root, ".code-review-graph")) else "missing"))
    for label, rel in (("MCP for Claude Code (.mcp.json)", ".mcp.json"),
                       ("MCP for Cursor (.cursor/mcp.json)", ".cursor/mcp.json")):
        has = mcp_has(root, rel)
        rows.append(row("tools", label, "ok" if has else "missing",
                        detail="" if has else "no project entry (a user-level one is not checked)"))
    return rows


def main():
    ap = argparse.ArgumentParser(description="project-studio ICM check (read only)")
    ap.add_argument("--root", default=".", help="project root (default: current folder)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when a rules, memory or ignore file is missing, outdated or legacy")
    ap.add_argument("--allow-legacy", action="store_true",
                    help="treat a legacy .cursorrules as kept on purpose")
    ap.add_argument("--memory-dir", default=None,
                    help="memory folder relative to the root (default: first of %s that holds memory files)"
                    % ", ".join(p + "/memory" for p in MEMORY_PARENTS))
    ap.add_argument("--stale-days", type=int, default=30,
                    help="days a memory file may lag the last commit (default 30)")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print("icm check: no such folder: " + args.root, file=sys.stderr)
        return 2

    rel, cands = resolve_memory(root, args.memory_dir)
    rows = (check_claude(root, rel) + check_cursor(root, rel) + check_memory(root, args.stale_days, rel, cands)
            + check_ignores(root) + check_sources(root, rel) + check_tools(root))

    file_rows = [r for r in rows if r["group"] in ("rules", "memory", "ignores")]
    counts = {}
    for r in file_rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    bad = ("missing", "outdated") if args.allow_legacy else ("missing", "outdated", "legacy")
    problems = sum(counts.get(s, 0) for s in bad)
    present = sum(1 for r in file_rows if r["group"] in ("rules", "memory")
                  and r["status"] in ("ok", "outdated"))
    if problems == 0:
        state = "current"
    elif present == 0:
        state = "none"
    else:
        state = "partial or outdated"

    if args.json:
        print(json.dumps({"root": root, "memory": rel, "state": state, "rows": rows}, indent=2))
    else:
        width = max(len(r["target"]) for r in rows)
        group = None
        for r in rows:
            if r["group"] != group:
                group = r["group"]
                print("\n[%s]" % group)
            line = "  %-*s  %-8s" % (width, r["target"], r["status"])
            if r["detail"]:
                line += "  " + r["detail"]
            print(line.rstrip())
            for reason in r["reasons"]:
                print("  %-*s    - %s" % (width, "", reason))
        summary = ", ".join("%d %s" % (counts[s], s) for s in ("missing", "outdated", "legacy")
                            if counts.get(s))
        print("\nicm check: %s%s" % (state, " (" + summary + ")" if summary else ""))

    return 1 if args.strict and problems else 0


if __name__ == "__main__":
    sys.exit(main())
