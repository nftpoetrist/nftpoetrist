"""Nado, an order book exchange.

The depth of an order book is a funnel: at the price in the middle there is little on offer, further away
there is more and more. Buyers are the left wall, sellers the right one. Turned, it is a tornado.
"""
import math
import random

from kit import card, counter, dot, film, num

W, H = 632, 264
THEMES = {
    "dark": dict(top="#1d1d1d", bottom="#121212", line="#333333", text="#f5f5f5", muted="#a0a0a0", accent="#f5f5f5", ink="#ececec", live="#4be35c"),
    "light": dict(top="#f3f3f3", bottom="#e8e8e8", line="#d2d2d2", text="#000000", muted="#666666", accent="#000000", ink="#111111", live="#1fc437"),
}
MID = 480


def draw(commits):
    rng = random.Random(21)
    left, right, back, front, dust = 3.0, 3.0, "", "", ""
    levels = 27
    for k in range(levels):
        y = 228 - 7.55 * k
        # the size on offer at this price, added to everything before it
        left += rng.choice((1, 2, 2, 4, 7, 9)) * (0.42 + k / 26)
        right += rng.choice((1, 2, 2, 4, 7, 9)) * (0.42 + k / 26)
        x = MID + 15 * math.sin(k * 0.27 + 0.4) * min(1, k / 7)
        l, r = min(left, 128), min(right, 128)
        tilt = 0.105
        gap, dash = round(2.2 + k * 0.05, 1), 1.2 + k * 7 % 5
        pattern = dash + 2 * gap + 0.9
        # every level moves by whole patterns, so the loop has no seam. It turns and rests; the narrow levels turn faster
        way = round((50 - k * 0.9) / pattern) * pattern
        style = f'stroke-dasharray="{num(dash)} {num(gap + 0.8)} .1 {num(gap)}" style="--o:-{num(way, 2)}"'
        back += f'<path class="t" {style} d="M{num(x + r)} {num(y)}A{num(r)} {num(r * tilt)} 0 0 0 {num(x)} {num(y - (l + r) / 2 * tilt)}A{num(l)} {num(l * tilt)} 0 0 0 {num(x - l)} {num(y)}"/>'
        front += f'<path class="t" {style} d="M{num(x - l)} {num(y)}A{num(l)} {num(l * tilt)} 0 0 0 {num(x)} {num(y + (l + r) / 2 * tilt)}A{num(r)} {num(r * tilt)} 0 0 0 {num(x + r)} {num(y)}"/>'
        for _ in range(3 + k // 3):
            side = rng.choice((-1, 1))
            reach = (l if side < 0 else r) + abs(rng.gauss(0, 7 + k * 0.35))
            dust += dot(x + side * reach, y + rng.uniform(-4, 4), rng.choice((0.6, 0.8, 1.1)))
    ticks = "".join(f"M{num(MID + i * 9)} 247v{-10 if i % 5 == 0 else -5}" for i in range(-14, 15) if i)
    css = (".t{animation:t 8s infinite}" + film("t", 8, ((0, "stroke-dashoffset:0"), (5, "stroke-dashoffset:var(--o)"), (8, "stroke-dashoffset:var(--o)")), 10) +
           ".l{animation:l 2s infinite}" + film("l", 2, ((0, "opacity:1"), (1, "opacity:.3"), (2, "opacity:1")), 5))
    for theme, c in THEMES.items():
        body = f'''<g fill="none" stroke="{c['ink']}" stroke-linecap="round"><g stroke-width="1" stroke-opacity=".38">{back}</g><g stroke-width="1.9">{front}</g><path d="{ticks}" stroke-opacity=".45" stroke-width="1.5"/></g>
<path fill="{c['ink']}" fill-opacity=".6" d="{dust}"/>
<circle class="l" cx="{MID}" cy="244" r="5" fill="{c['live']}"/>
{counter("Nado", ("TypeScript SDK", "of the exchange"), str(commits), c)}'''
        card(f"nado-{theme}", W, H, f"Nado: {commits} commits. TypeScript SDK of the exchange", c, body, css=css, side="left")


if __name__ == "__main__":
    draw(8)
