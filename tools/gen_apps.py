"""Generate the Tunako app logos.

Every app is one pictogram that says what the app does, drawn here by hand (no icon set is used or
copied). Rules shared by the sixteen, so they read as one family:

  * Construction: solid shapes, or outlines drawn with ONE stroke width (W = 32, round caps and
    joins). No feature is thinner than 24 units (0.75 px at 16 px), and a knocked-out detail is 24
    or more. Corners are rounded at 24 (small details 16).
  * Grid: coordinates are multiples of 8, relative to the tile centre (0,0), y down. 32 units is one
    pixel at 16 px, so the main edges are placed on multiples of 16 to stay crisp at 16 and 32 px.
  * Size and centring: the glyph fits a 304 unit box at most (59 % of the 512 tile). Each glyph is
    centred by its own bounding box; the `shift` of each app is the measured correction, and
    tools/check_centering.py renders every icon and fails above 1 % of the tile on either axis.
  * Colour: ink (#0f1f2a) everywhere, plus ONE accent part in the family colour on the mark files
    (the part that carries the meaning: the flap, the tick, the shackle...). In the tile icon the whole
    glyph is ink on the family colour, because ink on that colour is the one contrast pair we ship.
  * Fault: the 19.3 degree fault of the Tunako mark survives only as the tilt of the Sign pen.
    Clarity wins over the old cut-plane rule.
  * Gaps between overlapping parts are real gaps (an SVG mask), so the marks work on any ground.

Usage:

    pip install fonttools brotli
    python3 gen_apps.py <out dir> <IBM Plex Sans Bold woff2> <IBM Plex Sans Regular woff2>
"""
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ANG = 19.3  # the Tunako fault, used by the Sign pen only
W = 32  # the one stroke width
INK, ECUME = "#0f1f2a", "#ebeff2"
COLOURS = {"corail": "#e26943", "algue": "#00a086", "sable": "#c97d00", "anemone": "#c861ad"}
TILE_R = 114.176
VIEW = "88 88 336 336"  # the mark files: a 336 square around the 304 glyph box, centred on 256


# ---- drawing helpers (strings; COL is replaced by the part colour, KK is a mask cut) -------------
def F(d, extra=""):
    return f'<path d="{d}" fill="COL"{extra}/>'


def S(d, w=W):
    return f'<path d="{d}" fill="none" stroke="COL" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def K(d, grow=0, tf=""):
    """A cut: removes this shape (grown by `grow` units all round) from the part it belongs to."""
    t = f' transform="{tf}"' if tf else ""
    s = f' stroke="#000" stroke-width="{2 * grow}" stroke-linejoin="round"' if grow else ""
    return f'<path d="{d}" fill="#000"{s}{t}/>'


def KS(d, w=24):
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def rr(x0, y0, x1, y1, r=24):
    return (f"M{x0 + r},{y0}H{x1 - r}A{r},{r} 0 0 1 {x1},{y0 + r}V{y1 - r}A{r},{r} 0 0 1 {x1 - r},{y1}"
            f"H{x0 + r}A{r},{r} 0 0 1 {x0},{y1 - r}V{y0 + r}A{r},{r} 0 0 1 {x0 + r},{y0}Z")


def ol(x0, y0, x1, y1, r=32):
    """Outline rounded rectangle given by its OUTER box (the stroke sits inside it)."""
    h = W // 2
    return rr(x0 + h, y0 + h, x1 - h, y1 - h, max(r - h, 0))


def disc(cx, cy, r):
    return f"M{cx - r},{cy}a{r},{r} 0 1 0 {2 * r},0a{r},{r} 0 1 0 {-2 * r},0Z"


def star(cx, cy, r, k):
    """Four-point spark: concave sides pulled towards the centre by k."""
    return (f"M{cx},{cy - r}Q{cx + k},{cy - k} {cx + r},{cy}Q{cx + k},{cy + k} {cx},{cy + r}"
            f"Q{cx - k},{cy + k} {cx - r},{cy}Q{cx - k},{cy - k} {cx},{cy - r}Z")


def person(cx, top, head_r, body_w, body_h):
    """A bust: round head over rounded shoulders; `top` is the top of the head."""
    hy = top + head_r
    sy = top + 2 * head_r + 16
    r = min(body_w // 2, 48)
    body = (f"M{cx - body_w // 2},{sy + body_h}V{sy + r}A{r},{r} 0 0 1 {cx - body_w // 2 + r},{sy}"
            f"H{cx + body_w // 2 - r}A{r},{r} 0 0 1 {cx + body_w // 2},{sy + r}V{sy + body_h}Z")
    return disc(cx, hy, head_r), body


# ---- the sixteen pictograms --------------------------------------------------------------------
# Each app: family, display name, parts [(svg, is_accent, [cuts])], shift (dx, dy) measured by
# tools/check_centering.py, and a one-line reason.
_pf_h, _pf_b = person(-40, -144, 48, 160, 144)
_cb_h, _cb_b = person(-72, -112, 44, 136, 136)
_pb_h, _pb_b = person(80, -136, 40, 128, 136)
_pencil = "M0,0L-28,-52V-150H28V-52Z"  # notes pencil, tip at 0,0
_folder = ("M-152,-104Q-152,-128 -128,-128H-40L0,-88H128Q152,-88 152,-64V112Q152,136 128,136H-128"
           "Q-152,136 -152,112Z")
_pen = "M0,0L-32,-72H32Z"  # sign nib, tip at 0,0, pointing down
_barrel = "M-32,-92H32V-188H-32Z"
_pen_tf = "translate(40 64) rotate(19.3)"

APPS = {
    "chat": ("corail", "Chat", [
        (F(rr(-152, -152, 32, -32, 32)) + F("M-120,-40L-72,-40L-120,12Z"), False, []),
        (F(rr(-32, -8, 152, 112, 32)) + F("M120,104L72,104L120,152Z"), True, []),
    ], (0, 0)),
    "mail": ("corail", "Mail", [
        (S(rr(-136, -88, 136, 88, 16)), False, []),
        (S("M-120,-72L0,24L120,-72"), True, []),
    ], (0, 0)),
    "crm": ("corail", "CRM", [
        (F(_cb_h) + F(_cb_b), False, []),
        (F(rr(20, 56, 56, 128, 12)) + F(rr(68, 0, 104, 128, 12)) + F(rr(116, -56, 152, 128, 12)), True, []),
    ], (-6, -8)),
    "ai": ("corail", "AI", [
        (F(star(-24, 24, 120, 22)), False, []),
        (F(star(88, -88, 60, 11)), True, []),
    ], (-2, 2)),
    "docs": ("algue", "Docs", [
        (S("M-96,-136H32L96,-72V136H-96Z") + S("M-48,-8H48") + S("M-48,56H48"), False, []),
        (S("M32,-136V-72H96"), True, []),
    ], (0, 0)),
    "notes": ("algue", "Notes", [
        (F(rr(-144, -144, 56, 104, 24)), False,
         [KS("M-96,-80H8", 32), KS("M-96,-16H8", 32), K(_pencil, 28, "translate(24 136) rotate(45)")]),
        (F(_pencil, ' transform="translate(24 136) rotate(45)"'), True, []),
    ], (-3, 4)),
    "drive": ("algue", "Drive", [
        (F(_folder), False, [K(rr(-200, 8, 200, 200, 0))]),
        (F(_folder), True, [K(rr(-200, -200, 200, 40, 0)), KS("M0,108V52", 24), KS("M-36,84L0,48L36,84", 24)]),
    ], (0, -4)),
    "tasks": ("sable", "Tasks", [
        (F(rr(-136, -32, -72, 32, 16)) + F(rr(-136, 64, -72, 128, 16))
         + S("M-24,-96H136") + S("M-24,0H104") + S("M-24,96H120"), False,
         [K(rr(-120, -16, -88, 16, 6)), K(rr(-120, 80, -88, 112, 6))]),
        (F(rr(-136, -128, -72, -64, 16)), True, [KS("M-118,-96L-107,-85L-90,-108", 14)]),
    ], (-8, 0)),
    "forms": ("sable", "Forms", [
        (S(rr(-120, -136, 120, 136, 24)) + S("M-64,-84H32") + F(disc(-56, 76, 28)), False, [K(disc(-56, 76, 10))]),
        (F(disc(-56, 0, 28)) + S("M0,0H64") + S("M0,76H64"), True, []),
    ], (0, 0)),
    "home": ("sable", "Home", [
        (F("M-96,136V-4L0,-89L96,-4V136H32V48H-32V136Z"), False, []),
        (S("M-136,-8L0,-128L136,-8"), True, []),
    ], (0, 4)),
    "expenses": ("sable", "Expenses", [
        (F("M-104,-152H104V96H-104Z"), False,
         [KS("M-56,-88H56", 32), KS("M-56,-24H56", 32), KS("M-56,40H8", 32)]),
        # the torn edge is drawn over the body (same ink in the tile), so the receipt has no seam
        (F("M-104,88H104V104L70,136L35,104L0,136L-35,104L-70,136L-104,104Z"), True, []),
    ], (0, 8)),
    "people": ("anemone", "People", [
        (F(_pf_h) + F(_pf_b), False, []),
        (F(_pb_h) + F(_pb_b), True, [K(_pf_h, 20), K(_pf_b, 20)]),
    ], (-12, 16)),
    "vault": ("anemone", "Vault", [
        (F(rr(-104, -8, 104, 136, 28)), False, [K(disc(0, 48, 24)), K("M-12,48H12V92H-12Z")]),
        (S("M-64,-8V-56A64,64 0 0 1 64,-56V-8"), True, []),
    ], (0, 0)),
    "id": ("anemone", "ID", [
        (S(rr(-136, -88, 136, 88, 16)) + F(disc(-72, -24, 28)) + F("M-112,64A40,40 0 0 1 -32,64Z"), False, []),
        (S("M16,-24H96") + S("M16,32H80"), True, []),
    ], (0, 0)),
    "devices": ("anemone", "Devices", [
        (S(rr(-136, -120, 16, 0, 16)) + F(rr(-152, 32, 48, 64, 16)), False, []),
        (F(rr(72, -72, 152, 64, 20)), True, []),
    ], (0, 36)),
    "sign": ("anemone", "Sign", [
        (S("M-136,120H136") + S("M-144,72C-120,8 -96,-40 -72,-24S-64,56 -32,48S8,24 40,64"), False,
         [K(_pen + _barrel, 18, _pen_tf)]),
        (F(_pen, f' transform="{_pen_tf}"') + F(_barrel, f' transform="{_pen_tf}"'), True, []),
    ], (4, -6)),
}


def glyph(uid, parts, ink, accent, shift):
    """The pictogram, centred on 0,0, as an SVG group with its masks."""
    defs, body = [], []
    for i, (svg, is_acc, cuts) in enumerate(parts):
        col = accent if is_acc else ink
        s = svg.replace("COL", col)
        if cuts:
            mid = f"{uid}-k{i}"
            defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-256" y="-256" width="512" height="512">'
                        f'<rect x="-256" y="-256" width="512" height="512" fill="#fff"/>{"".join(cuts)}</mask>')
            s = f'<g mask="url(#{mid})">{s}</g>'
        body.append(s)
    dx, dy, sc = (tuple(shift) + (1,))[:3]
    return f'<g transform="translate({256 + dx} {256 + dy}) scale({sc})"><defs>{"".join(defs)}</defs>{"".join(body)}</g>'


def text_path(font_file, text, x0=0):
    f = TTFont(font_file)
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    x, parts = x0, []
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        parts.append(pen.getCommands())
        x += hmtx[g][0]
    return " ".join(p for p in parts if p), x


def svg(view, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" fill="none">{inner}</svg>\n'


def wrap(g, tx, ty, s):
    return f'<g transform="translate({tx:.4f} {ty:.4f}) scale({s})">{g}</g>'


def main(out, bold, regular):
    os.makedirs(out, exist_ok=True)
    word_tunako, adv_tunako = text_path(bold, "Tunako ")
    for app, (family, name, parts, shift) in APPS.items():
        accent = COLOURS[family]
        files = {
            f"{app}-mark.svg": svg(VIEW, glyph(f"{app}-m", parts, INK, accent, shift)),
            f"{app}-mark-dark.svg": svg(VIEW, glyph(f"{app}-d", parts, ECUME, accent, shift)),
            f"{app}-mark-ink.svg": svg(VIEW, glyph(f"{app}-i", parts, INK, INK, shift)),
            f"{app}-icon.svg": svg("0 0 512 512", f'<rect width="512" height="512" rx="{TILE_R}" fill="{accent}"/>'
                                   + glyph(f"{app}-c", parts, INK, INK, shift)),
        }
        # lockup "Tunako <App>": Tunako in Bold, the app in Regular, cap band centred on the mark
        word_app, adv_app = text_path(regular, name, adv_tunako)
        cap, s_txt, s_mark, p = 698, 0.0408, 0.0977, 1.6208
        mark_tx = mark_ty = p - 88 * s_mark
        side = 336 * s_mark
        height = side + 2 * p
        baseline = mark_ty + 256 * s_mark + cap * s_txt / 2
        tx = p + side + 0.33 * cap * s_txt
        width = tx + adv_app * s_txt + 2.3
        for suffix, ink in (("", INK), ("-dark", ECUME)):
            inner = wrap(glyph(f"{app}-f{suffix}", parts, ink, accent, shift), mark_tx, mark_ty, s_mark) + \
                f'<g transform="translate({tx:.4f} {baseline:.4f}) scale({s_txt})" fill="{ink}"><path d="{word_tunako} {word_app}"/></g>'
            files[f"{app}-full{suffix}.svg"] = svg(f"0 0 {width:.4f} {height:.4f}", inner)
        for k, v in files.items():
            with open(os.path.join(out, k), "w") as fh:
                fh.write(v)
    print(f"{len(APPS)} apps, {len(APPS) * 6} files in {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
