"""
project-studio viewport audit (final batch of every UI mode).

Captures each route at 1440x900, 834x1112, and 390x844 and fails on:
  * a fixed or sticky header overlapping the first heading or first content block
  * two visible text boxes colliding (headings, paragraphs, buttons, labels, list items, cells)
  * text clipped by its own box (overflow hidden or clip, or an ellipsis, with larger content)
  * horizontal page scroll
  * em dash (U+2014) or en dash (U+2013) in rendered text, alt, aria-label, title, placeholder,
    the document title, or the meta description
  * gradients that use blue, indigo, violet, or purple hues (solid brand blues are allowed)
  * requests to any host other than the app's own (CDN scripts, styles, or fonts)
  * uncaught page errors
  * scroll drift: a box that only clips (overflow hidden) has been scrolled. scrollIntoView and
    focus() scroll every ancestor, including overflow-hidden frames, so a pane header or a sticky
    action bar slides out of place after a click. Fix with overflow: clip (not a scroll container).
  * a --bottom-bar element that does not sit at the bottom of the viewport
  * a --click step whose target is missing or not clickable

Interaction states: each --click NAME=STEP[;STEP...] reloads the route, runs the steps in order
(Playwright selectors: CSS, `text=Materials`, or `role=button[name="Materials"]`), then runs every
check above on that state and screenshots it. States opened by a click are where scroll drift,
clipped composers and stuck bars live, so audit each button that opens or expands something.
While any --click is given, requests other than GET, HEAD and OPTIONS are aborted so an audit of a
live app never writes data (--allow-writes turns the guard off).

Usage (dev server already running, or wrap with webapp-testing's with_server.py):
  python viewport_audit.py --route / --route /pricing [--base http://localhost:3000]
                           [--out .audit/project-studio] [--label after] [--ignore ".dev-toolbar"]
                           [--storage-state state.json]
                           [--click 'ticket=tbody tr' --click 'materials=tbody tr;role=button[name="Materials"]']
                           [--bottom-bar '[aria-label="Log work on this ticket"]']

--storage-state takes a Playwright storage state (cookies) for apps behind a sign-in.
Writes <out>/<label>/<slug>-<w>x<h>-first.png and -full.png, <slug>-<state>-<w>x<h>.png per click
state, plus report.json. Exit code 1 on any failure. Run once with --label before and once with
--label after to compare a redesign or refine.
Open every screenshot afterwards: geometry checks do not replace looking at the page.
Requires: pip install playwright && playwright install chromium
(Linux and macOS: use python3 / pip3 if python is not on PATH; on a bare Linux host,
 `playwright install --with-deps chromium` also installs the system libraries.)
"""

import argparse
import json
import os
import re
import sys
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

VIEWPORTS = [(1440, 900), (834, 1112), (390, 844)]

DRIFT = r"""
(args) => {
  const [ignoreSel, barSel] = args;
  const out = { scrollDrift: [], bottomBar: [] };
  const label = (el) => {
    const cls = el.className && typeof el.className === "string" ? "." + el.className.split(" ").filter(Boolean).slice(0, 3).join(".") : "";
    return `${el.tagName.toLowerCase()}${cls}`;
  };
  for (const el of document.body.querySelectorAll("*")) {
    if (el.scrollTop <= 0 && el.scrollLeft <= 0) continue;
    if (ignoreSel && el.closest(ignoreSel)) continue;
    const s = getComputedStyle(el);
    const ox = s.overflowX, oy = s.overflowY;
    const drifted = (el.scrollTop > 0 && oy === "hidden") || (el.scrollLeft > 0 && ox === "hidden");
    if (drifted) out.scrollDrift.push({ el: label(el), scrollTop: el.scrollTop, scrollLeft: el.scrollLeft, overflow: `${ox} ${oy}` });
  }
  if (barSel) {
    const vh = window.innerHeight;
    for (const el of document.querySelectorAll(barSel)) {
      const r = el.getBoundingClientRect();
      if (r.width < 2 || r.height < 2) continue;
      if (Math.abs(r.bottom - vh) > 2) out.bottomBar.push({ el: label(el), bottom: Math.round(r.bottom), viewportHeight: vh });
    }
  }
  return out;
}
"""

PROBE = r"""
(ignoreSel) => {
  const out = { headerOverlap: [], collisions: [], clipped: [], dashes: [], coolGradients: [], hScroll: false };
  const ignored = (el) => ignoreSel && el.closest(ignoreSel);
  const vis = (el) => {
    if (ignored(el)) return false;
    const s = getComputedStyle(el);
    if (s.visibility === "hidden" || s.display === "none" || Number(s.opacity) === 0) return false;
    if (el.closest('[aria-hidden="true"]')) return false;
    const r = el.getBoundingClientRect();
    return r.width > 1 && r.height > 1;
  };
  const label = (el) => {
    const t = (el.innerText || el.getAttribute("aria-label") || "").trim().replace(/\s+/g, " ").slice(0, 60);
    const cls = el.className && typeof el.className === "string" ? "." + el.className.split(" ").filter(Boolean).slice(0, 2).join(".") : "";
    return `${el.tagName.toLowerCase()}${cls} "${t}"`;
  };
  const doc = document.documentElement;
  out.hScroll = doc.scrollWidth > doc.clientWidth + 1;

  const main = document.querySelector("main") || document.body;
  const header = Array.from(document.querySelectorAll("header, nav, [role=banner]")).find((el) => {
    const p = getComputedStyle(el).position;
    return (p === "fixed" || p === "sticky") && vis(el);
  });
  const inChrome = (el) => (header && header.contains(el)) || el.closest("footer, [role=contentinfo], dialog");

  // 1. Fixed or sticky header overlapping the first heading and first content block (at scroll 0).
  if (header) {
    const n = header.getBoundingClientRect();
    const firsts = [main.querySelector("h1, h2"), main.querySelector("p, li, table, form")].filter(Boolean);
    for (const el of firsts) {
      if (!vis(el) || header.contains(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.top < n.bottom + 4 && r.bottom > n.top && r.left < n.right && r.right > n.left) {
        out.headerOverlap.push({ el: label(el), elTop: Math.round(r.top), headerBottom: Math.round(n.bottom) });
      }
    }
  }

  // 2. Text box collisions among visible text elements (skip ancestors and descendants).
  const sel = "h1,h2,h3,h4,h5,p,li,button,label,dt,dd,td,th,small,a";
  const texts = Array.from(main.querySelectorAll(sel)).filter((el) => vis(el) && !inChrome(el) && (el.innerText || "").trim());
  const rects = texts.map((el) => el.getBoundingClientRect());
  outer: for (let i = 0; i < texts.length; i++) {
    for (let j = i + 1; j < texts.length; j++) {
      const a = texts[i], b = texts[j];
      if (a.contains(b) || b.contains(a)) continue;
      const r1 = rects[i], r2 = rects[j];
      const ix = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
      const iy = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
      if (ix > 2 && iy > 2) out.collisions.push({ a: label(a), b: label(b), overlap: [Math.round(ix), Math.round(iy)] });
      if (out.collisions.length > 40) break outer;
    }
  }

  // 3. Clipped text: content larger than its box while overflow hides it.
  for (const el of main.querySelectorAll("h1,h2,h3,h4,h5,p,li,a,button,label,span,td,th,dd")) {
    if (!vis(el) || el.matches(".sr-only")) continue;
    const s = getComputedStyle(el);
    const hides = /hidden|clip/.test(s.overflow + s.overflowX + s.overflowY) || s.textOverflow === "ellipsis";
    if (!hides) continue;
    if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
      out.clipped.push({ el: label(el), scroll: [el.scrollWidth, el.scrollHeight], client: [el.clientWidth, el.clientHeight] });
    }
  }

  // 4. Em and en dashes in rendered text and text-bearing attributes.
  const dash = new RegExp("[" + String.fromCharCode(0x2013) + String.fromCharCode(0x2014) + "]");
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const v = walker.currentNode.nodeValue || "";
    if (dash.test(v) && walker.currentNode.parentElement?.closest("script, style, code, pre") == null) out.dashes.push(v.trim().slice(0, 80));
  }
  for (const el of document.querySelectorAll("[alt],[aria-label],[title],[placeholder]")) {
    for (const a of ["alt", "aria-label", "title", "placeholder"]) {
      const v = el.getAttribute(a);
      if (v && dash.test(v)) out.dashes.push(`${a}="${v.slice(0, 80)}"`);
    }
  }
  if (dash.test(document.title)) out.dashes.push(`<title> ${document.title}`);
  const desc = document.querySelector('meta[name="description"]')?.getAttribute("content") || "";
  if (dash.test(desc)) out.dashes.push(`meta description ${desc.slice(0, 80)}`);

  // 5. Gradients with cool hues (blue through purple): hue 190 to 300 with meaningful saturation.
  const hue = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const [r, g, b, a = 1] = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
    if (a < 0.05) return null;
    const R = r / 255, G = g / 255, B = b / 255;
    const max = Math.max(R, G, B), min = Math.min(R, G, B), d = max - min;
    const l = (max + min) / 2;
    const s = d === 0 ? 0 : d / (1 - Math.abs(2 * l - 1));
    if (s < 0.25 || d < 0.08) return null;
    let h = max === R ? ((G - B) / d) % 6 : max === G ? (B - R) / d + 2 : (R - G) / d + 4;
    return (h * 60 + 360) % 360;
  };
  for (const el of document.body.querySelectorAll("*")) {
    if (!vis(el)) continue;
    const s = getComputedStyle(el);
    const sources = [s.backgroundImage, s.borderImageSource, s.maskImage || ""];
    for (const val of sources) {
      if (!val || !/gradient/.test(val)) continue;
      const cool = (val.match(/rgba?\([^)]+\)/g) || []).find((c) => { const h = hue(c); return h !== null && h >= 190 && h <= 300; });
      if (cool) { out.coolGradients.push({ el: label(el), value: cool }); break; }
    }
    if (out.coolGradients.length > 20) break;
  }
  return out;
}
"""


KEYS = ("headerOverlap", "collisions", "clipped", "dashes", "coolGradients", "pageErrors",
        "externalRequests", "scrollDrift", "bottomBar", "clickErrors")


def audit_state(browser, args, route, slug, w, h, state_name, steps, out_dir, local_hosts):
    kw = {"viewport": {"width": w, "height": h}, "device_scale_factor": 1}
    if args.storage_state:
        kw["storage_state"] = args.storage_state
    ctx = browser.new_context(**kw)
    page = ctx.new_page()
    errors, external, blocked, click_errors = [], [], [], []
    page.on("pageerror", lambda e: errors.append(str(e)))

    def on_request(req):
        host = urlparse(req.url).hostname
        if host and host not in local_hosts and not req.url.startswith("data:"):
            external.append(req.url[:160])

    page.on("request", on_request)
    if args.click and not args.allow_writes:
        def guard(r):
            if r.request.method in ("GET", "HEAD", "OPTIONS"):
                r.continue_()
            else:
                blocked.append(f"{r.request.method} {r.request.url[:120]}")
                r.abort()
        page.route("**/*", guard)

    page.goto(args.base + route, wait_until="networkidle")
    page.evaluate("document.fonts && document.fonts.ready")
    page.wait_for_timeout(args.wait)
    for step in steps:
        try:
            page.locator(step).first.click(timeout=5000)
            page.wait_for_timeout(max(400, args.wait // 2))
        except Exception as e:  # missing or covered target is a finding, not a crash
            click_errors.append(f"{step}: {str(e).splitlines()[0][:160]}")
            break
    page.wait_for_timeout(600)  # let smooth scrolls settle before measuring drift

    if state_name == "load":
        first = os.path.join(out_dir, f"{slug}-{w}x{h}-first.png")
        full = os.path.join(out_dir, f"{slug}-{w}x{h}-full.png")
        page.screenshot(path=first)
        result = page.evaluate(PROBE, args.ignore or None)
        page.screenshot(path=full, full_page=True)
        shots = [first, full]
    else:
        shot = os.path.join(out_dir, f"{slug}-{state_name}-{w}x{h}.png")
        result = page.evaluate(PROBE, args.ignore or None)
        page.screenshot(path=shot)
        shots = [shot]
    result.update(page.evaluate(DRIFT, [args.ignore or None, args.bottom_bar or None]))
    result.update({
        "route": route,
        "state": state_name,
        "steps": steps,
        "viewport": f"{w}x{h}",
        "pageErrors": errors,
        "externalRequests": sorted(set(external)),
        "clickErrors": click_errors,
        "blockedWrites": blocked,
        "screenshots": shots,
    })
    bad = any(result[k] for k in KEYS) or result["hScroll"]
    result["pass"] = not bad
    ctx.close()
    return result, bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--route", action="append", required=True, help="route to audit; repeat for several")
    ap.add_argument("--base", default="http://localhost:3000")
    ap.add_argument("--out", default=os.path.join(os.getcwd(), ".audit", "project-studio"))
    ap.add_argument("--label", default="after", help="subfolder name, e.g. before or after")
    ap.add_argument("--ignore", default="", help="CSS selector for dev-only chrome to skip")
    ap.add_argument("--wait", type=int, default=1200, help="ms to wait after load for fonts and reveals")
    ap.add_argument("--storage-state", default=None, help="Playwright storage state JSON (signed-in cookies)")
    ap.add_argument("--click", action="append", default=[],
                    help="interaction state NAME=STEP[;STEP...]: each step is a Playwright selector clicked in order")
    ap.add_argument("--bottom-bar", default="", help="CSS selector of a bar that must sit at the viewport bottom")
    ap.add_argument("--allow-writes", action="store_true", help="do not abort non-GET requests during --click runs")
    args = ap.parse_args()

    out_dir = os.path.join(args.out, args.label)
    os.makedirs(out_dir, exist_ok=True)
    own_host = urlparse(args.base).hostname
    local_hosts = {own_host, "localhost", "127.0.0.1", "::1"}
    report = {"base": args.base, "label": args.label, "routes": []}
    failed = False

    states = [("load", [])]
    for spec in args.click:
        name, _, chain = spec.partition("=")
        if not chain:
            ap.error(f"--click needs NAME=STEP, got {spec!r}")
        states.append((re.sub(r"[^A-Za-z0-9._-]+", "-", name.strip()) or "click", [x.strip() for x in chain.split(";") if x.strip()]))

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for route in args.route:
            slug = re.sub(r"[^A-Za-z0-9._-]+", "-", route.strip("/")).strip("-") or "home"
            for w, h in VIEWPORTS:
                for state_name, steps in states:
                    result, bad = audit_state(browser, args, route, slug, w, h, state_name, steps, out_dir, local_hosts)
                    failed |= bad
                    report["routes"].append(result)
        browser.close()

    path = os.path.join(out_dir, "report.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    for v in report["routes"]:
        status = "PASS" if v["pass"] else "FAIL"
        state = "" if v["state"] == "load" else f" [{v['state']}]"
        print(f"[{status}] {v['route']}{state} {v['viewport']}  headerOverlap={len(v['headerOverlap'])} "
              f"collisions={len(v['collisions'])} clipped={len(v['clipped'])} dashes={len(v['dashes'])} "
              f"coolGradients={len(v['coolGradients'])} external={len(v['externalRequests'])} "
              f"hScroll={v['hScroll']} pageErrors={len(v['pageErrors'])} scrollDrift={len(v['scrollDrift'])} "
              f"bottomBar={len(v['bottomBar'])} clickErrors={len(v['clickErrors'])}")
        for d in v["scrollDrift"]:
            print(f"    scroll drift: {d['el']} scrollTop={d['scrollTop']} overflow={d['overflow']}")
        for c in v["clickErrors"]:
            print(f"    click error: {c}")
        if v["blockedWrites"]:
            print(f"    blocked writes: {len(v['blockedWrites'])}")
        for s in v["screenshots"]:
            print(f"    {s}")
    print(f"report: {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
