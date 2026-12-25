"""Draws the pictures of the profile page into assets/.

    uv run --with fonttools --with brotli --with numpy --with scipy --with contourpy --with pillow \\
        design/make.py path/to/instrument-sans-latin.woff2

Every card is one file, card_<name>.py, and shows what its project does. The text is turned into outlines,
because GitHub shows pictures without loading fonts. The font is Instrument Sans (SIL OFL 1.1).
"""
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module

from kit import OUT

# Commits as GitHub's contributors graph shows them for all time, 25 December 2026.
COMMITS = {"hermes": 61, "miden": 39, "fhenix": 10, "nado": 8, "opensea": 6}


def draw(name):
    import_module(f"card_{name}").draw(*([COMMITS[name]] if name in COMMITS else []))
    return name


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    with ProcessPoolExecutor() as pool:
        for name in pool.map(draw, [*COMMITS, "pikamd", "quoridge"]):
            print(name)
