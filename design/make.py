"""Draws the pictures of the profile page into assets/, each for GitHub's dark and light theme.

    uv run --with fonttools --with brotli design/make.py path/to/instrument-sans-latin.woff2

The text is turned into outlines, because GitHub shows pictures without loading fonts.
The font is Instrument Sans (SIL OFL 1.1). changes.tsv lists changes that landed upstream; each
one is a word of the poem in the banner.
"""
import base64
import csv
import re
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
THEMES = {
    "dark": dict(top="#15112a", bottom="#0b0915", line="#2b2547", text="#f5f3ff", muted="#a39dc0", accent="#a993ff", blue="#58acff", glow="#7a5cff", glow_at=0.26, tile="#1b1634",
                 words={"Hermes Agent": "#a993ff", "Miden": "#7f6bd8", "Fhenix": "#5f53a8", "OpenSea": "#5f53a8", "Nado": "#5f53a8"}),
    "light": dict(top="#ffffff", bottom="#f6f3ff", line="#dfd9f2", text="#17132a", muted="#625b80", accent="#6a3df0", blue="#0f6fd6", glow="#8d6bff", glow_at=0.16, tile="#efeafd",
                  words={"Hermes Agent": "#6a3df0", "Miden": "#9c82ee", "Fhenix": "#c0b0f2", "OpenSea": "#c0b0f2", "Nado": "#c0b0f2"}),
}
fonts = {}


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
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in content:
        glyphs[cmap[ord(c)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += metrics[cmap[ord(c)]][0] * scale + spacing * size
    return f'<path fill="{colour}" d="{pen.getCommands()}"/>'


def card(name, w, h, title, draw, glow=(0.85, 0.0, 0.75), side=None):
    """A quiet panel: one light source, a hairline border, nothing else.

    A card with a side stands next to another one. The space between them is part of the picture,
    so two cards of 50 % each fill a line exactly.
    """
    gap = 8 if side else 0
    left, full, tall = (gap if side == "right" else 0), w + gap, h + 2 * gap
    for theme, c in THEMES.items():
        x, y, r = glow
        body = "\n".join(draw(c))
        (OUT / f"{name}-{theme}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{full}" height="{tall}" viewBox="{-left} 0 {full} {tall}" role="img" aria-label="{title}"><title>{title}</title>
<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['top']}"/><stop offset="1" stop-color="{c['bottom']}"/></linearGradient>
<radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{w * x:.0f}" cy="{h * y:.0f}" r="{w * r:.0f}"><stop offset="0" stop-color="{c['glow']}" stop-opacity="{c['glow_at']}"/><stop offset="1" stop-color="{c['glow']}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="24" fill="url(#b)"/><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="24" fill="url(#g)" stroke="{c['line']}" stroke-width="2"/>
{body}
</svg>
''')


# Commits as GitHub's contributors graph shows them for all time, 23 December 2026.
COMMITS = {"Hermes Agent": 61, "Miden": 39, "Fhenix": 10, "Nado": 8, "OpenSea": 6}
changes = list(csv.reader((HERE / "changes.tsv").open(), delimiter="\t", quoting=csv.QUOTE_NONE))


def banner(c):
    yield text("nftpoetrist", 72, 92, 30, c["accent"], 600)
    yield text("Writing poems", 68, 198, 92, c["text"], 600, -0.035)
    yield text("in code.", 68, 294, 92, c["text"], 600, -0.035)
    yield text("Open-source contributor and onchain builder", 72, 350, 28, c["muted"], 500)
    # the poem: a stanza for each project, a word for each change, as long as its title
    x, y, left, right, previous = 800, 57, 800, 1208, changes[0][0]
    for project, _, title in changes:
        w = round(10 + min(len(title), 100) * 0.33, 1)
        if project != previous and project in ("Miden", "Fhenix"):
            x, y = left, y + 31
        elif x + w > right:
            x, y = left, y + 19.5
        yield f'<rect x="{x:.1f}" y="{y}" width="{w}" height="8" rx="4" fill="{c["words"][project]}"/>'
        x, previous = x + w + 8, project


def hermes(c):
    yield text("Nous Research", 72, 88, 28, c["accent"], 600)
    yield text("Hermes Agent", 69, 168, 78, c["text"], 600, -0.035)
    yield text("The open-source AI agent that grows with you", 72, 218, 28, c["muted"], 500)
    yield f'<path d="M72 262H1208" stroke="{c["line"]}" stroke-width="2"/>'
    for x, big, small in ((72, str(COMMITS["Hermes Agent"]), "commits, all time"), (452, "16", "plugins in the official catalog"), (872, "Top 100", "contributor by commits")):
        yield text(big, x - 2, 336, 56, c["text"], 600, -0.03)
        yield text(small, x, 376, 25, c["muted"], 500)


def upstream(name, number, unit, about):
    def draw(c):
        yield text(name, 45, 86, 50, c["text"], 600, -0.03)
        yield text(number, 586 - width(unit, 28) - 11, 86, 50, c["accent"], 600, -0.02, 1)
        yield text(unit, 586, 86, 28, c["muted"], 500, 0, 1)
        yield text(about, 47, 140, 28, c["muted"], 500)
    return draw


def project(name, logo, lines, stack, accent):
    def draw(c):
        yield f'<rect x="46" y="46" width="92" height="92" rx="22" fill="{c["tile"]}" stroke="{c["line"]}" stroke-width="2"/>'
        yield logo
        yield text(name, 44, 218, 56, c["text"], 600, -0.03)
        for i, line in enumerate(lines):
            yield text(line, 46, 270 + i * 38, 28, c["muted"], 500)
        yield f'<path d="M46 {342 + 32}H586" stroke="{c["line"]}" stroke-width="2"/>'
        yield text(stack, 46, 418, 25, c[accent], 600)
    return draw


OUT.mkdir(exist_ok=True)
card("banner", 1280, 400, "nftpoetrist. Writing poems in code. Open-source contributor and onchain builder", banner)
card("hermes", 1280, 424, f"Nous Research, Hermes Agent: {COMMITS['Hermes Agent']} commits, 16 plugins in the official catalog, top 100 contributor by commits", hermes, (0.9, 0.0, 0.7))
for file, name, about, side in (("miden", "Miden", "Web SDK, wallet and virtual machine", "left"), ("fhenix", "Fhenix", "Encrypted computing on EVM chains", "right"),
                                ("nado", "Nado", "TypeScript SDK of the exchange", "left"), ("opensea", "OpenSea", "Seaport.js, the marketplace library", "right")):
    card(file, 632, 184, f"{name}: {COMMITS[name]} commits. {about}", upstream(name, str(COMMITS[name]), "commits", about), (1.0, 0.0, 0.6), side)

pika = base64.b64encode((HERE / "pikamd.png").read_bytes()).decode()
card("pikamd", 632, 456, "PikaMd: a public library of Markdown guidelines that any AI agent can read", project(
    "PikaMd", f'<image x="60" y="60" width="64" height="64" style="image-rendering:pixelated" href="data:image/png;base64,{pika}"/>',
    ["A public library of Markdown guidelines", "that any AI agent can read over MCP.", "Authors publish from their own wallet."], "Next.js  ·  MCP  ·  Solidity  ·  IPFS  ·  Arc", "accent"), (1.0, 0.0, 0.8), "left")
mark = re.sub(r"<!--.*?-->", "", re.search(r"<svg[^>]*>(.*)</svg>", (HERE / "quoridge.svg").read_text(), re.S)[1], flags=re.S).strip()
card("quoridge", 632, 456, "Quoridge: a test bridge between Sepolia and QMS Testnet, signed with ECDSA and ML-DSA-44", project(
    "Quoridge", f'<g transform="translate(63 65) scale(.13)">{mark}</g>',
    ["A test bridge for Sepolia and QMS", "Testnet. Each transfer needs two kinds", "of signatures: ECDSA and ML-DSA-44."], "Solidity  ·  TypeScript  ·  Hyperlane  ·  FIPS 204", "accent"), (1.0, 0.0, 0.8), "right")
