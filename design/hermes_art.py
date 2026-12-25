"""Hermes in a winged traveller's hat, modelled as a relief and engraved. Drawn from scratch for this page."""
import numpy as np
from scipy.ndimage import gaussian_filter

from engrave import Plate, spline


def feather(plate, root, tip, width, bend, pitch=3.1, tone=1.0):
    root, tip = np.array(root, float), np.array(tip, float)
    axis = tip - root
    length = np.hypot(*axis)
    along = axis / length
    side = np.array([-along[1], along[0]])
    t = np.linspace(0, 1, 26)
    middle = root + np.outer(t, axis) + np.outer(bend * length * np.sin(np.pi * t * 0.9), side)
    body = width * (0.55 + 0.45 * np.sin(np.pi * np.clip(t * 0.9 + 0.12, 0, 1))) * np.sqrt(np.clip(1 - np.clip((t - 0.72) / 0.28, 0, 1) ** 2.4, 0, 1))
    mask = plate.mask(np.vstack([middle + np.outer(body, side) * 0.62, (middle - np.outer(body, side) * 0.38)[::-1]]))
    dx, dy = plate.X - root[0], plate.Y - root[1]
    a = (dx * along[0] + dy * along[1]) / length
    b = dx * side[0] + dy * side[1] - bend * length * np.sin(np.pi * np.clip(a, 0, 1) * 0.9)
    v = b / width
    light = np.clip(0.98 - 1.05 * np.clip(v, 0, 1) - 0.25 * np.clip(-v, 0, 1) - 0.35 * np.clip(0.35 - a, 0, 1), 0.1, 1) * tone
    light = np.where(np.abs(b) < 0.65, 0.0, light)
    plate.paint(mask, light, (a * length - np.abs(b) * 1.15) / pitch, 1.0)


def wing(plate):
    lead = spline([(1068, 152), (1060, 110), (1080, 70), (1122, 42), (1180, 28)], False, 40)
    at = lambda t: lead[int(np.clip(t, 0, 1) * (len(lead) - 1))]
    rows = (  # how many, from, to, angle first, angle last, length first, length last, width, bend
        (11, 0.10, 0.93, 20, -15, 94, 78, 17, 0.07),
        (9, 0.10, 0.86, 26, -17, 60, 54, 15, 0.06),
        (8, 0.08, 0.78, 34, -20, 35, 33, 13, 0.05),
    )
    for n, a, b, first, last, long, short, width, bend in rows:
        for i in range(n):
            k = i / (n - 1)
            angle = np.radians(first + (last - first) * k)
            reach = long + (short - long) * k + 26 * np.sin(np.pi * k)
            root = at(a + (b - a) * k)
            feather(plate, root, root + reach * np.array([np.cos(angle), np.sin(angle)]), width, bend)
    ridge = np.vstack([lead + [-5, -2], (lead + np.linspace([13, 5], [3, 5], len(lead)))[::-1]])
    m = plate.mask(ridge)
    plate.paint(m, plate.shade(plate.swell(m, (3, 7), 9), 0.2), (plate.X * 0.4 + plate.Y) / 3.2, 1.0)


def bust(plate):
    X, Y = plate.X, plate.Y
    # neck and shoulders
    neck = plate.mask(spline([(996, 286, 0), (1001, 318), (997, 350), (978, 380), (936, 404), (900, 440, 0), (1262, 440, 0), (1226, 402), (1160, 376), (1128, 348), (1120, 310), (1122, 262, 0)]))
    relief = plate.swell(neck, (10, 24, 46), 46) + plate.bump(1040, 340, 13, 70, 24, 9) + plate.bump(1010, 398, 60, 10, -14, 7)
    shadow = 1 - 0.75 * np.exp(-(((Y - 300 - (X - 1000) * -0.12) / 26) ** 2)) * (Y > 280)
    plate.paint(neck, plate.shade(relief) * shadow, (Y + 0.22 * X + relief * 0.75) / 4.2)
    # face
    face = plate.mask(spline([(957, 160, 0), (953, 178), (950, 192), (943, 212), (931, 231), (930, 237), (936, 242), (947, 243, 0), (946, 249), (940, 255), (941, 259), (947, 261, 0), (943, 265), (943, 270), (949, 276), (945, 285), (947, 297), (959, 305), (976, 305), (1002, 296), (1030, 280), (1050, 250), (1060, 200), (1060, 150, 0)]))
    relief = (plate.swell(face, (4, 12, 30), 40) + plate.bump(988, 232, 20, 13, 20, 8) + plate.bump(964, 186, 17, 5, 14, 5) - plate.bump(966, 200, 13, 8, 10, 11)
              + plate.bump(967, 203, 7, 5, 0, 6) + plate.bump(947, 235, 6, 5, 0, 4) - plate.bump(959, 243, 4, 12, 24, 4) + plate.bump(949, 255, 8, 3, 0, 2.4) + plate.bump(950, 266, 7, 3, 0, 2.6)
              - plate.bump(954, 275, 9, 3, 0, 2.5) + plate.bump(957, 287, 10, 8, 0, 2) - plate.bump(975, 262, 8, 12, 20, 4) - plate.bump(1000, 262, 16, 12, -30, 5))
    plate.paint(face, plate.shade(relief, 0.1, 1.02), (Y - 0.2 * X + gaussian_filter(relief, 4 * plate.q) * (0.5 - 0.3 * np.clip((Y - 262) / 28, 0, 1))) / 3.5)
    eye = plate.mask(spline([(956, 200, 0), (962, 196.5), (971, 198), (982, 205, 0), (972, 209), (960, 209), (956.5, 205)]))
    plate.paint(eye, 0.98 - 0.5 * np.clip((X - 966) / 14, 0, 1), Y / 3.5, 0.9)
    iris = np.clip((3.9 - np.hypot((X - 960.6) * 1.35, Y - 202.6)) * plate.q + 0.5, 0, 1) * (eye > 0.5)
    plate.light[iris > 0.5] = 0
    plate.cut([(953.5, 200.5), (961, 195.6), (971, 197), (984, 205.5)], 2.7)
    plate.cut([(958, 209.2), (966, 210), (979, 206.6)], 1.2)
    plate.cut([(957, 192.5), (967, 191), (978, 194)], 1.0)
    plate.cut([(954, 186), (965, 181), (979, 182.5), (993, 190)], 2.8)
    plate.cut([(940, 240.5), (945, 238.4), (949, 239.6)], 2.2)
    plate.cut([(952, 229), (956.5, 234), (954.5, 240.5)], 1.2)
    plate.cut([(942, 260.4), (952, 259.6), (964, 262.6)], 2.0)
    # curls, from the nape forward so that the front ones lie on top
    curls = [(1112, 292, 13), (1096, 300, 12), (1124, 272, 14), (1106, 274, 14), (1088, 282, 13), (1128, 250, 14), (1110, 252, 15), (1090, 260, 14), (1072, 268, 12), (1126, 226, 14), (1106, 230, 15), (1086, 238, 14), (1066, 248, 13), (1050, 256, 9),
             (1118, 204, 14), (1098, 208, 14), (1078, 215, 14), (1058, 225, 13), (1040, 234, 10), (1092, 188, 14), (1070, 194, 14), (1050, 203, 13), (1032, 212, 11), (1060, 178, 14), (1040, 184, 13), (1022, 192, 11), (1026, 170, 12), (1008, 178, 10), (996, 168, 9)]
    for cx, cy, r in curls:
        m = np.clip((r - np.hypot(X - cx, Y - cy)) * plate.q + 0.5, 0, 1)
        d, a = np.hypot(X - cx, Y - cy), np.arctan2(Y - cy, X - cx)
        turn = d / 3.4 + a / (2 * np.pi)
        light = np.clip(0.62 - 0.55 * ((X - cx) * 0.6 + (Y - cy) * 0.75) / r, 0.08, 1)
        plate.paint(m, light, turn, 1.0)
    # hat: crown, then brim
    crown = plate.mask(spline([(958, 158, 0), (966, 122), (996, 90), (1040, 76), (1086, 86), (1118, 118), (1130, 164, 0), (1040, 172)]))
    relief = plate.swell(crown, (6, 18, 34), 48)
    plate.paint(crown, plate.shade(relief, 0.12, 1.05), (Y + 0.1 * X + relief * 0.8) / 3.6)
    brim = plate.mask(spline([(918, 172, 0), (938, 156), (985, 148), (1050, 148), (1110, 154), (1150, 172), (1172, 196, 0), (1140, 186), (1090, 174), (1030, 169), (970, 170)]))
    relief = plate.swell(brim, (3, 8), 13)
    plate.paint(brim, plate.shade(relief, 0.2, 1.0), (X + 0.5 * Y) / 3.4, 1.6)


def engrave():
    plate = Plate(880, 0, 400, 424, 3)
    bust(plate)
    wing(plate)
    return plate
