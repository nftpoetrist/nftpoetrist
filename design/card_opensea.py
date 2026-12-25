"""OpenSea, Seaport.js. An engraved open sea, and the light of the port on the horizon."""
import math

import numpy as np

from engrave import Plate
from kit import card, counter, film, num, sink

W, H = 632, 264
THEMES = {
    "dark": dict(top="#07131f", bottom="#0a1c2e", line="#1b3147", text="#f3f9ff", muted="#90a6bb", accent="#3aa0ff", ink="#3aa0ff", lamp="#ffffff", beam=0.5, land="#0b2136"),
    "light": dict(top="#ffffff", bottom="#eef6ff", line="#cfe1f5", text="#04111d", muted="#4d6378", accent="#0070dd", ink="#0f7fee", lamp="#0f7fee", beam=0.3, land="#0b4f94"),
}
HORIZON, LAMP = 112, (508, 62)


def sea():
    p = Plate(236, HORIZON, 396, H - HORIZON, 3)
    depth = p.Y - HORIZON + 5
    far = 150 / depth
    wx, wz = (p.X - LAMP[0]) * far / 34, far * 9
    swell = np.sin(wx * 0.8 + wz * 1.3) * 0.55 + np.sin(wx * -1.35 + wz * 2.1 + 1) * 0.34 + np.sin(wx * 2.6 + wz * 0.7 + 2.2) * 0.2 + np.sin(wx * 0.33 - wz * 0.6) * 0.5
    slope = np.cos(wx * 0.8 + wz * 1.3) * 0.55 - np.cos(wx * -1.35 + wz * 2.1 + 1) * 0.5 + np.cos(wx * 2.6 + wz * 0.7 + 2.2) * 0.4
    p.u = np.log(depth) * 9.6 + swell * np.clip(depth / 120, 0.05, 0.5)
    path = np.exp(-(((p.X - LAMP[0]) / (9 + depth * 0.42)) ** 2))
    p.light = np.clip(0.27 + 0.2 * slope + path * (0.42 + 0.35 * np.sign(slope) * np.clip(np.abs(slope) * 2, 0, 1)), 0.09, 0.95)
    p.cover[:] = 1
    return p


def draw(commits):
    p = sea()
    ink = p.trace(p.field(False, 0.05, 0.92), 0.14, 0.8)
    x, y = LAMP
    # The lamp turns once, two beams pass the reader, then it rests
    def turn(offset):
        keys = []
        for k in range(25):
            a = math.pi * (1 - math.cos(math.pi * k / 24)) + offset
            front = 0.5 + 0.5 * math.sin(a)
            keys.append((k / 4, f"transform:scale({num(math.cos(a), 3)},{num(1 + 0.45 * front * abs(math.sin(a)), 2)});opacity:{num(0.35 + 0.65 * max(abs(math.cos(a)), front), 2)}"))
        return keys + [(9, keys[-1][1])]
    css = (f".v{{transform-origin:{x}px {y}px;animation:v 9s infinite}}.z{{animation-name:z;transform:scaleX(-1)}}" + film("v", 9, turn(0)) + film("z", 9, turn(math.pi))
           + ".o{animation:o 9s infinite}" + film("o", 9, ((0, "opacity:.4"), (1.5, "opacity:.4"), (3, "opacity:1"), (4.5, "opacity:.4"), (9, "opacity:.4"))))
    for theme, c in THEMES.items():
        beam = (f'<linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="{x}" y1="0" x2="{x - 260}" y2="0"><stop offset="0" stop-color="{c["ink"]}" stop-opacity="{c["beam"]}"/><stop offset="1" stop-color="{c["ink"]}" stop-opacity="0"/></linearGradient>'
                f'<radialGradient id="halo"><stop offset="0" stop-color="{c["ink"]}" stop-opacity=".55"/><stop offset="1" stop-color="{c["ink"]}" stop-opacity="0"/></radialGradient>')
        port = (f'<path fill="{c["land"]}" d="M430 {HORIZON}Q462 104 486 101L500 97H518L536 102Q580 105 640 {HORIZON - 3}V{HORIZON + 1}H430z"/>'
                f'<path fill="{c["land"]}" stroke="{c["ink"]}" stroke-width="1.4" stroke-linejoin="round" d="M{x - 4.5} {y + 7}h9l3 {num(97.5 - y - 7)}h-15z"/>'
                f'<path stroke="{c["ink"]}" stroke-width="1.6" d="M{x - 6.5} {y + 7}h13M{x - 5} {y + 17}h10M{x - 6} {y + 27}h12"/><path fill="none" stroke="{c["ink"]}" stroke-width="1.4" d="M{x - 4} {y + 6}v-9h8v9M{x - 5.5} {y - 3}L{x} {y - 8.5}l5.5 5.5z"/>')
        body = f'''<path class="v" fill="url(#beam)" d="M{x} {y}L{x - 260} {y - 34}V{y + 30}z"/><path class="v z" fill="url(#beam)" d="M{x} {y}L{x - 260} {y - 34}V{y + 30}z"/>
{port}<path fill="url(#water)" d="{ink}M236 {HORIZON - 0.7}h396v1.4h-396z"/>
<circle class="o" cx="{x}" cy="{y + 1.5}" r="26" fill="url(#halo)"/><circle cx="{x}" cy="{y + 1.5}" r="2.7" fill="{c['lamp']}"/>
{counter("OpenSea", ("Seaport.js, the", "marketplace library"), str(commits), c)}'''
        card(f"opensea-{theme}", W, H, f"OpenSea: {commits} commits. Seaport.js, the marketplace library", c, body, beam + sink("water", c["ink"], ((0, 0), (0.22, 0.12), (0.55, 1)), 236, 0, 632, 0), css, side="right")


if __name__ == "__main__":
    draw(6)
