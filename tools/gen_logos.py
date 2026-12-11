"""Generate the Tunako logo SVGs into a directory.

Usage:
    pip install fonttools brotli
    python3 tools/gen_logos.py logos/ fonts/ibm-plex-sans-latin-700-normal.woff2

Arguments: the output directory (must exist), then the path to the IBM Plex Sans Bold
woff2 (the name is vectorised from it, so the SVGs need no font at runtime). Run from
the repository root; the 9 files it writes are the ones committed in logos/.
"""
"""Generate Tunako logo SVGs. The plane is Invoicerr's own rounded square (side 320, radius 72,
centered on 256,256 in a 512 box); the cuts reuse its 19.3 degree fault."""
import sys, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

PLANE = "M168 96H344A72 72 0 0 1 416 168V344A72 72 0 0 1 344 416H168A72 72 0 0 1 96 344V168A72 72 0 0 1 168 96Z"
ANG = 19.3
INK, ECUME, CORAIL = "#0f1f2a", "#ebeff2", "#e26943"

def mark_group(uid, fills, gap=24, slide=0.0, tx=0, ty=0, scale=1.0):
    """Four pieces of the plane, cut by two perpendicular faults through the centre.
    fills = (tl, tr, bl, br). slide moves the top-right piece outward along fault A."""
    h = gap / 2
    quads = {
        "tl": (-1000, -1000, 1000 - h, 1000 - h),
        "tr": (h, -1000, 1000 - h, 1000 - h),
        "bl": (-1000, h, 1000 - h, 1000 - h),
        "br": (h, h, 1000 - h, 1000 - h),
    }
    # fault A direction (pointing up along the cut), same vector Invoicerr's slide uses
    dx, dy = math.sin(math.radians(ANG)) * slide, -math.cos(math.radians(ANG)) * slide
    defs, body = [], []
    for (k, (x, y, w, hh)), fill in zip(quads.items(), fills):
        cid = f"tk-{k}-{uid}"
        defs.append(f'<clipPath id="{cid}" transform="translate(256 256) rotate({ANG})"><rect x="{x}" y="{y}" width="{w}" height="{hh}"/></clipPath>')
        shift = f' transform="translate({dx:.3f} {dy:.3f})"' if (k == "tr" and slide) else ""
        body.append(f'<g{shift}><path d="{PLANE}" fill="{fill}" clip-path="url(#{cid})"/></g>')
    t = f' transform="translate({tx} {ty}) scale({scale})"' if (tx or ty or scale != 1.0) else ""
    return f'<g{t}><defs>{"".join(defs)}</defs>{"".join(body)}</g>'

def wordmark_path(font, text="Tunako"):
    f = TTFont(font); gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f["hmtx"]
    x, parts = 0, []
    kern = {}
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        from fontTools.pens.transformPen import TransformPen
        tp = TransformPen(pen, (1, 0, 0, -1, x, 0))
        gs[g].draw(tp)
        parts.append(pen.getCommands())
        x += hmtx[g][0]
    bp = BoundsPen(gs); gs[cmap[ord("T")]].draw(bp)
    return " ".join(parts), x, f["head"].unitsPerEm

def svg(view, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" fill="none">{inner}</svg>\n'

if __name__ == "__main__":
    out, font = sys.argv[1], sys.argv[2]
    gap, slide = 24, 28
    two = (INK, CORAIL, INK, INK)
    files = {}
    files["tunako-mark.svg"] = svg("0 0 512 512", mark_group("m", two, gap, slide))
    files["tunako-mark-ink.svg"] = svg("0 0 512 512", mark_group("i", (INK,) * 4, gap, slide))
    files["tunako-mark-ecume.svg"] = svg("0 0 512 512", mark_group("e", (ECUME,) * 4, gap, slide))
    files["tunako-mark-dark.svg"] = svg("0 0 512 512", mark_group("d", (ECUME, CORAIL, ECUME, ECUME), gap, slide))
    # app icon: corail ground, ink mark, same tile radius as Invoicerr's icon (114.176 / 512)
    files["tunako-icon.svg"] = svg("0 0 512 512",
        f'<rect width="512" height="512" rx="114.176" fill="{CORAIL}"/>' + mark_group("c", (INK,) * 4, gap, slide, 37.5421, 66.9855, 0.8236))
    d, adv, upm = wordmark_path(font)
    # lockup: the name's cap band is centred on the mark's optical centre, i.e. halfway between the
    # plane's own centre and the centre of its bounding box (the slid coral piece pokes above the plane).
    cap = 698
    s_txt = 0.0408
    s_mark = 0.0977
    pad = 1.6208
    lift = slide * math.cos(math.radians(ANG))
    m_top, m_bot = 96 - lift, 416
    optical = ((96 + 416) / 2 + (m_top + m_bot) / 2) / 2
    mark_ty = pad - m_top * s_mark
    centre_y = mark_ty + optical * s_mark
    baseline = centre_y + cap * s_txt / 2
    height = mark_ty + m_bot * s_mark + pad
    mark_tx = pad - 96 * s_mark
    reach = slide * math.sin(math.radians(ANG))  # the coral piece also slides right
    tx = mark_tx + (416 + reach) * s_mark + 0.33 * cap * s_txt
    width = tx + adv * s_txt + 2.3
    for name, a, b in (("tunako-full.svg", two, INK), ("tunako-full-dark.svg", (ECUME, CORAIL, ECUME, ECUME), ECUME),
                       ("tunako-full-ink.svg", (INK,) * 4, INK)):
        inner = mark_group(name.split(".")[0], a, gap, slide, mark_tx, mark_ty, s_mark) + \
            f'<g transform="translate({tx:.4f} {baseline:.4f}) scale({s_txt})" fill="{b}"><path d="{d}"/></g>'
        files[name] = svg(f"0 0 {width:.4f} {height:.4f}", inner)
    files["tunako-wordmark.svg"] = svg(f"0 0 {adv*s_txt+4.6:.4f} 40", f'<g transform="translate(2.3 34.4231) scale({s_txt})" fill="{INK}"><path d="{d}"/></g>')
    import os
    for k, v in files.items():
        open(os.path.join(out, k), "w").write(v)
    print("\n".join(sorted(files)))
