"""Fhenix, computing on encrypted data.

A sphere of ciphertext between the project's two brackets. A calculation passes over it row by row and the
characters change, but nothing is ever decrypted: there is no readable word in it.
"""
import math
import random

from kit import card, counter, film, num

W, H = 632, 264
THEMES = {
    "dark": dict(top="#001b2b", bottom="#00101a", line="#0f3345", text="#effcff", muted="#8aabb8", accent="#0ad9dc", ink="#0ad9dc", bracket=0.3),
    "light": dict(top="#fbfeff", bottom="#e9f7fa", line="#cbe4ea", text="#001623", muted="#4a6572", accent="#007f86", ink="#009aa0", bracket=0.3),
}
# 5 x 7 characters, one byte per column with the top row in the lowest bit
GLYPHS = [bytes.fromhex(h) for h in "3e5149453e 00427f4000 4261514946 2141454b31 1814127f10 2745454539 3c4a494930 0171090503 3649494936 064949291e 7e1111117e 7f49494936 3e41414122 7f4141221c 7f49494941 7f09090901 147f147f14 0201510906 14083e0814 2313086462 08083e0808 4428102844".split()]
CX, CY, R = 480, 132, 112


def on_sphere(lon, lat):
    # tilted a little towards the reader
    x, y, z = math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon)
    t = 0.3
    return CX + R * x, CY + R * (y * math.cos(t) - z * math.sin(t) * 0.55), y * math.sin(t) + z * math.cos(t)


def glyph(code, lon, lat, size):
    out = ""
    for row in range(7):
        col = 0
        while col < 5:
            end = col
            while end < 5 and code[end] >> row & 1:
                end += 1
            if end > col:
                k = size / math.cos(lat)
                corners = [on_sphere(lon + (a - 2.5) * k, lat + (b - 3.5) * size)[:2] for a, b in ((col, row), (end, row), (end, row + 0.86), (col, row + 0.86))]
                out += "M" + "L".join(f"{num(x)} {num(y)}" for x, y in corners) + "z"
            col = end + 1
    return out


def draw(commits):
    rng = random.Random(8)
    rows, swaps = [], {"a": "", "b": ""}
    for i in range(11):
        lat = math.radians(-75 + 15 * i)
        n = max(5, round(27 * math.cos(lat)))
        shades = {0: "", 1: "", 2: ""}
        for k in range(n):
            lon = 2 * math.pi * (k + 0.5 * (i % 2)) / n - math.pi
            if abs(lon) > math.radians(80):
                continue
            depth = on_sphere(lon, lat)[2]
            if depth < 0.12:
                continue
            code = rng.choice(GLYPHS)
            if depth > 0.45 and rng.random() < 0.24:
                swaps["a"] += glyph(code, lon, lat, 0.0262)
                swaps["b"] += glyph(rng.choice(GLYPHS), lon, lat, 0.0262)
            else:
                shades[0 if depth < 0.45 else 1 if depth < 0.75 else 2] += glyph(code, lon, lat, 0.0262)
        rows.append(shades)
    css = "".join(f".w{i}{{animation:w 8s {i * 0.25}s infinite backwards}}" for i in range(11))
    css += film("w", 8, ((0, "opacity:.5"), (0.75, "opacity:1"), (2.25, "opacity:.5"), (8, "opacity:.5")))
    css += ".a,.b{animation:x 2s steps(1) infinite}.b{animation-delay:-1s}@keyframes x{0%{opacity:.8}50%{opacity:0}}"
    for theme, c in THEMES.items():
        sphere = "".join(f'<g class="w{i}">' + "".join(f'<path fill-opacity="{(0.3, 0.62, 1)[s]}" d="{d}"/>' for s, d in shades.items() if d) + "</g>" for i, shades in enumerate(rows))
        brackets = "".join(f'<path d="M{num(CX + s * 122)} 26Q{num(CX + s * 156)} 132 {num(CX + s * 122)} 238" fill="none" stroke="{c["ink"]}" stroke-opacity="{c["bracket"]}" stroke-width="7"/>' for s in (-1, 1))
        body = f'''{brackets}<g fill="{c['ink']}">{sphere}<path class="a" d="{swaps['a']}"/><path class="b" d="{swaps['b']}"/></g>
{counter("Fhenix", ("Encrypted computing", "on EVM chains"), str(commits), c)}'''
        card(f"fhenix-{theme}", W, H, f"Fhenix: {commits} commits. Encrypted computing on EVM chains", c, body, css=css, side="right")


if __name__ == "__main__":
    draw(10)
