"""Type, card frames and small drawing helpers shared by every card."""
import math
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
fonts = {}


def num(v, digits=1):
    return f"{v:.{digits}f}".rstrip("0").rstrip(".").replace("-0.", "-.") if v else "0"


def font(weight):
    if weight not in fonts:
        f = instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight})
        fonts[weight] = (f, f.getGlyphSet(), f.getBestCmap(), f["hmtx"])
    return fonts[weight]


def width(text, size, weight=500, spacing=0.0):
    f, _, cmap, metrics = font(weight)
    return sum(metrics[cmap[ord(c)]][0] for c in text) * size / f["head"].unitsPerEm + spacing * size * (len(text) - 1)


def text(content, x, y, size, colour, weight=500, spacing=0.0, align=0.0):
    f, glyphs, cmap, metrics = font(weight)
    scale = size / f["head"].unitsPerEm
    x -= width(content, size, weight, spacing) * align
    pen = SVGPathPen(glyphs, ntos=num)
    for c in content:
        glyphs[cmap[ord(c)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += metrics[cmap[ord(c)]][0] * scale + spacing * size
    return f'<path fill="{colour}" d="{pen.getCommands()}"/>'


def dot(x, y, r):
    """A filled circle as path data, so that hundreds of them stay one element."""
    return f"M{num(x - r)} {num(y)}a{num(r)} {num(r)} 0 1 0 {num(2 * r)} 0a{num(r)} {num(r)} 0 1 0 {num(-2 * r)} 0"


def star(x, y, r, waist=0.14):
    """The four-pointed glint of an engraving."""
    w = r * waist
    return f"M{num(x)} {num(y - r)}Q{num(x + w)} {num(y - w)} {num(x + r)} {num(y)}Q{num(x + w)} {num(y + w)} {num(x)} {num(y + r)}Q{num(x - w)} {num(y + w)} {num(x - r)} {num(y)}Q{num(x - w)} {num(y - w)} {num(x)} {num(y - r)}z"


def card(file, w, h, title, c, body, defs="", css="", side=None, radius=24):
    """One panel with a hairline border.

    A card with a side stands next to another one. The space between them is part of the picture,
    so two cards of 50 % each fill a line exactly.
    """
    gap = 8 if side else 0
    left, full, tall = (gap if side == "right" else 0), w + gap, h + 2 * gap
    (OUT / f"{file}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{full}" height="{tall}" viewBox="{-left} 0 {full} {tall}" role="img" aria-label="{title}"><title>{title}</title>
<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['top']}"/><stop offset="1" stop-color="{c['bottom']}"/></linearGradient>
<clipPath id="card"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{radius}"/></clipPath>{defs}</defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{radius}" fill="url(#ground)"/>
<g clip-path="url(#card)">
{body}
</g>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{radius}" fill="none" stroke="{c['line']}" stroke-width="2"/>
</svg>
''')


def film(name, seconds, keys, fps=12):
    """Keyframes that move in whole frames, like a film, and rest in between.

    A browser draws the whole picture again for every frame of an animation. With steps on a shared
    clock it does that a few times a second, only while something moves, instead of 60 to 120 times.
    """
    out = ""
    for i, (at, css) in enumerate(keys):
        at = round(at * fps) / fps
        frames = 1
        if i + 1 < len(keys) and keys[i + 1][1] != css:
            frames = max(1, round((keys[i + 1][0] - at) * fps))
        out += f"{num(100 * at / seconds, 3)}%{{{css};animation-timing-function:steps({frames})}}"
    return f"@keyframes {name}{{{out}}}"


def sink(name, colour, stops, x1=0, y1=0, x2=0, y2=0):
    """A colour that disappears into the ground where the words stand."""
    s = "".join(f'<stop offset="{o}" stop-color="{colour}" stop-opacity="{num(a, 3)}"/>' for o, a in stops)
    return f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def polar(cx, cy, r, a):
    return cx + r * math.cos(a), cy + r * math.sin(a)


def counter(name, about, number, c):
    """The words of a small card: who, what, and how many commits."""
    out = text(name, 44, 76, 48, c["text"], 600, -0.03)
    for i, line in enumerate(about):
        out += text(line, 46, 113 + i * 32, 26, c["muted"], 500)
    return out + text(number, 43, 229, 66, c["accent"], 600, -0.035) + text("commits", 43 + width(number, 66, 600, -0.035) + 12, 229, 26, c["muted"], 500)
