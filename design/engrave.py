"""A small engraving press: shapes are modelled as a low relief, lit from one side, and cut into lines.

Each shape has a brightness and a line field. Where the brightness is high the line is wide, where it
is low the line is thin, as in a banknote portrait. The lines are then traced into one vector path.
"""
import numpy as np
from contourpy import contour_generator
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter

LIGHT = np.array([-0.56, -0.52, 0.65])


def spline(points, closed=True, steps=12):
    """Catmull-Rom through the points. A point given as (x, y, 0) is a hard corner."""
    p = np.array([q[:2] for q in points], float)
    hard = [len(q) > 2 for q in points]
    n, out = len(p), []
    t = np.linspace(0, 1, steps, endpoint=False)[:, None]
    for i in range(n if closed else n - 1):
        j = (i + 1) % n
        a, b = p[i], p[j]
        before = p[i - 1] if closed or i else a
        after = p[(j + 1) % n] if closed or j < n - 1 else b
        m0 = (b - a) * 0.5 if hard[i] else (b - before) / 2
        m1 = (b - a) * 0.5 if hard[j] else (after - a) / 2
        out.append((2 * t**3 - 3 * t**2 + 1) * a + (t**3 - 2 * t**2 + t) * m0 + (3 * t**2 - 2 * t**3) * b + (t**3 - t**2) * m1)
    if not closed:
        out.append(p[-1:])
    return np.vstack(out)


class Plate:
    def __init__(self, x, y, w, h, q=2):
        self.x, self.y, self.w, self.h, self.q = x, y, w, h, q
        rows, cols = np.mgrid[0:h * q, 0:w * q]
        self.X, self.Y = x + (cols + 0.5) / q, y + (rows + 0.5) / q
        self.u, self.light, self.cover = np.zeros(self.X.shape), np.zeros(self.X.shape), np.zeros(self.X.shape)

    def mask(self, polygon):
        s = 3 * self.q
        img = Image.new("L", (self.w * s, self.h * s))
        ImageDraw.Draw(img).polygon([((a - self.x) * s, (b - self.y) * s) for a, b in polygon], fill=255)
        return np.asarray(img.resize((self.w * self.q, self.h * self.q), Image.BOX), float) / 255

    def swell(self, mask, sizes, height):
        """A soft pillow over the mask: steep at the edge, flat in the middle."""
        total = sum(gaussian_filter(mask, s * self.q) * s for s in sizes) / sum(sizes)
        return height * np.sqrt(np.clip(2 * total - 0.72, 0, None)) * (mask > 0.02)

    def bump(self, cx, cy, rx, ry, angle, amount):
        a = np.radians(angle)
        dx, dy = self.X - cx, self.Y - cy
        return amount * np.exp(-(((dx * np.cos(a) + dy * np.sin(a)) / rx) ** 2 + ((-dx * np.sin(a) + dy * np.cos(a)) / ry) ** 2))

    def shade(self, relief, ambient=0.16, strength=0.95, light=LIGHT):
        gy, gx = np.gradient(relief, 1 / self.q)
        n = np.sqrt(gx**2 + gy**2 + 1)
        return np.clip(ambient + strength * np.clip((-gx * light[0] - gy * light[1] + light[2]) / n, 0, 1) ** 1.35, 0, 1)

    def paint(self, mask, light, lines, gap=1.3):
        inside = mask > 0.5
        near = (~inside) & (distance_transform_edt(~inside) < gap * self.q)
        self.light[near] = 0
        self.light[inside], self.u[inside] = light[inside], lines[inside]
        self.cover = np.maximum(self.cover, mask)

    def cut(self, points, width, closed=False, taper=True, light=0.0):
        """A single dark (or bright) stroke cut over everything below it."""
        c = spline(points, closed, 16)
        t = np.linspace(-1, 1, len(c))
        for (x, y), k in zip(c, t):
            r = width / 2 * (np.sqrt(max(0.06, 1 - k * k)) if taper else 1)
            hit = (self.X - x) ** 2 + (self.Y - y) ** 2 < r * r
            self.light[hit] = light

    def field(self, invert, floor=0.0, top=0.9):
        """Above zero there is ink. On paper the ink draws the shadows, on a dark ground the light."""
        amount = np.clip(1 - self.light if invert else self.light, 0, 1)
        amount = np.where(amount < 0.07, -0.05, floor + (top - floor) * amount)
        if invert:
            rim = (self.cover > 0.5) & (distance_transform_edt(self.cover > 0.5) < 0.95 * self.q)
            amount = np.where((self.light <= 0.001) | rim, 1.05, amount)
        ink = amount - np.abs(2 * (self.u % 1) - 1)
        return np.minimum(ink, (self.cover - 0.5) * 2)

    def preview(self, file, invert):
        ink = self.field(invert) > 0
        on, off = ((0, 0, 242), (242, 242, 242)) if invert else ((242, 242, 242), (0, 0, 242))
        Image.fromarray(np.where(ink[..., None], on, off).astype("uint8")).save(file)

    def trace(self, field, tolerance=0.16, smallest=1.2):
        return trace(self.X[0], self.Y[:, 0], field, tolerance, smallest)


def simplify(p, tolerance):
    keep = np.zeros(len(p), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(p) - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        d = p[b] - p[a]
        q = p[a + 1:b] - p[a]
        length = np.hypot(*d)
        far = np.abs(d[0] * q[:, 1] - d[1] * q[:, 0]) / length if length > 1e-9 else np.hypot(q[:, 0], q[:, 1])
        k = int(np.argmax(far))
        if far[k] > tolerance:
            k += a + 1
            keep[k] = True
            stack += [(a, k), (k, b)]
    return p[keep]


def compact(points):
    """Relative path commands with one decimal, the shortest form that still looks smooth."""
    ints = np.round(np.asarray(points) * 10).astype(int)
    steps = np.diff(ints, axis=0)
    steps = steps[np.any(steps != 0, axis=1)]
    one = lambda v: (f"{v / 10:.1f}".rstrip("0").rstrip(".") or "0").replace("-0.", "-.").removeprefix("0") or "0"
    out = f"M{one(ints[0][0])} {one(ints[0][1])}l"
    for i, (a, b) in enumerate(steps):
        a, b = one(a), one(b)
        out += ("" if i == 0 or a[0] == "-" else " ") + a + ("" if b[0] == "-" else " ") + b
    return out


def trace(xs, ys, field, tolerance=0.16, smallest=1.2):
    padded = np.pad(field, 1, constant_values=-1)
    dx, dy = xs[1] - xs[0], ys[1] - ys[0]
    xs, ys = np.r_[xs[0] - dx, xs, xs[-1] + dx], np.r_[ys[0] - dy, ys, ys[-1] + dy]
    out = []
    for line in contour_generator(xs, ys, np.clip(padded, -0.5, 0.5)).lines(0):
        if len(line) < 4:
            continue
        x, y = line[:, 0], line[:, 1]
        if abs(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1])) / 2 < smallest:
            continue
        half = len(line) // 2
        line = np.vstack([simplify(line[:half + 1], tolerance)[:-1], simplify(line[half:], tolerance)])
        out.append(compact(line[:-1]) + "z")
    return "".join(out)
