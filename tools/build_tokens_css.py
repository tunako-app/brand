"""Regenerate tokens/tokens.css from tokens/tokens.json.

Usage, from the repository root (Python 3, standard library only):

    python3 tools/build_tokens_css.py

tokens/tokens.json is the source of truth; tokens/tokens.css is generated output,
never edited by hand. The @font-face urls point to ../fonts/ (relative to tokens/).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "tokens" / "tokens.json").read_text(encoding="utf-8"))

lines = ["/* Tunako - generated from tokens.json */"]


def theme_block(selector, theme):
    lines.append(f"{selector} {{")
    for t in data["color"]["tokens"]:
        lines.append(f"  --{t['name']}: {t['value'][theme]};")
    for t in data["shadow"]["tokens"]:
        lines.append(f"  --{t['name']}: {t['value'][theme]};")
    lines.append("}")


theme_block(':root, [data-theme="light"]', "light")
theme_block('[data-theme="dark"]', "dark")

lines.append(":root {")
for group in ("spacing", "radius"):
    for t in data[group]["tokens"]:
        lines.append(f"  --{t['name']}: {t['value']};")
for key, value in data["type"]["families"].items():
    lines.append(f"  --font-{key}: {value};")
lines.append("}")

for group in data["type"]["groups"]:
    family = f"var(--font-{group['family']})"
    for s in group["styles"]:
        decl = (
            f"font-family: {family}; font-size: {s['fontSize']}; line-height: {s['lineHeight']}; "
            f"font-weight: {s['fontWeight']};"
        )
        if "letterSpacing" in s:
            decl += f" letter-spacing: {s['letterSpacing']};"
        lines.append(f".{s['name']} {{ {decl} }}")

for f in data["type"]["fonts"]:
    name = f["file"].split("/")[-1]
    lines.append(
        f'@font-face {{ font-family: "{f["family"]}"; src: url("../fonts/{name}") format("woff2"); '
        f'font-weight: {f["weight"]}; font-style: {f["style"]}; font-display: swap; }}'
    )

(ROOT / "tokens" / "tokens.css").write_text("\n".join(lines) + "\n", encoding="utf-8")
