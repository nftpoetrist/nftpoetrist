"""Quoridge, a test bridge with two kinds of signatures. The two shores of its own site.

A transfer waits at the line between the networks. It passes when two of the three ECDSA signers and two of
the three ML-DSA-44 signers have signed. This is what the contracts check.
"""
import math
import re

from kit import HERE, card, film, num, polar, sink, text

W, H = 632, 456
C = dict(top="#0f0b1f", bottom="#0b0817", line="#2b2547", text="#f5f3ff", muted="#a39dc0", accent="#a993ff")
BLUE, PURPLE = "#58acff", "#9a7bff"
MID, TRACK, CELL = 386, 118, 48


def ring(y, colour, name, inside):
    """Three arcs for three signers, two of them sign."""
    arcs = ""
    for i in range(3):
        a, b = math.radians(-90 + 120 * i + 9), math.radians(-90 + 120 * i + 111)
        (x1, y1), (x2, y2) = polar(MID, y, 31, a), polar(MID, y, 31, b)
        d = f'd="M{num(x1)} {num(y1)}A31 31 0 0 1 {num(x2)} {num(y2)}"'
        arcs += f'<path {d} stroke="{colour}" stroke-opacity=".26"/>' + (f'<path class="g {name}{i}" {d} stroke="{colour}"/>' if i < 2 else "")
    return f'<circle cx="{MID}" cy="{y}" r="38" fill="#0e0a1d"/><g fill="none" stroke-width="4.5" stroke-linecap="round">{arcs}</g>{inside}'


def draw():
    left, right, nodes_left, nodes_right = "", "", "", ""
    for i in range(-8, 6):
        x = MID + i * CELL
        if i:
            if i < 0:
                left += f"M{x} 0V250"
            else:
                right += f"M{x} 0V250"
        for j in range(5):
            y = TRACK + (j - 2) * CELL
            if i:
                circle = f"M{x - 4} {y}a4 4 0 1 0 8 0a4 4 0 1 0-8 0"
                if i < 0:
                    nodes_left += circle
                else:
                    nodes_right += circle
    for j in range(5):
        y = TRACK + (j - 2) * CELL
        left += f"M0 {y}H{MID}"
        right += f"M{MID} {y}H{W}"
    # secp256k1, y squared = x cubed + 7, the curve behind ECDSA
    top = [(x, math.sqrt(max(0, x**3 + 7))) for x in (-1.9129 + 3.65 * (k / 26) ** 2 for k in range(27))]
    points = [(x, -y) for x, y in reversed(top)] + top[1:]
    y0 = TRACK - 72
    curve = "M" + "L".join(f"{num(MID - 1 + x * 6.2)} {num(y0 - y * 4.1)}" for x, y in points)
    curve = f'<path d="{curve}" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
    # ML-DSA is built on lattices: a skewed grid of points and a short way through it
    y1 = TRACK + 72
    lattice = "".join(f"M{num(MID + a * 9 + b * 3.4 - 1.7)} {num(y1 + b * 9)}h.01" for a in range(-2, 3) for b in range(-2, 3) if math.hypot(a * 9 + b * 3.4, b * 9) < 21)
    lattice = f'<path d="{lattice}" stroke="{PURPLE}" stroke-width="4" stroke-linecap="round"/><path d="M{num(MID - 14.1)} {num(y1 + 9)}L{num(MID - 1.7)} {y1}L{num(MID + 10.7)} {num(y1 - 9)}" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    mark = re.sub(r"<!--.*?-->", "", re.search(r"<svg[^>]*>(.*)</svg>", (HERE / "quoridge.svg").read_text(), re.S)[1], flags=re.S).strip()
    # One transfer in ten seconds: arrive, four signatures, the line opens, across, done
    css = ".g,.b,.i,.d{animation:10s infinite backwards}" + "".join(
        f".{n}{{animation-name:{n}}}" + film(n, 10, ((0, "opacity:0"), (at, "opacity:0"), (at + 0.25, "opacity:1"), (8.5, "opacity:1"), (9, "opacity:0"), (10, "opacity:0")), 8)
        for n, at in (("e0", 2), ("q0", 2.5), ("e1", 3.25), ("q1", 3.75)))
    ride = lambda x, o=1: f"transform:translateX({x}px);opacity:{o}"
    css += ".b{animation-name:b}" + film("b", 10, ((0, ride(-150, 0)), (0.25, ride(-150)), (0.75, ride(-112)), (1.25, ride(-56)), (1.75, ride(-34)), (4.5, ride(-34)), (5, ride(-6)), (5.5, ride(66)), (6, ride(126)), (6.5, ride(150)), (8.5, ride(150)), (9, ride(150, 0)), (10, ride(150, 0))), 16)
    css += ".i{animation-name:i}" + film("i", 10, ((0, "opacity:0"), (5, "opacity:0"), (5.25, "opacity:1"), (10, "opacity:1")), 8)
    css += f".d{{animation-name:d;transform-origin:{MID}px {TRACK}px}}" + film("d", 10, ((0, "transform:scaleY(1)"), (4.25, "transform:scaleY(1)"), (4.5, "transform:scaleY(0)"), (6.25, "transform:scaleY(0)"), (6.75, "transform:scaleY(1)"), (10, "transform:scaleY(1)")), 16)
    words = text("Quoridge", 44, 246, 56, C["text"], 600, -0.03)
    for i, line in enumerate(("A test bridge for Sepolia and QMS", "Testnet. Each transfer needs two kinds", "of signatures: ECDSA and ML-DSA-44.")):
        words += text(line, 46, 290 + i * 36, 27, C["muted"], 500)
    body = f'''<g fill="none" stroke-width="1.5"><path d="{left}" stroke="url(#west)"/><path d="{right}" stroke="url(#east)"/>
<path d="{nodes_left}" fill="#0e0a1d" stroke="url(#west)"/><path d="{nodes_right}" fill="#0e0a1d" stroke="url(#east)"/><path d="M{MID} {TRACK + 110}V250" stroke="url(#east)" stroke-width="3"/></g>
<path d="M{MID - 1.5} 0h3v{TRACK - 41}h-3z" fill="{PURPLE}" fill-opacity=".75"/><path class="d" d="M{MID - 1.5} {TRACK - 34}h3v68h-3z" fill="#fff"/>
{ring(y0, BLUE, "e", curve)}{ring(y1, PURPLE, "q", lattice)}
<g class="b"><circle cx="{MID}" cy="{TRACK}" r="15" fill="{BLUE}"/><circle class="i" cx="{MID}" cy="{TRACK}" r="15.4" fill="{PURPLE}"/><path fill="#fff" d="M{MID} {TRACK - 9.5}l6 9.8-6 3.5-6-3.5zM{MID} {TRACK + 5.4}l6-3.5-6 8.2-6-8.2z"/></g>
<rect x="46" y="46" width="92" height="92" rx="22" fill="#1b1634" stroke="{C['line']}" stroke-width="2"/><g transform="translate(63 66) scale(.13)">{mark}</g>
{words}
<path d="M46 388H586" stroke="{C['line']}" stroke-width="2"/>
{text("Solidity  ·  TypeScript  ·  Hyperlane  ·  FIPS 204", 46, 426, 25, C["accent"], 600)}'''
    card("quoridge", W, H, "Quoridge: a test bridge between Sepolia and QMS Testnet, signed with ECDSA and ML-DSA-44", C, body, sink("west", BLUE, ((0.42, 0.26), (1, 0)), 0, 0, 0, 250) + sink("east", PURPLE, ((0.42, 0.32), (1, 0)), 0, 0, 0, 250), css, side="right")


if __name__ == "__main__":
    draw()
