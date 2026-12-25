"""Miden, a STARK-based virtual machine.

The drawing is the folding step of a STARK proof. 64 points sit on a circle, x and -x fold into x squared,
so every ring has half the points of the one around it, until a single point is left: the proof.
"""
import math

from kit import card, counter, dot, film, num, polar

W, H = 632, 264
THEMES = {
    "dark": dict(top="#1b1613", bottom="#110d0b", line="#352a23", text="#f9f5f1", muted="#ab9e94", accent="#ff6b1f", ink="#ff6b1f", soft="#e9dcd2", web=0.42),
    "light": dict(top="#ffffff", bottom="#f7f3f0", line="#e6dcd4", text="#2b2522", muted="#6d625b", accent="#e05000", ink="#e65300", soft="#7d6f66", web=0.5),
}
RINGS = ((64, 117), (32, 91), (16, 67), (8, 45), (4, 27), (2, 13), (1, 0))
CENTRE = (486, 132)


def draw(commits):
    cx, cy = CENTRE
    css = "".join(f".r{i}{{animation:r 8s {i * 0.5}s infinite backwards}}" for i in range(7))
    css += film("r", 8, ((0, "opacity:.38"), (0.5, "opacity:1"), (2, "opacity:.38"), (8, "opacity:.38")))
    css += ".p{animation:p 8s 3s infinite backwards;transform-origin:486px 132px}" + film("p", 8, ((0, "transform:scale(.2);opacity:.9"), (1.5, "transform:scale(1);opacity:0"), (8, "transform:scale(1);opacity:0")))
    for theme, c in THEMES.items():
        web, rings = "", ""
        for i, (n, r) in enumerate(RINGS):
            spots = "".join(dot(*polar(cx, cy, r, 2 * math.pi * k / n - math.pi / 2), (1.9, 2.2, 2.6, 3.1, 3.7, 4.2, 6.5)[i]) for k in range(n))
            rings += f'<path class="r{i}" fill="{c["ink"] if i > 3 else c["soft"]}" d="{spots}"/>'
            if i == len(RINGS) - 1:
                continue
            inner = RINGS[i + 1][1]
            for k in range(n):
                a = 2 * math.pi * k / n
                turn = a if a <= math.pi else a - 2 * math.pi
                points = [polar(cx, cy, r + (inner - r) * t, a + turn * t * t * (3 - 2 * t) - math.pi / 2) for t in (j / 9 for j in range(10))]
                web += "M" + "L".join(f"{num(x)} {num(y)}" for x, y in points)
        body = f'''<path d="{web}" fill="none" stroke="{c['ink']}" stroke-width=".8" stroke-opacity="{c['web']}" stroke-linejoin="round"/>
<circle class="p" cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{c['ink']}" stroke-width="2"/>
{rings}
{counter("Miden", ("Web SDK, wallet", "and virtual machine"), str(commits), c)}'''
        card(f"miden-{theme}", W, H, f"Miden: {commits} commits. Web SDK, wallet and virtual machine", c, body, css=css, side="left")


if __name__ == "__main__":
    draw(39)
