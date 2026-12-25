"""PikaMd, a library of Markdown guidelines that agents read. Its own pixel night, its own cat.

Pages come in from the left, each one is checked against its hash, and the cat reads them.
The cat is the PikaMd mascot (design/brand/mascot.mjs in the pikamd repository).
"""
import json
import random

from kit import HERE, card, film, num, text

W, H = 632, 456
C = dict(top="#050a1c", bottom="#15285c", line="#22366b", text="#fff8e7", muted="#b9c0da", accent="#ffcb05")
P = 5
PAGE = ("oooooooo..", "oXXXXXXfo.", "oXgXgXXffo", "ogggggXXXo", "oXgXgXllXo", "ogggggXXXo", "oXgXgXXXXo", "oXXXXXXXXo", "ollllllXXo", "oXXXXXXXXo", "ollllXXXXo", "oXXXXXXXXo", "oooooooooo")
PAGE_COLOURS = {"o": "#1a0800", "X": "#fff8e7", "f": "#d8c49a", "g": "#e08a00", "l": "#c9b48a"}
CHECK = ("......g", ".....gg", "g...gg.", "gg.gg..", ".ggg...", "..g....")


def pixels(rows, colours, x, y, size):
    """Same-coloured neighbours in a row become one rectangle, one path per colour."""
    paths = {}
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            k = i
            while k < len(row) and row[k] == row[i]:
                k += 1
            if row[i] in colours:
                w = (k - i) * size
                paths[row[i]] = paths.get(row[i], "") + f"M{num(x + i * size)} {num(y + j * size)}h{num(w)}v{num(size)}h{num(-w)}z"
            i = k
    return "".join(f'<path fill="{colours[c]}" d="{d}"/>' for c, d in paths.items())


def draw():
    cat = json.loads((HERE / "pikamd-cat.json").read_text())
    rng = random.Random(5)
    cat_x, cat_y = 436, 40
    stars = {"a": "", "b": "", "c": ""}
    for _ in range(150):
        x, y = rng.randrange(6, W - 6, 4), int(rng.triangular(6, 440, 30))
        s = rng.choice((2, 2, 3))
        if y > 192 and x < 606:  # no stars behind the words
            continue
        stars[rng.choice("aaabc")] += f"M{x} {y}h{s}v{s}h-{s}z"
    glints = "".join(f'<path class="k" style="animation-delay:{d}s" fill="#dfe8ff" d="M{x} {y - 8}h4v8h8v4h-8v8h-4v-8h-8v-4h8z"/>' for x, y, d in ((70, 176, 0), (392, 34, -2), (606, 250, -4)))
    pages = ""
    for i, (x, y, size, faint) in enumerate(((56, 92, 4, 0.55), (168, 58, 5, 0.85), (300, 84, 6, 1))):
        check = pixels(CHECK, {"g": "#1a0800"}, x + 7 * size, y + 10 * size + 3, size - 1) + pixels(CHECK, {"g": "#4be08a"}, x + 7 * size, y + 10 * size, size - 1)
        pages += f'<g class="f" style="animation-delay:{-i}s" opacity="{faint}">{pixels(PAGE, PAGE_COLOURS, x, y, size)}<g class="c c{i}">{check}</g></g>'
    lids = "".join(f'<path fill="{cat["palette"][q["c"]]}" d="M{cat_x + q["x"] * P} {cat_y + q["y"] * P}h{P}v{P}h-{P}z"/>' for q in cat["lids"])
    css = (".f{animation:f 4s infinite}" + film("f", 4, ((0, "transform:translateY(0)"), (1, "transform:translateY(-4px)"), (2, "transform:translateY(-8px)"), (3, "transform:translateY(-4px)"), (4, "transform:translateY(0)")), 1)
           + ".c{animation:c 8s infinite backwards}" + film("c", 8, ((0, "opacity:0"), (1, "opacity:1"), (8, "opacity:1")), 1) + ".c1{animation-delay:1s}.c2{animation-delay:2s}"
           ".n{animation:n 5s steps(1) infinite}@keyframes n{0%{opacity:0}94%{opacity:1}97%{opacity:0}}"
           ".k{animation:k 6s infinite}" + film("k", 6, ((0, "opacity:.15"), (3, "opacity:1"), (6, "opacity:.15")), 2) + ".t{animation:t 4s steps(1) infinite}.u{animation-delay:-2s}@keyframes t{50%{opacity:.3}}")
    words = text("PikaMd", 44, 246, 56, C["text"], 600, -0.03)
    for i, line in enumerate(("A public library of Markdown guidelines", "that any AI agent can read over MCP.", "Authors publish from their own wallet.")):
        words += text(line, 46, 290 + i * 36, 27, C["muted"], 500)
    body = f'''<path fill="#9db4ea" d="{stars['a']}"/><path class="t" fill="#fff" d="{stars['b']}"/><path class="t u" fill="#ffe08a" d="{stars['c']}"/>{glints}
{pages}{pixels(cat["rows"], cat["palette"], cat_x, cat_y, P)}<g class="n" opacity="0">{lids}</g>
{words}
<path d="M46 388H586" stroke="#fff" stroke-opacity=".16" stroke-width="2"/>
{text("Next.js  ·  MCP  ·  Solidity  ·  IPFS  ·  Arc", 46, 426, 25, C["accent"], 600)}'''
    card("pikamd", W, H, "PikaMd: a public library of Markdown guidelines that any AI agent can read", C, body, css=css, side="left")


if __name__ == "__main__":
    draw()
