"""
project-studio rules scan (end of every batch, and a self-check for this skill package).

Cross-platform: Python 3.8+, standard library only. Same command on Windows, Linux and macOS.

Project mode (run from the project root) fails on:
  * em dash (U+2014) or en dash (U+2013) anywhere in the file
  * external CDN hosts (Tailwind CDN, Google Fonts, unpkg, jsDelivr, cdnjs, next/font/google)
  * cool-hue gradients: Tailwind from-/via-/to- classes in blue to purple, and CSS
    linear/radial/conic gradients whose stops are named, hex, rgb() or hsl() colors with a
    hue from 190 to 300 (the same band viewport_audit.py uses)
  * with --scaffold: leftover template placeholders (<Product>, <slug>, <ts>, stack markers)

Self mode (--self) checks this skill package instead:
  * SKILL.md frontmatter: name present, kebab-case, at most 64 characters; description
    present, under 1024 characters, no angle brackets
  * every references/*.md and scripts/* path that SKILL.md names exists
  * em and en dashes in every text file
  * CRLF line endings (fail), trailing whitespace and a missing final newline (warn)

Usage:
  python rules_scan.py --changed               # staged + unstaged + untracked files
  python rules_scan.py --since HEAD~1          # files changed since a commit
  python rules_scan.py src/app/page.tsx docs/  # named files or folders
  python rules_scan.py --changed --scaffold    # also fail on template placeholders
  python rules_scan.py --self                  # check the project-studio package itself

Exit code 0 when clean, 1 on any failure, 2 on a usage or git error.
Use python3 on Linux and macOS if python is not on PATH.
"""

import argparse
import colorsys
import os
import re
import subprocess
import sys

EM, EN = chr(0x2014), chr(0x2013)  # built from code points so this file stays dash-free
DASH = re.compile("[" + EM + EN + "]")

SKIP_DIRS = {"node_modules", "graphify-out", ".code-review-graph", ".next", ".git", ".worktrees",
             "dist", "build", "out", "vendor", "bin", "obj", "__pycache__", ".audit"}
SKIP_FILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "composer.lock"}
TEXT_EXT = {".md", ".mdx", ".txt", ".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx",
            ".mjs", ".cjs", ".json", ".php", ".cshtml", ".razor", ".cs", ".py", ".sh", ".ps1",
            ".yml", ".yaml", ".toml", ".svg", ".vue", ".svelte", ".astro", ".mdc", ".xml", ".ini"}
TEXT_NAMES = {".gitignore", ".gitattributes", ".graphifyignore", ".code-review-graphignore",
              "CLAUDE.md", "AGENTS.md", "LICENSE"}

CDN = re.compile(r"cdn\.tailwindcss\.com|fonts\.googleapis\.com|fonts\.gstatic\.com|unpkg\.com|"
                 r"cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com|next/font/google")
TW_GRADIENT = re.compile(r"\b(?:from|via|to)-(?:blue|indigo|violet|purple|fuchsia|sky)-\d{2,3}\b")
CSS_GRADIENT = re.compile(r"(?:repeating-)?(?:linear|radial|conic)-gradient\(", re.I)
COOL_NAMES = re.compile(r"\b(?:blue|indigo|violet|purple|fuchsia|navy|royalblue|slateblue|"
                        r"mediumpurple|blueviolet|darkviolet|rebeccapurple|dodgerblue|"
                        r"cornflowerblue|deepskyblue|skyblue|steelblue|magenta)\b", re.I)
HEX = re.compile(r"#([0-9a-fA-F]{3,8})\b")
RGB = re.compile(r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)")
HSL = re.compile(r"hsla?\(\s*([\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%")
PLACEHOLDER = re.compile(r"<(?:placeholder|Product|slug|ts|gate commands)>|<!-- /?stack")


def cool_hue(r, g, b):
    """True when an RGB color (0 to 1) sits in the banned 190 to 300 hue band with real saturation."""
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if max(r, g, b) - min(r, g, b) < 0.08 or s < 0.25:
        return False
    return 190 <= h * 360 <= 300


def hex_rgb(value):
    v = value
    if len(v) in (3, 4):
        v = "".join(c * 2 for c in v[:3])
    elif len(v) in (6, 8):
        v = v[:6]
    else:
        return None
    return tuple(int(v[i:i + 2], 16) / 255 for i in (0, 2, 4))


def gradient_hit(line):
    """Return the first offending color inside any CSS gradient on this line, or None."""
    for m in CSS_GRADIENT.finditer(line):
        hit = gradient_body_hit(gradient_body(line, m.end()))
        if hit:
            return hit
    return None


def gradient_body(line, start):
    """Text between a gradient's opening parenthesis and its matching close (or the line end)."""
    depth = 1
    for i in range(start, len(line)):
        if line[i] == "(":
            depth += 1
        elif line[i] == ")":
            depth -= 1
            if depth == 0:
                return line[start:i]
    return line[start:]


def gradient_body_hit(body):
    named = COOL_NAMES.search(body)
    if named:
        return named.group(0)
    for hx in HEX.finditer(body):
        rgb = hex_rgb(hx.group(1))
        if rgb and cool_hue(*rgb):
            return hx.group(0)
    for c in RGB.finditer(body):
        r, g, b = (min(float(x), 255) / 255 for x in c.groups())
        if cool_hue(r, g, b):
            return c.group(0)
    for c in HSL.finditer(body):
        h, s, l = float(c.group(1)) % 360, float(c.group(2)) / 100, float(c.group(3)) / 100
        if cool_hue(*colorsys.hls_to_rgb(h / 360, l, s)):
            return c.group(0)
    return None


def is_text(path):
    name = os.path.basename(path)
    return name in TEXT_NAMES or os.path.splitext(name)[1].lower() in TEXT_EXT or name.startswith(".env")


def skipped(path):
    parts = re.split(r"[\\/]+", path)
    return any(p in SKIP_DIRS for p in parts[:-1]) or parts[-1] in SKIP_FILES


def read_text(path):
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError:
        return None
    if b"\0" in raw[:8192]:
        return None
    return raw.decode("utf-8", errors="replace")


def git(args):
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off"] + args, capture_output=True, check=True)
    except FileNotFoundError:
        sys.exit("rules_scan: git is not on PATH")
    except subprocess.CalledProcessError as e:
        sys.stderr.write(e.stderr.decode("utf-8", "replace"))
        sys.exit(2)
    return [p for p in out.stdout.decode("utf-8", "replace").split("\0") if p]


def collect(args):
    files = []
    if args.changed or args.since:
        root = git(["rev-parse", "--show-toplevel"])
        root = root[0].strip() if root else "."
        names = set()
        if args.changed:
            names |= set(git(["diff", "--name-only", "-z"]))
            names |= set(git(["diff", "--name-only", "-z", "--cached"]))
            names |= set(git(["ls-files", "-z", "--others", "--exclude-standard"]))
        if args.since:
            names |= set(git(["diff", "--name-only", "-z", args.since]))
        files += [os.path.relpath(os.path.join(root, n)) for n in sorted(names)]
    for p in args.paths:
        if os.path.isdir(p):
            for dirpath, dirnames, filenames in os.walk(p):
                dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
                files += [os.path.join(dirpath, f) for f in sorted(filenames)]
        else:
            files.append(p)
    seen, result = set(), []
    for f in files:
        key = os.path.normcase(os.path.abspath(f))
        if key not in seen and os.path.isfile(f) and is_text(f) and not skipped(f):
            seen.add(key)
            result.append(f)
    return result


def scan_project(files, scaffold):
    fails = []
    for path in files:
        text = read_text(path)
        if text is None:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            snippet = line.strip()[:120]
            if DASH.search(line):
                fails.append((path, n, "dash", snippet))
            if CDN.search(line):
                fails.append((path, n, "cdn", snippet))
            tw = TW_GRADIENT.search(line)
            if tw:
                fails.append((path, n, "gradient", tw.group(0)))
            else:
                hit = gradient_hit(line)
                if hit:
                    fails.append((path, n, "gradient", hit + "  in  " + snippet))
            if scaffold and PLACEHOLDER.search(line):
                fails.append((path, n, "placeholder", snippet))
    return fails, []


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    fields, key = {}, None
    for line in m.group(1).splitlines():
        kv = re.match(r"([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv and not line.startswith((" ", "\t")):
            key = kv.group(1)
            fields[key] = kv.group(2).strip()
        elif key:
            fields[key] += " " + line.strip()
    for k, v in fields.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
            fields[k] = v[1:-1]
    return fields


def package_files(root):
    """Files the package would publish: git's tracked plus untracked-but-not-ignored files,
    so local, git-ignored files (.mcp.json, .claude/, graph outputs) are skipped. Outside a
    git checkout, walk the folder and skip dot folders."""
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-z", "-co", "--exclude-standard"],
                             cwd=root, capture_output=True, check=True)
        names = [n for n in out.stdout.decode("utf-8", "replace").split("\0") if n]
        return [os.path.join(root, n) for n in sorted(names) if os.path.isfile(os.path.join(root, n))]
    except (OSError, subprocess.CalledProcessError):
        files = []
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
            files += [os.path.join(dirpath, f) for f in sorted(filenames)]
        return files


def scan_self():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fails, warns = [], []
    skill = os.path.join(root, "SKILL.md")
    text = read_text(skill)
    if text is None:
        return [(skill, 0, "frontmatter", "SKILL.md missing")], warns
    fm = frontmatter(text)
    if fm is None:
        fails.append(("SKILL.md", 1, "frontmatter", "no --- frontmatter block at the top"))
        fm = {}
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        fails.append(("SKILL.md", 2, "frontmatter", "name is missing"))
    elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        fails.append(("SKILL.md", 2, "frontmatter", "name must be kebab-case, at most 64 characters: " + name))
    elif os.path.basename(root) != name:
        warns.append(("SKILL.md", 2, "frontmatter", "folder is '%s', name is '%s'" % (os.path.basename(root), name)))
    if not desc:
        fails.append(("SKILL.md", 3, "frontmatter", "description is missing"))
    else:
        if len(desc) >= 1024:
            fails.append(("SKILL.md", 3, "frontmatter", "description is %d characters (limit 1023)" % len(desc)))
        if re.search(r"[<>]", desc):
            fails.append(("SKILL.md", 3, "frontmatter", "description contains < or >"))
    for ref in sorted(set(re.findall(r"`((?:references|scripts)/[\w./-]+\.\w+)`", text))):
        if not os.path.isfile(os.path.join(root, ref)):
            fails.append(("SKILL.md", 0, "missing-file", ref))
    for path in package_files(root):
        if not is_text(path):
            continue
        rel = os.path.relpath(path, root)
        with open(path, "rb") as fh:
            raw = fh.read()
        if b"\r\n" in raw:
            fails.append((rel, 0, "crlf", "CRLF line endings (expected LF)"))
        if raw and not raw.endswith(b"\n"):
            warns.append((rel, 0, "eof", "no final newline"))
        for n, line in enumerate(raw.decode("utf-8", "replace").splitlines(), 1):
            if DASH.search(line):
                fails.append((rel, n, "dash", line.strip()[:120]))
            if line != line.rstrip() and not rel.endswith(".md"):
                warns.append((rel, n, "whitespace", "trailing whitespace"))
    print("skill: %s  description: %d/1023 characters" % (name or "?", len(desc)))
    return fails, warns


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="project-studio rules scan")
    ap.add_argument("paths", nargs="*", help="files or folders to scan")
    ap.add_argument("--changed", action="store_true", help="scan staged, unstaged and untracked files")
    ap.add_argument("--since", metavar="REF", help="scan files changed since a git ref, e.g. HEAD~1")
    ap.add_argument("--scaffold", action="store_true", help="also fail on leftover template placeholders")
    ap.add_argument("--self", dest="self_check", action="store_true", help="check this skill package")
    args = ap.parse_args()

    if args.self_check:
        fails, warns = scan_self()
    else:
        if not (args.paths or args.changed or args.since):
            ap.error("give file paths, --changed, --since REF, or --self")
        files = collect(args)
        print("scanned %d file(s)" % len(files))
        fails, warns = scan_project(files, args.scaffold)

    for path, n, rule, msg in warns:
        print("WARN %s:%s [%s] %s" % (path, n, rule, msg))
    for path, n, rule, msg in fails:
        print("FAIL %s:%s [%s] %s" % (path, n, rule, msg))
    if fails:
        print("rules scan: %d failure(s), %d warning(s)" % (len(fails), len(warns)))
        return 1
    print("rules scan: clean" + (" (%d warning(s))" % len(warns) if warns else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
