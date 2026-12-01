"""
project-studio layer check (backend mode gate): business rules must not import the UI,
the web framework, or a database client, and UI code must not reach the database directly.

Cross-platform: Python 3.8+, standard library only. Same command on Windows, Linux and macOS.

The rules live in a JSON file at the project root (default `.layers.json`), so the project
keeps enforcing its own boundaries after the session that wrote them ends:

  {
    "rules": [
      {
        "name": "core stays pure",
        "why": "Business rules must survive a UI or database change.",
        "paths": ["src/core"],
        "except": ["**/*.test.ts"],
        "forbid": ["next", "react", "@supabase/"],
        "forbid_match": ["(^|/)adapters/"],
        "forbid_text": ["\\\\bDB::"]
      }
    ]
  }

  paths         folders or glob patterns (relative to the project root) the rule applies to
  except        glob patterns inside those paths that the rule skips
  forbid        import prefixes: "next" matches next, next/server and next.config, not nextra;
                a prefix ending in / . or a backslash matches anything that starts with it
  forbid_match  regular expressions searched in each import specifier
  forbid_text   regular expressions searched in each code line (for facades such as DB::)

Imports are read from JavaScript and TypeScript (import, export from, require, dynamic
import), PHP (use), C# (using) and Python (import, from import). Comment lines are skipped.

Usage:
  python layer_check.py                       # check with .layers.json in the current folder
  python layer_check.py --config path.json    # another rules file
  python layer_check.py --root path           # another project root
  python layer_check.py --init nextjs         # write a starter .layers.json (nextjs, laravel, dotnet)

Exit code 0 when clean, 1 on any violation, 2 on a usage or config error.
Use python3 on Linux and macOS if python is not on PATH.
"""

import argparse
import fnmatch
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", "graphify-out", ".code-review-graph", ".next", ".git", ".worktrees",
             "dist", "build", "out", "vendor", "bin", "obj", "__pycache__", ".audit", "storage"}
CODE_EXT = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".php", ".cs", ".py"}

JS_IMPORT = re.compile(
    r"""(?:\bimport\s+(?:type\s+)?(?:[^'";]*?\s+from\s+)?"""
    r"""|\bexport\s+[^'";]*?\s+from\s+"""
    r"""|\brequire\(\s*"""
    r"""|\bimport\(\s*)['"]([^'"\n]+)['"]""")
JS_BLOCK_COMMENT = re.compile(r"/\*.*?\*/", re.S)
PHP_USE = re.compile(r"^[ \t]*use[ \t]+(?:function[ \t]+|const[ \t]+)?\\?([A-Za-z0-9_\\]+)", re.M)
CS_USING = re.compile(r"^[ \t]*(?:global[ \t]+)?using[ \t]+(?:static[ \t]+)?(?:\w+[ \t]*=[ \t]*)?([A-Za-z0-9_.]+)[ \t]*;", re.M)
PY_IMPORT = re.compile(r"^[ \t]*(?:from[ \t]+([\w.]+)[ \t]+import|import[ \t]+([\w.]+))", re.M)
COMMENT_LINE = re.compile(r"^\s*(?://|#|\*|/\*)")

STARTERS = {
    "nextjs": {
        "rules": [
            {
                "name": "core stays pure",
                "why": "Domain and use cases must not depend on the UI, Next.js or a database, so a redesign or a database move does not touch business rules.",
                "paths": ["src/core"],
                "forbid": ["next", "react", "react-dom", "@supabase/", "pg", "mssql", "tedious",
                           "@prisma/", "drizzle-orm", "kysely", "@/app", "@/components", "@/adapters"],
                "forbid_match": ["(^|/)adapters/", "(^|/)app/", "(^|/)components/"]
            },
            {
                "name": "UI never reaches the database",
                "why": "Pages, components, Server Actions and Route Handlers call use cases; only adapters talk to the database.",
                "paths": ["src/app", "src/components"],
                "forbid": ["@supabase/supabase-js", "@supabase/ssr", "pg", "mssql", "tedious",
                           "@prisma/client", "drizzle-orm", "kysely"],
                "forbid_match": ["(^|/)adapters/"]
            }
        ]
    },
    "laravel": {
        "rules": [
            {
                "name": "core stays pure",
                "why": "Domain and use cases must not depend on HTTP, facades, Eloquent or a database, so a redesign or a database move does not touch business rules.",
                "paths": ["app/Domain", "app/Application"],
                "forbid": ["Illuminate\\Http", "Illuminate\\Support\\Facades", "Illuminate\\Database",
                           "App\\Http", "App\\Infrastructure", "App\\Models"],
                "forbid_text": ["\\bDB::", "\\bRequest::", "\\bAuth::", "\\bStorage::", "\\bMail::",
                                "\\brequest\\(", "\\bauth\\("]
            },
            {
                "name": "controllers call use cases",
                "why": "Controllers translate HTTP to use-case input and back; queries live in adapters. In Untangle, list each migrated controller here as its slice lands.",
                "paths": ["app/Http"],
                "forbid": ["Illuminate\\Support\\Facades\\DB", "App\\Infrastructure"],
                "forbid_text": ["\\bDB::"]
            }
        ]
    },
    "dotnet": {
        "rules": [
            {
                "name": "core stays pure",
                "why": "Domain and Application must not depend on ASP.NET Core, EF Core or a SQL client, so a redesign or a database move does not touch business rules.",
                "paths": ["src/*.Domain", "src/*.Application"],
                "forbid": ["Microsoft.AspNetCore", "Microsoft.EntityFrameworkCore", "Microsoft.Data.SqlClient",
                           "System.Data.SqlClient", "Dapper", "Npgsql", "Supabase"],
                "forbid_match": ["\\.Infrastructure(\\.|$)", "\\.Web(\\.|$)", "\\.Api(\\.|$)"]
            },
            {
                "name": "endpoints call use cases",
                "why": "Controllers and endpoints call Application use cases; only Infrastructure talks to the database. Program.cs is the composition root.",
                "paths": ["src/*.Web", "src/*.Api"],
                "except": ["**/Program.cs"],
                "forbid": ["Microsoft.EntityFrameworkCore", "Microsoft.Data.SqlClient", "System.Data.SqlClient",
                           "Dapper", "Npgsql"]
            }
        ]
    },
}


def rel_posix(path, root):
    return os.path.relpath(path, root).replace("\\", "/")


def path_matches(rel, pattern):
    pattern = pattern.replace("\\", "/").strip("/")
    return (rel == pattern or rel.startswith(pattern + "/")
            or fnmatch.fnmatch(rel, pattern) or fnmatch.fnmatch(rel, pattern + "/*"))


def prefix_matches(module, prefix):
    module = module.lstrip("\\")
    if module == prefix:
        return True
    if not module.startswith(prefix):
        return False
    return prefix[-1] in "/.\\" or module[len(prefix)] in "/.\\"


def imports(text, ext):
    """Yield (line number, module) for every import in a source file."""
    if ext in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"):
        clean = JS_BLOCK_COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)
        clean = "\n".join("" if line.lstrip().startswith("//") else line for line in clean.split("\n"))
        pattern = JS_IMPORT
    elif ext == ".php":
        clean, pattern = text, PHP_USE
    elif ext == ".cs":
        clean, pattern = text, CS_USING
    else:
        clean, pattern = text, PY_IMPORT
    for m in pattern.finditer(clean):
        module = next(g for g in m.groups() if g)
        yield clean.count("\n", 0, m.start()) + 1, module


def load_rules(config):
    try:
        with open(config, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        sys.stderr.write("layer_check: %s not found. Write a starter with --init nextjs|laravel|dotnet\n" % config)
        sys.exit(2)
    except ValueError as e:
        sys.stderr.write("layer_check: %s is not valid JSON: %s\n" % (config, e))
        sys.exit(2)
    rules = data.get("rules") if isinstance(data, dict) else None
    if not isinstance(rules, list) or not rules:
        sys.stderr.write("layer_check: %s has no \"rules\" list\n" % config)
        sys.exit(2)
    for i, r in enumerate(rules):
        if not r.get("paths"):
            sys.stderr.write("layer_check: rule %d (%s) has no paths\n" % (i + 1, r.get("name", "?")))
            sys.exit(2)
        try:
            r["_match"] = [re.compile(p) for p in r.get("forbid_match", [])]
            r["_text"] = [re.compile(p) for p in r.get("forbid_text", [])]
        except re.error as e:
            sys.stderr.write("layer_check: rule %d (%s) has a bad pattern: %s\n" % (i + 1, r.get("name", "?"), e))
            sys.exit(2)
    return rules


def code_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for f in sorted(filenames):
            if os.path.splitext(f)[1].lower() in CODE_EXT:
                yield os.path.join(dirpath, f)


def check(root, rules):
    fails, scanned, covered = [], 0, set()
    for path in code_files(root):
        rel = rel_posix(path, root)
        active = [r for r in rules
                  if any(path_matches(rel, p) for p in r["paths"])
                  and not any(path_matches(rel, p) for p in r.get("except", []))]
        if not active:
            continue
        scanned += 1
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        ext = os.path.splitext(path)[1].lower()
        found = list(imports(text, ext))
        lines = text.splitlines()
        for r in active:
            covered.add(r.get("name", "?"))
            for n, module in found:
                hit = next((p for p in r.get("forbid", []) if prefix_matches(module, p)), None)
                if hit is None:
                    hit = next((p.pattern for p in r["_match"] if p.search(module)), None)
                if hit is not None:
                    fails.append((rel, n, r.get("name", "?"), "imports %s (forbidden: %s)" % (module, hit)))
            for n, line in enumerate(lines, 1):
                if COMMENT_LINE.match(line):
                    continue
                for p in r["_text"]:
                    if p.search(line):
                        fails.append((rel, n, r.get("name", "?"), "uses %s: %s" % (p.pattern, line.strip()[:100])))
                        break
    return fails, scanned, covered


def write_starter(stack, config):
    if os.path.exists(config):
        sys.stderr.write("layer_check: %s already exists; not overwriting it\n" % config)
        return 2
    with open(config, "w", encoding="utf-8", newline="\n") as f:
        json.dump(STARTERS[stack], f, indent=2)
        f.write("\n")
    print("wrote %s (%s starter). Edit paths to match the project's folders." % (config, stack))
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="project-studio layer check")
    ap.add_argument("--root", default=".", help="project root (default: current folder)")
    ap.add_argument("--config", help="rules file (default: <root>/.layers.json)")
    ap.add_argument("--init", choices=sorted(STARTERS), help="write a starter rules file and exit")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    config = args.config or os.path.join(root, ".layers.json")

    if args.init:
        return write_starter(args.init, config)

    rules = load_rules(config)
    fails, scanned, covered = check(root, rules)
    print("checked %d file(s) against %d rule(s)" % (scanned, len(rules)))
    for r in rules:
        if r.get("name", "?") not in covered:
            print("WARN rule '%s' matched no files; check its paths" % r.get("name", "?"))
    for rel, n, rule, msg in fails:
        print("FAIL %s:%s [%s] %s" % (rel, n, rule, msg))
    if fails:
        print("layer check: %d violation(s)" % len(fails))
        return 1
    print("layer check: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
