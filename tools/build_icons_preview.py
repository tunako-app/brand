"""Build previews/app-icons.html: old and new app icons side by side, self-contained.

The old icons are read from git (`git show origin/main:logos/apps/<app>-icon.svg`), the new ones
from logos/apps/. Each icon is defined once as an inline SVG <symbol> and drawn with <use>, so the
page makes no external request.

Usage: python3 build_icons_preview.py <repo root>
"""
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from gen_apps import APPS, COLOURS  # noqa: E402

SIZES = (16, 24, 32, 48, 96)
FAMILIES = [("Talk", "corail"), ("Create", "algue"), ("Organise", "sable"), ("Run", "anemone")]


def symbol(sid, svg):
    """Turn a standalone icon SVG into a <symbol>, namespacing its ids so nothing collides."""
    ns = sid + "-"
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{ns}{m.group(1)}"', svg)
    svg = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{ns}{m.group(1)})", svg)
    m = re.search(r'viewBox="([^"]+)"', svg)
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg.strip())
    return f'<symbol id="{sid}" viewBox="{m.group(1)}">{inner}</symbol>'


def use(sid, px):
    return f'<svg width="{px}" height="{px}" aria-hidden="true"><use href="#{sid}"/></svg>'


def main(root):
    syms, order = [], list(APPS)
    for app in order:
        old = subprocess.check_output(["git", "-C", root, "show", f"origin/main:logos/apps/{app}-icon.svg"], text=True)
        new = open(f"{root}/logos/apps/{app}-icon.svg").read()
        syms += [symbol(f"old-{app}", old), symbol(f"new-{app}", new)]

    switcher = []
    for fam, col in FAMILIES:
        cells = "".join(
            f'<div class="app">{use(f"new-{a}", 64)}<span>{APPS[a][1]}</span></div>'
            for a in order if APPS[a][0] == col)
        switcher.append(f'<div class="fam"><h3>{fam}</h3>{cells}</div>')

    rows = []
    for a in order:
        cells = ""
        for ground in ("light", "dark"):
            for kind, label in (("old", "before"), ("new", "after")):
                icons = "".join(f'<figure>{use(f"{kind}-{a}", s)}<figcaption>{s}</figcaption></figure>' for s in SIZES)
                cells += f'<div class="cell {ground}"><b>{label}</b><div class="sizes">{icons}</div></div>'
        rows.append(f'<section><h2>{APPS[a][1]}</h2><div class="grid">{cells}</div></section>')

    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Tunako app icons: before and after</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{{margin:0;font:16px/1.4 "IBM Plex Sans",system-ui,sans-serif;background:#f3f6f8;color:#0f1f2a}}
main{{max-width:1180px;margin:0 auto;padding:32px 24px 64px}}
h1{{font-size:28px;margin:0 0 4px}} p{{margin:0 0 24px;color:#3a4a55}}
.switcher{{display:flex;gap:32px;background:#fff;padding:24px;border-radius:16px;margin-bottom:40px;flex-wrap:wrap}}
.fam{{display:flex;flex-direction:column;gap:16px;min-width:120px}} .fam h3{{margin:0;font-size:14px;color:#3a4a55}}
.app{{display:flex;align-items:center;gap:12px}} .app span{{font-size:15px}}
section{{margin-bottom:28px}} h2{{font-size:18px;margin:0 0 8px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.cell{{padding:12px 16px;border-radius:12px;display:flex;flex-direction:column;gap:8px}}
.cell b{{font-size:12px;font-weight:600;opacity:.7;text-transform:uppercase;letter-spacing:.06em}}
.light{{background:#fff}} .dark{{background:#16222b;color:#ebeff2}}
.sizes{{display:flex;align-items:flex-end;gap:20px}} figure{{margin:0;text-align:center}}
figcaption{{font-size:11px;opacity:.6;margin-top:4px}}
</style></head><body><main>
<h1>Tunako app icons: before and after</h1>
<p>Sixteen apps. Left of each pair: the cut-plane icons from main. Right: the pictograms. Sizes 16, 24, 32, 48 and 96 px, on a light and a dark ground.</p>
<div class="switcher">{"".join(switcher)}</div>
<svg width="0" height="0" style="position:absolute"><defs>{"".join(syms)}</defs></svg>
{"".join(rows)}
</main></body></html>
"""
    open(f"{root}/previews/app-icons.html", "w").write(html)
    print("previews/app-icons.html", len(html) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
