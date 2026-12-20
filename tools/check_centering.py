"""Check that every app icon's glyph is centred in its tile and inside the safe area.

For each logos/apps/<app>-icon.svg this renders the icon at 512 px with headless Chrome, finds the
pixels that are closer to the ink (#0f1f2a) than to the tile colour, takes their bounding box and
reports its offset from the tile centre. Rules:

  * the offset of the bounding box centre is at most 1 % of the tile (5.12 px) on each axis;
  * the larger side of the box is between 50 % and 61 % of the tile (the same safe area for all);
  * there are no optical exceptions: no glyph here is a triangle or a shape whose weight is
    lopsided, so the plain bounding box is the measure. If one is added, give it its own
    documented correction instead of loosening the tolerance.

Usage: python3 check_centering.py <logos/apps dir> [--print-shifts]
Exit status 1 when any icon fails. Needs Chrome (CHROME env var, default google-chrome) and Pillow.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

CHROME = os.environ.get("CHROME", "google-chrome")
SIZE = 512
TOL = 0.01 * SIZE
MIN_SIDE, MAX_SIDE = 0.50 * SIZE, 0.61 * SIZE
INK = (0x0F, 0x1F, 0x2A)


def render(svg_path, png_path):
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={SIZE},{SIZE}", f"--screenshot={png_path}", "file://" + os.path.abspath(svg_path)],
                   check=True, capture_output=True)


def glyph_box(png_path):
    im = Image.open(png_path).convert("RGB")
    tile = im.getpixel((SIZE // 2, 8))  # top edge, middle: always tile colour
    d = lambda a, b: sum((x - y) ** 2 for x, y in zip(a, b))
    xs, ys = [], []
    px = im.load()
    for y in range(SIZE):
        for x in range(SIZE):
            if d(px[x, y], INK) < d(px[x, y], tile):
                xs.append(x)
                ys.append(y)
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


def main():
    folder = sys.argv[1]
    apps = sorted(f[:-9] for f in os.listdir(folder) if f.endswith("-icon.svg"))
    bad = 0
    print(f"{'app':10} {'box x0,y0,x1,y1':>22} {'w':>4} {'h':>4} {'dx':>6} {'dy':>6}  result")
    with tempfile.TemporaryDirectory() as tmp:
        for app in apps:
            png = os.path.join(tmp, app + ".png")
            render(os.path.join(folder, app + "-icon.svg"), png)
            x0, y0, x1, y1 = glyph_box(png)
            dx, dy = (x0 + x1) / 2 - SIZE / 2, (y0 + y1) / 2 - SIZE / 2
            side = max(x1 - x0, y1 - y0)
            ok = abs(dx) <= TOL and abs(dy) <= TOL and MIN_SIDE <= side <= MAX_SIDE
            bad += not ok
            print(f"{app:10} {f'{x0},{y0},{x1},{y1}':>22} {x1 - x0:>4} {y1 - y0:>4} {dx:>+6.1f} {dy:>+6.1f}  "
                  f"{'ok' if ok else 'FAIL'} ({side / SIZE:.0%} of tile)")
    print(f"tolerance {TOL:.2f} px (1 % of {SIZE}); {len(apps) - bad}/{len(apps)} within")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
