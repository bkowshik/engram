#!/usr/bin/env python3
"""Make a dark-mode copy of every Excalidraw drawing in this repo.

For each <name>.excalidraw.svg, writes <name>-dark.svg beside it: the same
drawing in Excalidraw's dark-mode colours (invert 93%, then rotate hue 180°),
without the embedded scene, so the light file stays the one you edit.

Run after adding or changing a drawing: python3 make-dark.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Excalidraw's dark mode is the CSS filter invert(93%) hue-rotate(180deg),
# written here as SVG filter primitives so every browser renders it.
DARK_OPEN = (
    '<defs><filter id="engram-dark" x="0" y="0" width="100%" height="100%" '
    'color-interpolation-filters="sRGB">'
    "<feComponentTransfer>"
    '<feFuncR type="table" tableValues="0.93 0.07"/>'
    '<feFuncG type="table" tableValues="0.93 0.07"/>'
    '<feFuncB type="table" tableValues="0.93 0.07"/>'
    "</feComponentTransfer>"
    '<feColorMatrix type="hueRotate" values="180"/>'
    '</filter></defs><g filter="url(#engram-dark)">'
)


def make_dark(svg: str) -> str:
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    start = re.search(r"<svg\b[^>]*>", svg).end()
    end = svg.rindex("</svg>")
    return svg[:start] + DARK_OPEN + svg[start:end] + "</g>" + svg[end:]


def dark_path(light: str) -> str:
    return light.removesuffix(".excalidraw.svg") + "-dark.svg"


if __name__ == "__main__":
    for light in sorted(ROOT.rglob("*.excalidraw.svg")):
        dark = Path(dark_path(str(light)))
        dark.write_text(make_dark(light.read_text(encoding="utf-8")), encoding="utf-8")
        print(dark.relative_to(ROOT))
