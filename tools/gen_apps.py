"""Generate the Tunako app logos.

Every app mark is the Tunako plane (Invoicerr's rounded square: side 320, radius 72, centred on
256,256 in a 512 box) cut along the two Tunako faults, 19.3 degrees off the axes. Pieces are
rectangles in the rotated frame, 24 units apart, so every cut is parallel to one of the two faults.
One piece, the one that says what the app does, takes the app's colour and slides 28 units along a
fault, as the coral piece of the Tunako mark does. Usage:

    pip install fonttools brotli
    python3 gen_apps.py <out dir> <IBM Plex Sans Bold woff2> <IBM Plex Sans Regular woff2>
"""
import math
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

PLANE = "M168 96H344A72 72 0 0 1 416 168V344A72 72 0 0 1 344 416H168A72 72 0 0 1 96 344V168A72 72 0 0 1 168 96Z"
ANG = 19.3
B = 1000  # far enough to be outside the plane in every direction
G = 12  # half of the 24-unit gap between pieces
S = 28  # slide of the app's piece, as in the Tunako mark
INK, ECUME = "#0f1f2a", "#ebeff2"
COLOURS = {"corail": "#e26943", "algue": "#00a086", "sable": "#c97d00", "anemone": "#c861ad"}


def R(u0, u1, v0, v1):
    """A rectangle in the rotated frame, as (u0, u1, v0, v1)."""
    return (u0, u1, v0, v1)


# Each app: colour family, then pieces as (rects, is_accent, slide (du, dv) in the rotated frame).
APPS = {
    "chat": ("corail", "Chat", [
        ([R(-B, B, G, B)], False, (0, 0)),
        ([R(-B, B, -B, -G)], True, (-S, 0)),  # two messages: the other person's slides to its side
    ]),
    "mail": ("corail", "Mail", [
        ([R(-B, B, -50 + G, B)], False, (0, 0)),
        ([R(-B, B, -B, -50 - G)], True, (0, -S)),  # the envelope flap lifts
    ]),
    "ai": ("corail", "AI", [
        ([R(-B, 44 - G, -B, -44 - G)], False, (0, 0)),
        ([R(44 + G, B, -B, 44 - G)], False, (0, 0)),
        ([R(-44 + G, B, 44 + G, B)], False, (0, 0)),
        ([R(-B, -44 - G, -44 + G, B)], False, (0, 0)),
        ([R(-44 + G, 44 - G, -44 + G, 44 - G)], True, (0, 0)),  # the spark at the centre of a pinwheel
    ]),
    "docs": ("algue", "Docs", [
        ([R(-60 + G, B, -B, 40 - G)], False, (0, 0)),
        ([R(-60 + G, B, 40 + G, B)], False, (0, 0)),
        ([R(-B, -60 - G, -B, B)], True, (0, -S)),  # the bookmark ribbon rises
    ]),
    "notes": ("algue", "Notes", [
        ([R(-B, 10 - G, -B, B), R(-B, B, -B, 10 - G)], False, (0, 0)),
        ([R(10 + G, B, 10 + G, B)], True, (0, S)),  # the sticky note peels off its corner
    ]),
    "drive": ("algue", "Drive", [
        ([R(-B, B, -B, -55 - G)], False, (0, 0)),
        ([R(-B, B, 55 + G, B)], False, (0, 0)),
        ([R(-B, B, -55 + G, 55 - G)], True, (S, 0)),  # the drawer pulls out
    ]),
    "tasks": ("sable", "Tasks", [
        ([R(-55 + G, B, -B, -G)], False, (0, 0)),
        ([R(-B, -55 - G, G, B)], False, (0, 0)),
        ([R(-55 + G, B, G, B)], False, (0, 0)),
        ([R(-B, -55 - G, -B, -G)], True, (-S, 0)),  # the first box, ticked, steps out
    ]),
    "home": ("sable", "Home", [
        ([R(a0, a1, b0, b1)], False, (0, 0))
        for (a0, a1) in ((-B, -55 - G), (-55 + G, 55 - G), (55 + G, B))
        for (b0, b1) in ((-B, -55 - G), (-55 + G, 55 - G), (55 + G, B))
        if not (a0 == -B and b0 == -B)
    ] + [([R(-B, -55 - G, -B, -55 - G)], True, (0, -S))]),  # the launcher's first tile lifts
    "expenses": ("sable", "Expenses", [
        ([R(-B, 55 - G, -B, B)], False, (0, 0)),
        ([R(55 + G, B, -B, B)], True, (0, S)),  # the receipt prints down
    ]),
    "crm": ("corail", "CRM", [
        ([R(-B, -75 - G, -B, B)], False, (0, 0)),
        ([R(-75 + G, -G, -B, B)], False, (0, 0)),
        ([R(G, 75 - G, -B, B)], False, (0, 0)),
        ([R(75 + G, B, -B, B)], True, (0, -S)),  # the last stage of the pipeline, the deal won, rises
    ]),
    "forms": ("sable", "Forms", [
        ([R(-B, -40 - G, -B, -55 - G)], False, (0, 0)),
        ([R(-40 + G, B, -B, -55 - G)], False, (0, 0)),
        ([R(-B, -40 - G, -55 + G, 55 - G)], False, (0, 0)),
        ([R(-B, -40 - G, 55 + G, B)], False, (0, 0)),
        ([R(-40 + G, B, 55 + G, B)], False, (0, 0)),
        ([R(-40 + G, B, -55 + G, 55 - G)], True, (S, 0)),  # labels and fields; the field being filled slides out
    ]),
    "sign": ("anemone", "Sign", [
        ([R(-B, B, -B, 70 - G)], False, (0, 0)),
        ([R(-B, B, 70 + G, B)], True, (S, 0)),  # the signature line under the document
    ]),
    "people": ("anemone", "People", [
        ([R(-B, -55 - G, -B, B)], False, (0, 0)),
        ([R(55 + G, B, -B, B)], False, (0, 0)),
        ([R(-55 + G, 55 - G, -B, B)], True, (0, -S)),  # one person steps forward
    ]),
    "vault": ("anemone", "Vault", [
        ([R(-B, B, -B, -70 - G), R(-B, B, 70 + G, B), R(-B, -70 - G, -B, B), R(70 + G, B, -B, B)], False, (0, 0)),
        ([R(-70 + G, 70 - G, -70 + G, 70 - G)], True, (0, 0)),  # the door inside the frame
    ]),
    "id": ("anemone", "ID", [
        ([R(-30 + G, B, -B, B)], False, (0, 0)),
        ([R(-B, -30 - G, -B, -60 - G)], False, (0, 0)),
        ([R(-B, -30 - G, 60 + G, B)], False, (0, 0)),
        ([R(-B, -30 - G, -60 + G, 60 - G)], True, (-S, 0)),  # the photo on the badge
    ]),
    "devices": ("anemone", "Devices", [
        ([R(-B, 40 - G, -B, 50 - G)], False, (0, 0)),
        ([R(-B, B, 50 + G, B)], False, (0, 0)),
        ([R(40 + G, B, -B, 50 - G)], True, (0, -S)),  # a laptop and a phone; the phone checks in
    ]),
}


def screen(du, dv):
    a = math.radians(ANG)
    return du * math.cos(a) - dv * math.sin(a), du * math.sin(a) + dv * math.cos(a)


def mark(uid, pieces, ink, accent, tx=0.0, ty=0.0, scale=1.0):
    defs, body = [], []
    for i, (rects, is_accent, (du, dv)) in enumerate(pieces):
        cid = f"{uid}-{i}"
        rs = "".join(f'<rect x="{u0}" y="{v0}" width="{u1 - u0}" height="{v1 - v0}"/>' for (u0, u1, v0, v1) in rects)
        defs.append(f'<clipPath id="{cid}" transform="translate(256 256) rotate({ANG})">{rs}</clipPath>')
        sx, sy = screen(du, dv)
        shift = f' transform="translate({sx:.3f} {sy:.3f})"' if (du or dv) else ""
        fill = accent if is_accent else ink
        body.append(f'<g{shift}><path d="{PLANE}" fill="{fill}" clip-path="url(#{cid})"/></g>')
    t = f' transform="translate({tx:.4f} {ty:.4f}) scale({scale})"' if (tx or ty or scale != 1.0) else ""
    return f'<g{t}><defs>{"".join(defs)}</defs>{"".join(body)}</g>'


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


def extent(pieces):
    """Top of the mark in plane units, counting the slide of a piece that lifts."""
    lift = max((-(screen(du, dv)[1]) for _, _, (du, dv) in pieces), default=0)
    reach = max((screen(du, dv)[0] for _, _, (du, dv) in pieces), default=0)
    drop = max((screen(du, dv)[1] for _, _, (du, dv) in pieces), default=0)
    left = max((-screen(du, dv)[0] for _, _, (du, dv) in pieces), default=0)
    return 96 - max(lift, 0), 416 + max(drop, 0), 96 - max(left, 0), 416 + max(reach, 0)


def svg(view, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" fill="none">{inner}</svg>\n'


def main(out, bold, regular):
    os.makedirs(out, exist_ok=True)
    word_tunako, adv_tunako = text_path(bold, "Tunako ")
    for app, (family, name, pieces) in APPS.items():
        accent = COLOURS[family]
        top, bot, left, right = extent(pieces)
        # the mark alone, padded so a sliding piece stays inside the box
        pad = 28
        view = f"{left - pad:.1f} {top - pad:.1f} {right - left + 2 * pad:.1f} {bot - top + 2 * pad:.1f}"
        files = {
            f"{app}-mark.svg": svg(view, mark(f"{app}-m", pieces, INK, accent)),
            f"{app}-mark-dark.svg": svg(view, mark(f"{app}-d", pieces, ECUME, accent)),
            f"{app}-mark-ink.svg": svg(view, mark(f"{app}-i", pieces, INK, INK)),
            f"{app}-icon.svg": svg("0 0 512 512", f'<rect width="512" height="512" rx="114.176" fill="{accent}"/>'
                                   + mark(f"{app}-c", pieces, INK, INK, 37.5421, 66.9855, 0.8236)),
        }
        # lockup "Tunako <App>": Tunako in Bold, the app in Regular, cap band centred on the mark
        word_app, adv_app = text_path(regular, name, adv_tunako)
        cap, s_txt, s_mark, p = 698, 0.0408, 0.0977, 1.6208
        optical = ((96 + 416) / 2 + (top + bot) / 2) / 2
        mark_ty = p - top * s_mark
        mark_tx = p - left * s_mark
        baseline = mark_ty + optical * s_mark + cap * s_txt / 2
        height = mark_ty + bot * s_mark + p
        tx = mark_tx + right * s_mark + 0.33 * cap * s_txt
        width = tx + adv_app * s_txt + 2.3
        for suffix, ink in (("", INK), ("-dark", ECUME)):
            inner = mark(f"{app}-f{suffix}", pieces, ink, accent, mark_tx, mark_ty, s_mark) + \
                f'<g transform="translate({tx:.4f} {baseline:.4f}) scale({s_txt})" fill="{ink}"><path d="{word_tunako} {word_app}"/></g>'
            files[f"{app}-full{suffix}.svg"] = svg(f"0 0 {width:.4f} {height:.4f}", inner)
        for k, v in files.items():
            with open(os.path.join(out, k), "w") as fh:
                fh.write(v)
    print(f"{len(APPS)} apps, {len(APPS) * 6} files in {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
