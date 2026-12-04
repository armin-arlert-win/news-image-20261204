"""Draw entry.png (1024x1024) for the news-image edition of 4 Dec 2026.

Written from scratch in this session: Python + Pillow direct-draw from the
structured data in stories.py. One painter function per drawn story, a
hand-drawn world map with pins at real lon/lat, and a layout solver that
trims ALSO items from the bottom when the page would overflow -- fonts are
never shrunk below their readability floors.

Run:  python3 draw.py        (writes entry.png next to this file)
"""

import math
import os
import sys
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories

W, H = 1024, 1024
MARGIN = 8
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (110, 105, 95)
RULE = (180, 172, 155)
RED = (176, 42, 32)
NAVY = (31, 58, 95)
CARD_BG = (255, 255, 255)
CARD_LINE = (205, 198, 184)
SEA = (214, 230, 238)
LAND = (232, 222, 196)
LAND_LINE = (160, 148, 120)

REGION_COLORS = {
    "EUROPE": (31, 95, 168),
    "MIDDLE EAST": (138, 90, 0),
    "AFRICA": (194, 106, 0),
    "EAST ASIA": (176, 42, 32),
    "SOUTH ASIA": (122, 63, 160),
    "S & SE ASIA": (10, 122, 92),
    "N. AMERICA": (39, 75, 143),
    "LATIN AMERICA": (46, 125, 50),
    "OCEANIA": (0, 119, 163),
    "UK": (106, 27, 154),
    "WORLD & SPACE": (85, 85, 85),
}

BADGE_COLORS = {
    "OFFICIAL": (34, 112, 54),
    "CONFIRMED": (31, 95, 168),
    "REPORTED": (176, 120, 0),
    "CLAIM": (110, 110, 110),
}

FONT_DIR = "/usr/share/fonts/truetype/liberation"
FONT_SERIF = os.path.join(FONT_DIR, "LiberationSerif-Bold.ttf")
FONT_SERIF_REG = os.path.join(FONT_DIR, "LiberationSerif-Regular.ttf")
FONT_SANS = os.path.join(FONT_DIR, "LiberationSans-Regular.ttf")
FONT_SANS_B = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf")
FONT_SANS_I = os.path.join(FONT_DIR, "LiberationSans-Italic.ttf")

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def tw(d, text, f):
    return d.textlength(text, font=f)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_size(d, text, path, start, max_w, floor=8):
    """Largest size <= start whose text fits max_w."""
    size = start
    while size > floor and d.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return size


def trunc(d, text, f, max_w):
    if d.textlength(text, font=f) <= max_w:
        return text
    ell = "\u2026"
    while text and d.textlength(text + ell, font=f) > max_w:
        text = text[:-1]
    return text + ell


def rrect(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline,
                        width=width)


# --------------------------------------------------------------------------
# Scene painters. Each draws into the panel (x, y, w, h) using normalised
# coordinates u in 0..242, v in 0..66 (ala the classic front-page pattern).
# Concrete elements only; no text or numbers from the story are printed.
# --------------------------------------------------------------------------

def _norm(x, y, w, h):
    def X(u):
        return x + u * w / 242.0

    def Y(v):
        return y + v * h / 66.0

    return X, Y


def _stars(d, X, Y, w, h, n=26, seed=7):
    for i in range(n):
        px = X((i * 67 + seed * 13) % 240 + 1)
        py = Y((i * 37 + seed * 5) % 60 + 2)
        r = 1 if i % 3 else 2
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 220))


def scene_train(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    # dawn sky
    for i in range(22):
        c = (250 - i * 3, 190 - i * 2, 120 + i * 2)
        d.rectangle([x, y + i * h / 22, x + w, y + (i + 1) * h / 22], fill=c)
    d.ellipse([X(200), Y(6), X(232), Y(34)], fill=(255, 214, 120))
    _stars(d, X, Y, w, h, n=12, seed=3)
    # distant hills
    d.polygon([(x, Y(48)), (X(60), Y(30)), (X(120), Y(48)), (X(180), Y(34)),
               (X(242), Y(48)), (x + w, Y(66)), (x, Y(66))],
              fill=(90, 70, 90))
    # two flags on the border post
    d.rectangle([X(196), Y(18), X(198), Y(48)], fill=(60, 40, 30))
    d.polygon([(X(198), Y(18)), (X(216), Y(23)), (X(198), Y(28))],
              fill=(176, 42, 32))
    d.rectangle([X(216), Y(18), X(218), Y(48)], fill=(60, 40, 30))
    d.polygon([(X(218), Y(18)), (X(236), Y(23)), (X(218), Y(28))],
              fill=(222, 40, 30))
    # armoured train: engine + three cars
    for i, cx in enumerate((18, 74, 130, 186)):
        d.rectangle([X(cx), Y(38), X(cx + 50), Y(56)], fill=(40, 48, 70))
        d.rectangle([X(cx), Y(38), X(cx + 50), Y(43)], fill=(70, 80, 105))
        for wx in range(cx + 6, cx + 46, 11):
            d.rectangle([X(wx), Y(45), X(wx + 6), Y(52)],
                        fill=(255, 214, 120))
    d.polygon([(X(68), Y(38)), (X(74), Y(30)), (X(74), Y(38))],
              fill=(40, 48, 70))
    # rails + sleepers
    d.rectangle([x, Y(58), x + w, Y(60)], fill=(50, 45, 40))
    d.rectangle([x, Y(63), x + w, Y(65)], fill=(50, 45, 40))
    for sx in range(2, 240, 14):
        d.rectangle([X(sx), Y(58), X(sx + 6), Y(65)], fill=(80, 72, 60))


def scene_summit(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(38, 68, 110))
    _stars(d, X, Y, w, h, n=10, seed=11)
    # five flags behind the table
    cols = [(0, 122, 184), (176, 42, 32), (46, 125, 50), (255, 214, 0),
            (31, 95, 168)]
    for i, c in enumerate(cols):
        fx = 22 + i * 42
        d.rectangle([X(fx), Y(8), X(fx + 2), Y(30)], fill=(220, 220, 210))
        d.rectangle([X(fx + 2), Y(8), X(fx + 30), Y(20)], fill=c)
    # long summit table
    d.ellipse([X(14), Y(34), X(228), Y(58)], fill=(120, 80, 50))
    d.ellipse([X(14), Y(34), X(228), Y(46)], fill=(150, 102, 62))
    # five seated figures
    for i in range(5):
        fx = 34 + i * 40
        d.ellipse([X(fx), Y(24), X(fx + 16), Y(38)], fill=(240, 210, 180))
        d.polygon([(X(fx), Y(38)), (X(fx + 8), Y(28)), (X(fx + 16), Y(38))],
                  fill=(40, 40, 60))
    # name plates on the table
    for i in range(5):
        fx = 30 + i * 40
        d.rectangle([X(fx), Y(48), X(fx + 22), Y(55)], fill=(255, 255, 240))


def scene_chess(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(70, 50, 35))
    # board 8x8, sized to fit the panel: u and v units differ, so use
    # separate cell widths/heights rather than square cells in u-units
    bx0, by0 = X(96), Y(4)
    cell_w = (X(146) - bx0) / 8.0
    cell_h = (Y(60) - by0) / 8.0
    for r in range(8):
        for c in range(8):
            col = (240, 225, 200) if (r + c) % 2 == 0 else (60, 45, 35)
            d.rectangle([bx0 + c * cell_w, by0 + r * cell_h,
                         bx0 + (c + 1) * cell_w, by0 + (r + 1) * cell_h],
                        fill=col)
    # white king (left) and black king (right) as simple crowns
    for kx, col, crown in ((X(14), (250, 250, 245), (200, 170, 60)),
                           (X(200), (30, 30, 30), (200, 170, 60))):
        d.ellipse([kx, Y(18), kx + w * 0.13, Y(52)], fill=col)
        d.polygon([(kx, Y(24)), (kx + w * 0.03, Y(8)),
                   (kx + w * 0.065, Y(22)), (kx + w * 0.10, Y(8)),
                   (kx + w * 0.13, Y(24))], fill=crown)
    # a few pawns on the board
    for px, py, col in ((3, 6, (250, 250, 245)), (5, 6, (250, 250, 245)),
                        (4, 1, (30, 30, 30)), (6, 1, (30, 30, 30))):
        cx, cy = bx0 + (px + 0.5) * cell_w, by0 + (py + 0.5) * cell_h
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)


def scene_bank(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(24, 48, 80))
    # rising rate arrow chart
    pts = [(X(20), Y(52)), (X(70), Y(46)), (X(120), Y(50)),
           (X(170), Y(30)), (X(220), Y(16))]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=(255, 214, 120), width=4)
    d.polygon([(X(220), Y(16)), (X(206), Y(12)), (X(212), Y(26))],
              fill=(255, 214, 120))
    # central bank building
    d.rectangle([X(86), Y(38), X(156), Y(62)], fill=(225, 215, 195))
    d.polygon([(X(80), Y(38)), (X(121), Y(22)), (X(162), Y(38))],
              fill=(200, 60, 50))
    for cx in (92, 110, 128, 144):
        d.rectangle([X(cx), Y(40), X(cx + 6), Y(62)], fill=(180, 170, 150))
    d.rectangle([X(70), Y(62), X(172), Y(66)], fill=(200, 190, 170))


def scene_chart(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 228))
    # bar chart of monthly jobs, last bar tallest
    vals = [26, 32, 24, 38, 30, 44, 36, 52]
    for i, v in enumerate(vals):
        bx = 18 + i * 26
        col = (31, 95, 168) if i < len(vals) - 1 else (34, 140, 70)
        d.rectangle([X(bx), Y(60 - v), X(bx + 18), Y(60)], fill=col)
    d.line([(x, Y(60)), (x + w, Y(60))], fill=(60, 60, 60), width=2)
    # trend arrow up
    d.line([(X(18), Y(46)), (X(222), Y(10))], fill=(34, 140, 70), width=4)
    d.polygon([(X(222), Y(10)), (X(206), Y(8)), (X(216), Y(22))],
              fill=(34, 140, 70))


def scene_coin(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(20, 24, 40))
    # falling red line
    pts = [(X(10), Y(12)), (X(60), Y(22)), (X(110), Y(20)),
           (X(160), Y(40)), (X(210), Y(54))]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=(220, 60, 50), width=4)
    d.polygon([(X(210), Y(54)), (X(198), Y(46)), (X(200), Y(60))],
              fill=(220, 60, 50))
    # gold coin (radius tied to panel height so it cannot overflow)
    cx, cy, r = X(150), Y(26), h * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 200, 60))
    d.ellipse([cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75],
              outline=(180, 130, 20), width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(180, 130, 20))
    # gold bars bottom right
    for i, (bx, by) in enumerate(((150, 48), (176, 48), (163, 38))):
        d.polygon([(X(bx), Y(by)), (X(bx + 26), Y(by)), (X(bx + 22), Y(by + 9)),
                   (X(bx + 4), Y(by + 9))], fill=(255, 214, 120))


def scene_flags(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 228))
    # row of ten small flags
    cols = [(31, 95, 168), (176, 42, 32), (46, 125, 50), (255, 214, 0),
            (122, 63, 160), (10, 122, 92), (0, 119, 163), (194, 106, 0),
            (138, 90, 0), (106, 27, 154)]
    for i, c in enumerate(cols):
        fx = 8 + i * 23
        d.rectangle([X(fx), Y(10), X(fx + 2), Y(34)], fill=(90, 85, 75))
        d.rectangle([X(fx + 2), Y(10), X(fx + 20), Y(20)], fill=c)
    # conference hall with dome
    d.rectangle([X(60), Y(40), X(182), Y(62)], fill=(200, 190, 170))
    d.pieslice([X(96), Y(14), X(146), Y(46)], 180, 360, fill=(31, 95, 168))
    d.rectangle([X(119), Y(8), X(123), Y(18)], fill=(31, 95, 168))
    for cx in (70, 92, 114, 136, 158):
        d.rectangle([X(cx), Y(46), X(cx + 10), Y(62)], fill=(150, 140, 125))


def scene_snooker(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(60, 40, 28))
    # table
    d.rounded_rectangle([X(10), Y(10), X(232), Y(56)], radius=8,
                        fill=(20, 120, 70))
    d.rounded_rectangle([X(16), Y(15), X(226), Y(51)], radius=6,
                        outline=(220, 200, 150), width=2)
    # pockets
    for px, py in ((16, 15), (121, 15), (226, 15), (16, 51), (121, 51),
                   (226, 51)):
        d.ellipse([X(px) - 4, Y(py) - 3, X(px) + 4, Y(py) + 3],
                  fill=(10, 10, 10))
    # balls triangle + cue ball
    cols = [(220, 40, 40), (30, 30, 30), (255, 220, 0), (40, 80, 200),
            (255, 140, 0), (0, 160, 90), (150, 60, 150)]
    for i, c in enumerate(cols):
        bx, by = X(150 + (i % 3) * 12), Y(24 + (i // 3) * 10)
        d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=c)
    d.ellipse([X(52) - 5, Y(33) - 5, X(52) + 5, Y(33) + 5],
              fill=(250, 250, 245))
    # cue
    d.line([(X(20), Y(52)), (X(48), Y(36))], fill=(200, 170, 120), width=4)


def scene_tv(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 46))
    _stars(d, X, Y, w, h, n=10, seed=5)
    # big television
    d.rounded_rectangle([X(48), Y(8), X(194), Y(52)], radius=6,
                        fill=(15, 15, 25), outline=(200, 200, 200), width=3)
    d.polygon([(X(104), Y(18)), (X(104), Y(42)), (X(132), Y(30))],
              fill=(220, 60, 60))
    d.rectangle([X(112), Y(54), X(130), Y(60)], fill=(120, 120, 130))
    d.rectangle([X(96), Y(60), X(146), Y(63)], fill=(120, 120, 130))
    # clapperboard
    d.rectangle([X(14), Y(40), X(52), Y(60)], fill=(240, 240, 230))
    d.polygon([(X(14), Y(40)), (X(52), Y(40)), (X(52), Y(47)),
               (X(14), Y(47))], fill=(30, 30, 30))
    for i in range(4):
        d.polygon([(X(16 + i * 9), Y(40)), (X(22 + i * 9), Y(40)),
                   (X(18 + i * 9), Y(47)), (X(14 + i * 9), Y(47))],
                  fill=(240, 240, 230))
    # film strip on the right
    for i in range(3):
        d.rectangle([X(206), Y(12 + i * 14), X(228), Y(22 + i * 14)],
                    fill=(220, 220, 210))


def scene_retreat(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(235, 245, 235))
    # two flag poles: Malaysia (red/white/blue) and Singapore (red/white)
    d.rectangle([X(30), Y(8), X(33), Y(58)], fill=(90, 85, 75))
    d.rectangle([X(33), Y(8), X(80), Y(24)], fill=(200, 40, 40))
    d.rectangle([X(33), Y(16), X(80), Y(20)], fill=(255, 255, 255))
    d.rectangle([X(33), Y(8), X(52), Y(16)], fill=(31, 58, 120))
    d.rectangle([X(210), Y(8), X(213), Y(58)], fill=(90, 85, 75))
    d.rectangle([X(166), Y(8), X(210), Y(16)], fill=(220, 40, 40))
    d.rectangle([X(166), Y(16), X(210), Y(24)], fill=(255, 255, 255))
    # handshake: two arms meeting in the middle
    d.polygon([(X(70), Y(48)), (X(112), Y(34)), (X(122), Y(42)),
               (X(84), Y(56))], fill=(240, 210, 180))
    d.polygon([(X(172), Y(48)), (X(130), Y(34)), (X(120), Y(42)),
               (X(158), Y(56))], fill=(210, 170, 140))
    d.ellipse([X(112), Y(32), X(132), Y(48)], fill=(250, 225, 195))
    # hills behind
    d.polygon([(x, Y(58)), (X(80), Y(46)), (X(160), Y(58)), (x + w, Y(52)),
               (x + w, Y(66)), (x, Y(66))], fill=(120, 160, 110))


def scene_fibre(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 48))
    # apartment blocks with lit windows
    for bx, bw, bh in ((14, 46, 44), (66, 38, 56), (110, 50, 38),
                       (166, 40, 50), (212, 22, 34)):
        d.rectangle([X(bx), Y(62 - bh), X(bx + bw), Y(62)],
                    fill=(50, 70, 100))
        for wx in range(bx + 6, bx + bw - 6, 12):
            for wy in range(62 - bh + 6, 56, 12):
                if (wx + wy) % 24 == 0:
                    d.rectangle([X(wx), Y(wy), X(wx + 6), Y(wy + 7)],
                                fill=(255, 214, 120))
    # glowing fibre strands sweeping across
    for i, col in enumerate(((0, 200, 255), (120, 255, 180), (255, 120, 220))):
        pts = [(X(8 + j * 24), Y(14 + i * 8 + (j % 2) * 4))
               for j in range(10)]
        d.line(pts, fill=col, width=3)
    d.ellipse([X(216), Y(6), X(234), Y(20)], fill=(0, 200, 255))


def scene_phone(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 228))
    # phone
    d.rounded_rectangle([X(88), Y(6), X(154), Y(62)], radius=8,
                        fill=(25, 25, 35))
    d.rectangle([X(94), Y(12), X(148), Y(56)], fill=(220, 235, 245))
    # hostile chat bubbles on the screen
    d.rounded_rectangle([X(98), Y(16), X(132), Y(26)], radius=4,
                        fill=(220, 60, 50))
    d.rounded_rectangle([X(104), Y(30), X(144), Y(40)], radius=4,
                        fill=(220, 60, 50))
    d.rounded_rectangle([X(98), Y(44), X(124), Y(52)], radius=4,
                        fill=(180, 180, 180))
    # warning triangle
    d.polygon([(X(188), Y(14)), (X(204), Y(38)), (X(172), Y(38))],
              fill=(255, 190, 0))
    d.rectangle([X(186), Y(24), X(190), Y(32)], fill=(30, 30, 30))
    d.rectangle([X(186), Y(34), X(190), Y(37)], fill=(30, 30, 30))
    # small laptop
    d.rectangle([X(20), Y(40), X(66), Y(56)], fill=(90, 100, 120))
    d.polygon([(X(16), Y(56)), (X(70), Y(56)), (X(76), Y(62)),
               (X(10), Y(62))], fill=(60, 70, 85))


def scene_truck(d, x, y, w, h):
    X, Y = _norm(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(235, 242, 235))
    # road
    d.rectangle([x, Y(52), x + w, Y(66)], fill=(90, 90, 95))
    for sx in range(6, 240, 28):
        d.rectangle([X(sx), Y(58), X(sx + 14), Y(61)], fill=(255, 255, 255))
    # recycling truck
    d.rectangle([X(30), Y(24), X(150), Y(52)], fill=(34, 140, 70))
    d.rectangle([X(150), Y(32), X(186), Y(52)], fill=(20, 110, 60))
    d.rectangle([X(158), Y(35), X(178), Y(44)], fill=(200, 230, 245))
    d.ellipse([X(56), Y(48), X(76), Y(62)], fill=(25, 25, 25))
    d.ellipse([X(120), Y(48), X(140), Y(62)], fill=(25, 25, 25))
    d.ellipse([X(164), Y(48), X(182), Y(62)], fill=(25, 25, 25))
    # recycling arrows on the cargo box
    for i, ang in enumerate((0, 120, 240)):
        cx, cy = X(90), Y(36)
        a = math.radians(ang)
        px, py = cx + 12 * math.cos(a), cy + 10 * math.sin(a)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 255, 255))
    # bins
    for bx, col in ((200, (31, 95, 168)), (216, (255, 214, 0))):
        d.rectangle([X(bx), Y(38), X(bx + 14), Y(52)], fill=col)


SCENES = {
    "train": scene_train, "summit": scene_summit, "chess": scene_chess,
    "bank": scene_bank, "chart": scene_chart, "coin": scene_coin,
    "flags": scene_flags, "snooker": scene_snooker, "tv": scene_tv,
    "retreat": scene_retreat, "fibre": scene_fibre, "phone": scene_phone,
    "truck": scene_truck,
}

# --------------------------------------------------------------------------
# Hand-drawn continents: lists of (lon, lat). Islands as ellipses.
# --------------------------------------------------------------------------

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 44), (-70, 42),
     (-75, 35), (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-92, 15),
     (-86, 12), (-83, 9), (-79, 9), (-83, 14), (-90, 14), (-97, 16),
     (-105, 20), (-110, 23), (-114, 29), (-120, 34), (-125, 40),
     (-124, 48), (-130, 55), (-145, 60), (-158, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76),
     (-40, 80), (-55, 76), (-58, 70), (-55, 64)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
     (-70, -54), (-66, -55), (-65, -48), (-62, -41), (-58, -35),
     (-52, -32), (-48, -28), (-41, -23), (-39, -17), (-35, -9),
     (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4), (-58, 6),
     (-62, 9), (-68, 11), (-72, 12), (-77, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (-1, 49), (2, 51), (5, 53), (8, 57),
     (10, 58), (6, 60), (12, 65), (18, 69), (26, 71), (31, 70), (30, 65),
     (28, 61), (23, 59), (21, 55), (18, 54), (12, 54), (8, 54), (5, 50),
     (0, 46), (-2, 43), (-6, 38), (-9, 37)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-16, 12),
     (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (13, 0),
     (12, -5), (13, -12), (12, -18), (15, -27), (18, -33), (20, -35),
     (26, -34), (32, -29), (35, -24), (40, -16), (40, -11), (42, -4),
     (46, -1), (51, 2), (51, 11), (48, 11), (44, 11), (40, 15), (38, 18),
     (37, 22), (35, 28), (32, 31), (30, 32), (25, 32), (20, 32),
     (15, 32), (11, 34), (10, 37), (5, 37), (0, 36), (-6, 35)],
    [(30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 69), (170, 67), (178, 65), (170, 60), (162, 56), (158, 52),
     (150, 59), (142, 50), (140, 45), (135, 43), (130, 40), (127, 35),
     (122, 32), (120, 28), (115, 23), (110, 20), (108, 15), (105, 10),
     (103, 7), (100, 6), (98, 10), (95, 15), (92, 21), (89, 22), (86, 20),
     (82, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25),
     (61, 25), (57, 26), (54, 27), (52, 29), (50, 30), (48, 30),
     (44, 29), (42, 33), (39, 36), (36, 36), (33, 35), (30, 36),
     (28, 41), (27, 41), (23, 40), (23, 36), (26, 38), (28, 42),
     (30, 45), (28, 48), (30, 52), (32, 55), (35, 58), (32, 62),
     (30, 65)],
    [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33),
     (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -11), (140, -17), (136, -15), (135, -12),
     (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)],
]

ISLANDS = [
    (-2, 54, 3, 4), (140, 38, 2, 5), (141, 43, 2, 3), (172, -41, 2, 4),
    (167, -45, 2, 3), (47, -19, 2, 5), (-18, 65, 3, 2), (80, 7, 1, 2),
    (105, -2, 3, 2), (113, -3, 3, 2), (120, -2, 3, 2), (127, 0, 2, 2),
    (100, 13, 2, 3), (96, 16, 2, 3), (124, 10, 2, 2),
]


def project(lon, lat, box):
    mx, my, mw, mh = box
    px = mx + (lon + 170) / 360.0 * mw
    py = my + (85 - lat) / 145.0 * mh
    return px, py


def draw_map(d, box, stories13):
    mx, my, mw, mh = box
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    # graticule
    for lon in range(-150, 181, 30):
        px, _ = project(lon, 0, box)
        d.line([(px, my), (px, my + mh)], fill=(200, 216, 224), width=1)
    for lat in (-40, 0, 40):
        _, py = project(0, lat, box)
        d.line([(mx, py), (mx + mw, py)], fill=(200, 216, 224), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [project(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    for lon, lat, rx, ry in ISLANDS:
        cx, cy = project(lon, lat, box)
        sx = rx / 360.0 * mw
        sy = ry / 145.0 * mh
        d.ellipse([cx - sx, cy - sy, cx + sx, cy + sy], fill=LAND,
                  outline=LAND_LINE)
    # pins + spiral-placed numbered badges
    placed = []
    for s in stories13:
        px, py = project(s["lon"], s["lat"], box)
        px = min(max(px, mx + 4), mx + mw - 4)
        py = min(max(py, my + 4), my + mh - 4)
        col = REGION_COLORS[s["region"]]
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col,
                  outline=(255, 255, 255))
        bx, by = None, None
        for radius in range(11, 48, 4):
            for k in range(12):
                ang = 2 * math.pi * k / 12.0
                cx = px + radius * math.cos(ang)
                cy = py + radius * math.sin(ang) - 4
                if not (mx + 10 <= cx <= mx + mw - 10
                        and my + 10 <= cy <= my + mh - 10):
                    continue
                if all((cx - qx) ** 2 + (cy - qy) ** 2 >= 17 ** 2
                       for qx, qy in placed):
                    bx, by = cx, cy
                    break
            if bx is not None:
                break
        if bx is None:
            bx, by = px + 14, py - 14
        placed.append((bx, by))
        d.line([(px, py), (bx, by)], fill=(90, 85, 75), width=1)
        d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=col,
                  outline=(255, 255, 255))
        label = str(s["n"])
        f = font(FONT_SANS_B, 10)
        lw = d.textlength(label, font=f)
        d.text((bx - lw / 2, by - 6), label, font=f, fill=(255, 255, 255))
    return placed


# --------------------------------------------------------------------------
# Page assembly
# --------------------------------------------------------------------------

def badge_pill(d, x, y, text, size=10):
    f = font(FONT_SANS_B, size)
    w = d.textlength(text, font=f) + 12
    col = BADGE_COLORS.get(text, (110, 110, 110))
    rrect(d, [x, y, x + w, y + size + 8], 4, fill=col)
    d.text((x + 6, y + 4), text, font=f, fill=(255, 255, 255))
    return w


def draw_banner(d, x, y, w, banner, sub):
    """Dark banner strip over the top of an art panel."""
    bh = 20
    d.rectangle([x, y, x + w, y + bh], fill=(20, 20, 24))
    f = font(FONT_SANS_B, 10)
    d.text((x + 6, y + 4), trunc(d, banner, f, w - 12), font=f,
           fill=(255, 214, 120))
    if sub:
        f2 = font(FONT_SANS, 9)
        sw = d.textlength(sub, font=f2)
        d.text((x + w - sw - 6, y + 5), sub, font=f2, fill=(220, 220, 210))


def draw_lead(d, s, x, y, w, h):
    art_h = 75
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=CARD_LINE)
    SCENES[s["scene"]](d, x + 1, y + 1, w - 2, art_h)
    draw_banner(d, x + 1, y + 1, w - 2, s["banner"], s.get("banner_sub", ""))
    # caption strip at the bottom of the art
    cap = s.get("caption", "")
    if cap:
        f = font(FONT_SANS_I, 9)
        d.rectangle([x + 1, y + art_h - 15, x + w - 1, y + art_h + 1],
                    fill=(20, 20, 24))
        d.text((x + 7, y + art_h - 13),
               trunc(d, cap, f, w - 14), font=f, fill=(220, 220, 210))
    ty = y + art_h + 4
    # place + badge row
    fplace = font(FONT_SANS_B, 10)
    place = s["place"]
    d.text((x + 7, ty), trunc(d, place, fplace, w - 70), font=fplace,
           fill=RED)
    badge_pill(d, x + w - 62, ty - 1, s["badge"])
    ty += 14
    # headline, 30px serif bold, max 2 lines
    fh = font(FONT_SERIF, 30)
    lines = wrap(d, s["headline"], fh, w - 14)
    for ln in lines[:2]:
        d.text((x + 7, ty), ln, font=fh, fill=INK)
        ty += 33
    # detail, 12px, max 2 lines
    fd = font(FONT_SANS, 12)
    for ln in wrap(d, s["detail"], fd, w - 14)[:2]:
        d.text((x + 7, ty), ln, font=fd, fill=INK)
        ty += 15
    ty += 2
    # WHY IT MATTERS
    fw = font(FONT_SANS_I, 10)
    d.text((x + 7, ty), "WHY IT MATTERS:", font=font(FONT_SANS_B, 10),
           fill=RED)
    ty += 13
    for ln in wrap(d, s["why"], fw, w - 14)[:2]:
        d.text((x + 7, ty), ln, font=fw, fill=(70, 65, 58))
        ty += 13
    # source at the bottom
    fs = font(FONT_SANS_I, 10)
    d.text((x + 7, y + h - 13), "Source: " + s["source"], font=fs,
           fill=MUTED)
    return ty


def draw_card(d, s, x, y, w, h):
    art_h = 42
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=CARD_LINE)
    SCENES[s["scene"]](d, x + 1, y + 1, w - 2, art_h)
    draw_banner(d, x + 1, y + 1, w - 2, s["banner"], "")
    ty = y + art_h + 4
    fh = font(FONT_SANS_B, 16)
    for ln in wrap(d, s["headline"], fh, w - 12)[:2]:
        d.text((x + 6, ty), ln, font=fh, fill=INK)
        ty += 18
    fd = font(FONT_SANS, 12)
    for ln in wrap(d, s["detail"], fd, w - 12)[:2]:
        d.text((x + 6, ty), ln, font=fd, fill=INK)
        ty += 13
    fs = font(FONT_SANS_I, 10)
    d.text((x + 6, y + h - 12), s["place"].title() + " \u00b7 " + s["source"],
           font=fs, fill=MUTED)
    return ty


def build(also_count):
    """Render the page showing the first `also_count` ALSO stories."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    shown = stories.STORIES[:13 + also_count]
    counts = Counter(s["region"] for s in shown)
    fields = sorted({s["field"] for s in shown})
    n_shown = len(shown)

    y = 8
    # ---- masthead ----
    ft = font(FONT_SERIF, 40)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=ft)) / 2, y), title, font=ft,
           fill=INK)
    y += 42
    fd = font(FONT_SERIF, 20)
    date = stories.DAY_NAME.upper()
    d.text(((W - d.textlength(date, font=fd)) / 2, y), date, font=fd,
           fill=RED)
    y += 24
    fdek = font(FONT_SANS, 12)
    d.text(((W - d.textlength(stories.DEK, font=fdek)) / 2, y),
           stories.DEK, font=fdek, fill=(70, 65, 58))
    y += 16
    fcount = font(FONT_SANS_B, 11)
    cline = (f"{n_shown} STORIES \u00b7 {len(counts)} REGIONS \u00b7 "
             f"{len(fields)} FIELDS \u00b7 EVERY ONE FIRST REPORTED "
             f"FRI 4 DEC 2026")
    d.text(((W - d.textlength(cline, font=fcount)) / 2, y), cline,
           font=fcount, fill=RED)
    y += 16
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 6

    # ---- six-number strip ----
    fsv = font(FONT_SANS_B, 21)
    fsl = font(FONT_SANS, 10)
    cell_w = CONTENT_W / 6.0
    top = y
    for i, (val, lab) in enumerate(stories.STATS):
        cx = MARGIN + i * cell_w
        d.text((cx + (cell_w - d.textlength(val, font=fsv)) / 2, top), val,
               font=fsv, fill=NAVY)
        for j, ln in enumerate(wrap(d, lab, fsl, cell_w - 10)):
            d.text((cx + (cell_w - d.textlength(ln, font=fsl)) / 2,
                    top + 24 + j * 12), ln, font=fsl, fill=(70, 65, 58))
        if i:
            d.line([(cx, top + 2), (cx, top + 42)], fill=RULE, width=1)
    y = top + 46
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 5

    # ---- region chips ----
    fchip = font(FONT_SANS_B, 11)
    cx = MARGIN
    for region in sorted(counts, key=lambda r: -counts[r]):
        label = f"{region} {counts[region]}"
        wch = d.textlength(label, font=fchip) + 14
        rrect(d, [cx, y, cx + wch, y + 18], 9, fill=REGION_COLORS[region])
        d.text((cx + 7, y + 3), label, font=fchip, fill=(255, 255, 255))
        cx += wch + 6
    y += 22
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 5

    # ---- timeline ----
    ftl = font(FONT_SANS_B, 11)
    d.text((MARGIN, y), "THE DAY IN UTC", font=ftl, fill=RED)
    tx = MARGIN + 110
    ftime = font(FONT_SANS_B, 11)
    flab = font(FONT_SANS, 11)
    for t, lab in stories.TIMELINE:
        d.text((tx, y), t, font=ftime, fill=INK)
        tx += d.textlength(t, font=ftime) + 4
        d.text((tx, y), lab, font=flab, fill=(70, 65, 58))
        tx += d.textlength(lab, font=flab) + 14
        d.ellipse([tx - 8, y + 5, tx - 4, y + 9], fill=RED)
    y += 17

    # ---- 3 leads ----
    lead_w = (CONTENT_W - 2 * 12) / 3.0
    lead_h = 243
    for i, s in enumerate(stories.STORIES[:3]):
        draw_lead(d, s, MARGIN + i * (lead_w + 12), y, lead_w, lead_h)
    y += lead_h + 4

    # ---- 10 cards, 2 rows x 5 ----
    card_w = (CONTENT_W - 4 * 8) / 5.0
    card_h = 120
    for row in range(2):
        for col in range(5):
            s = stories.STORIES[3 + row * 5 + col]
            draw_card(d, s, MARGIN + col * (card_w + 8), y, card_w, card_h)
        y += card_h + 4
    y -= 4

    # ---- map + ALSO ----
    y += 4
    map_x, map_w = MARGIN, 322
    also_x = map_x + map_w + 10
    also_w = W - MARGIN - also_x
    fsec = font(FONT_SANS_B, 12)
    d.text((map_x, y), "WHERE IT HAPPENED \u00b7 STORIES 1\u201313",
           font=fsec, fill=INK)
    d.text((also_x, y), "ALSO ON FRIDAY \u2014 MORE STORIES, NUMBERED",
           font=fsec, fill=INK)
    y += 15
    map_top = y
    map_h = 168
    draw_map(d, (map_x, map_top, map_w, map_h), stories.STORIES[:13])
    d.text((map_x, map_top + map_h + 2),
           "1\u201313 = the drawn stories \u00b7 positions approximate",
           font=font(FONT_SANS_I, 10), fill=MUTED)
    # ALSO two columns
    also = stories.STORIES[13:13 + also_count]
    per_col = (also_count + 1) // 2
    fn = font(FONT_SANS_B, 12)
    ftxt = font(FONT_SANS, 12)
    col_w = (also_w - 10) / 2.0
    for ci in range(2):
        chunk = also[ci * per_col:(ci + 1) * per_col]
        ay = map_top
        for s in chunk:
            num = str(s["n"])
            col = REGION_COLORS[s["region"]]
            d.text((also_x + ci * (col_w + 10), ay), num, font=fn, fill=col)
            nx = also_x + ci * (col_w + 10) + d.textlength(num, font=fn) + 5
            line = f"{s['place']} \u2014 {s['headline']}"
            d.text((nx, ay), trunc(d, line, ftxt, col_w - (nx - (also_x + ci * (col_w + 10)))), font=ftxt, fill=INK)
            ay += 14
    y = map_top + map_h + 16

    # ---- DATE CHECK ----
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 4
    fdc_t = font(FONT_SANS_B, 11)
    d.text((MARGIN, y), "DATE CHECK", font=fdc_t, fill=RED)
    y += 13
    fdc = font(FONT_SANS, 11)
    for ln in wrap(d, stories.DATE_CHECK, fdc, CONTENT_W):
        d.text((MARGIN, y), ln, font=fdc, fill=(70, 65, 58))
        y += 11
    fny = font(FONT_SANS_I, 11)
    for ln in wrap(d, "Not yet: " + stories.NOT_YET, fny, CONTENT_W):
        d.text((MARGIN, y), ln, font=fny, fill=(70, 65, 58))
        y += 11
    y += 2

    # ---- HOW SURE + footer ----
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 3
    fhs = font(FONT_SANS, 10)
    parts = "HOW SURE:  " + "  \u00b7  ".join(
        f"{k} \u2014 {v}" for k, v in stories.HOW_SURE)
    d.text((MARGIN, y), trunc(d, parts, fhs, CONTENT_W), font=fhs,
           fill=MUTED)
    y += 11
    d.text((MARGIN, y),
           "Drawings original, made for this page. Sources named per story.",
           font=fhs, fill=MUTED)
    y += 11
    return img, y, n_shown, len(counts), len(fields)


def main():
    total_also = len(stories.STORIES) - 13
    also = total_also
    while also >= 0:
        img, bottom, n_shown, n_regions, n_fields = build(also)
        if bottom <= H - 2:
            break
        also -= 1
    if also < 0:
        raise SystemExit("page does not fit even with no ALSO items")
    img.save("entry.png", optimize=True)
    print(f"entry.png: ALSO shown={also} bottom={bottom} "
          f"stories={n_shown} regions={n_regions} fields={n_fields}")


if __name__ == "__main__":
    main()
