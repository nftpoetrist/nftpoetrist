"""Nous Research, Hermes Agent. The messenger, engraved in the project's cobalt, with messages leaving along the rays."""
import math

from hermes_art import engrave
from kit import card, film, num, polar, sink, star, text

W, H = 1280, 424
THEMES = {
    "dark": dict(top="#0000f2", bottom="#0000cf", line="#2b2bff", text="#ffffff", muted="#c3c6ff", accent="#ffffff", ink="#f2f2f2", ray=0.5),
    "light": dict(top="#f7f7f7", bottom="#efeff1", line="#d5d5e6", text="#0000f2", muted="#4a4a86", accent="#0000f2", ink="#0000f2", ray=0.42),
}
CENTRE = (1052, 196)


def clear(x, y):
    """Is this point outside the words below the line?"""
    return ((x - 800) / 215) ** 2 + ((y - 350) / 80) ** 2 > 1


def draw(commits):
    plate = engrave()
    cx, cy = CENTRE
    rays, messages = "", ""
    for i in range(150):
        a = math.radians(i * 2.4 + 1.2)
        inner, outer = (178, 330) if i % 2 else (166, 1100 if i % 6 == 0 else 470)
        free = [r for r in range(inner, outer + 1, 4) if clear(*polar(cx, cy, r, a))]
        while free:
            n = next((k for k in range(1, len(free)) if free[k] != free[k - 1] + 4), len(free))
            (x1, y1), (x2, y2) = polar(cx, cy, free[0], a), polar(cx, cy, free[n - 1], a)
            if n > 6:  # no crumbs between the words
                rays += f"M{num(x1)} {num(y1)}L{num(x2)} {num(y2)}"
            free = free[n:]
    # A message is a short dash that runs along one of the long rays. Four leave together, then it is quiet.
    for i, delay in ((78, 0), (90, 0.25), (72, 0.5), (84, 0.75)):
        a = math.radians(i * 2.4 + 1.2)
        (x1, y1), (x2, y2) = polar(cx, cy, 166, a), polar(cx, cy, 866, a)
        messages += f'<path class="m" style="animation-delay:{delay}s" d="M{num(x1)} {num(y1)}L{num(x2)} {num(y2)}"/>'
    css = (".m{stroke-dasharray:26 900;stroke-dashoffset:27;animation:m 10s infinite backwards}"
           + film("m", 10, ((0, "stroke-dashoffset:27"), (1, "stroke-dashoffset:27"), (1.5, "stroke-dashoffset:-130"), (2, "stroke-dashoffset:-330"), (2.75, "stroke-dashoffset:-700"), (10, "stroke-dashoffset:-700")), 16)
           + ".s{animation:s 10s infinite;transform-box:fill-box;transform-origin:center}"
           + film("s", 10, ((0, "transform:scale(.5)"), (0.5, "transform:scale(.5)"), (1.5, "transform:scale(1)"), (3, "transform:scale(.5)"), (10, "transform:scale(.5)")), 8))
    title = f"Nous Research, Hermes Agent: {commits} commits, 16 plugins in the official catalog, top 100 contributor by commits"
    for theme, c in THEMES.items():
        light = theme == "light"
        ink = plate.trace(plate.field(light))
        shape = plate.trace((plate.cover - 0.5) * 2, 0.3)
        stats = ""
        for x, big, small in ((72, str(commits), "commits, all time"), (312, "16", "plugins in the official catalog"), (688, "Top 100", "contributor by commits")):
            stats += text(big, x - 2, 336, 56, c["text"], 600, -0.03) + text(small, x, 376, 25, c["muted"], 500)
        stars = "".join(f'<path class="s" style="animation-delay:{d}s" d="{star(x, y, r)}"/>' for x, y, r, d in ((846, 70, 15, 0), (1212, 246, 12, 0.25), (806, 232, 9, 0.5)))
        body = f'''<path d="{rays}" stroke="url(#ray)" stroke-width="1.5"/><g fill="none" stroke="url(#message)" stroke-width="3">{messages}</g>
<g fill="{c['ink']}">{stars}</g>
<path fill="url(#ground)" d="{shape}"/><path fill="{c['ink']}" d="{ink}"/>
{text("Nous Research", 72, 88, 28, c["muted"], 600)}
{text("Hermes Agent", 69, 168, 78, c["text"], 600, -0.035)}
{text("The open-source AI agent that grows with you", 72, 218, 28, c["muted"], 500)}
<path d="M72 262H790" stroke="{c['ink']}" stroke-opacity=".28" stroke-width="2"/>
{stats}'''
        card(f"hermes-{theme}", W, H, title, c, body, sink("ray", c["ink"], [(o, a * c["ray"]) for o, a in ((0.2, 0), (0.45, 0.1), (0.56, 0.3), (0.7, 0.9), (1, 1))], 0, 0, W, 0)
             + sink("message", c["ink"], ((0.48, 0), (0.58, 0.5), (0.67, 1)), 0, 0, W, 0), css)


if __name__ == "__main__":
    draw(61)
