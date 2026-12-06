#!/usr/bin/env python3
"""news-image-20261207 route C — map-led edition.

Renders one 1024x1024 broadsheet page from stories.py:
masthead, navy hero with drawn scene, LARGE numbered world map,
numbers strip, 4x3 grid of illustrated cards, one-liner strip,
UTC timeline, DATE CHECK, footer.

FIT gate: every text element is measured before it is drawn.
Any overflow is a build failure: the violation is printed and
the process exits 1. Nothing is silently truncated.
Deterministic: same stories.py in, same bytes out.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from stories import (  # noqa: E402
    STORIES, MAP_PINS, TIMELINE, DATE_CHECK, FOOTER,
)

W = H = 1024
MARGIN = 16
CONTENT_W = W - 2 * MARGIN  # 992

PAPER = (248, 244, 236)
INK = (25, 25, 25)
MUTED = (90, 86, 76)
RULE = (25, 25, 25)
CARD_LINE = (201, 194, 178)
NAVY = (22, 35, 61)
NAVY_SOFT = (58, 74, 110)
GOLD = (212, 175, 105)
RED = (166, 30, 30)
TEAL = (14, 107, 107)
NAVY_CHIP = (31, 58, 95)
LAND = (228, 221, 203)
LAND_LINE = (178, 171, 152)
ORANGE = (214, 110, 30)

FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF_B = str(FONT_DIR / "liberation" / "LiberationSerif-Bold.ttf")
SERIF = str(FONT_DIR / "liberation" / "LiberationSerif-Regular.ttf")
SERIF_I = str(FONT_DIR / "liberation" / "LiberationSerif-Italic.ttf")
SANS = str(FONT_DIR / "dejavu" / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "dejavu" / "DejaVuSans-Bold.ttf")
SANS_I = str(FONT_DIR / "liberation" / "LiberationSans-Italic.ttf")

VIOLATIONS = []


def font(path, size):
    return ImageFont.truetype(path, size)


def measure(text, path, size):
    return font(path, size).getlength(text)


def wrap(text, path, size, max_w):
    f = font(path, size)
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if f.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def require(name, text, path, size, max_w, max_lines=1):
    lines = wrap(text, path, size, max_w)
    f = font(path, size)
    for ln in lines:
        if f.getlength(ln) > max_w:
            VIOLATIONS.append(
                f"{name}: line too wide ({ln[:60]!r} at {size}px in {max_w}px)"
            )
    if len(lines) > max_lines:
        VIOLATIONS.append(
            f"{name}: {len(lines)} lines > {max_lines} "
            f"({text[:60]!r} at {size}px in {max_w}px)"
        )
    return lines


def draw_wrapped(draw, lines, x, y, path, size, fill, leading):
    f = font(path, size)
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=f, fill=fill)
    return y + len(lines) * leading


def chip(draw, x, y, label, bg, fg=(255, 255, 255), size=10, pad_x=6, pad_y=3):
    f = font(SANS_B, size)
    w = int(f.getlength(label)) + 2 * pad_x
    h = size + 2 * pad_y
    draw.rounded_rectangle([x - w, y, x, y + h], radius=2, fill=bg)
    draw.text((x - w + pad_x, y + pad_y - 1), label, font=f, fill=fg)
    return x - w


LABEL_BG = {"OFFICIAL": NAVY_CHIP, "REPORTED": TEAL, "CLAIM": RED}


def draw_pin(draw, cx, cy, num, r=10, fill=RED, fg=(255, 255, 255)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
                 outline=(255, 255, 255), width=1)
    f = font(SANS_B, 12)
    t = str(num)
    tw = f.getlength(t)
    draw.text((cx - tw / 2, cy - 8), t, font=f, fill=fg)


# ---------------------------------------------------------------- icons
def starburst(draw, cx, cy, r, fill):
    pts = []
    for i in range(16):
        ang = 3.14159 * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * __import__("math").cos(ang),
                    cy + rr * __import__("math").sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_icon(draw, kind, cx, cy, ink=(25, 25, 25), accent=RED):
    """Simple drawn pictogram centred on (cx, cy), ~52px box."""
    if kind == "ship":
        draw.polygon([(cx - 24, cy + 8), (cx + 24, cy + 8),
                      (cx + 18, cy + 20), (cx - 18, cy + 20)], fill=ink)
        for i, dx in enumerate((-16, -2, 12)):
            draw.rectangle([cx + dx, cy - 8, cx + dx + 12, cy + 6],
                           fill=(90, 86, 76) if i % 2 else NAVY_SOFT)
        draw.polygon([(cx - 6, cy - 10), (cx, cy - 24), (cx + 6, cy - 10)],
                     fill=ORANGE)
        draw.polygon([(cx + 8, cy - 8), (cx + 13, cy - 20), (cx + 18, cy - 8)],
                     fill=RED)
        draw.line([(cx - 26, cy + 22), (cx + 26, cy + 22)], fill=TEAL, width=2)
    elif kind == "mine":
        draw.polygon([(cx - 24, cy + 20), (cx, cy - 18), (cx + 24, cy + 20)],
                     fill=(150, 140, 120))
        draw.pieslice([cx - 9, cy + 2, cx + 9, cy + 20], 180, 360, fill=INK)
        draw.line([(cx - 22, cy - 14), (cx - 8, cy + 2)], fill=ink, width=2)
        draw.line([(cx - 8, cy + 2), (cx - 16, cy - 8)], fill=ink, width=2)
    elif kind == "gavel":
        draw.line([(cx - 18, cy + 18), (cx + 14, cy - 14)], fill=ink, width=4)
        draw.rectangle([cx + 2, cy - 22, cx + 22, cy - 8], fill=accent)
        draw.line([(cx - 22, cy + 22), (cx + 22, cy + 22)], fill=ink, width=3)
    elif kind == "car":
        draw.rounded_rectangle([cx - 24, cy - 2, cx + 24, cy + 12], radius=4,
                               fill=accent)
        draw.polygon([(cx - 12, cy - 2), (cx - 6, cy - 12), (cx + 10, cy - 12),
                      (cx + 16, cy - 2)], fill=ink)
        for wx in (-14, 14):
            draw.ellipse([cx + wx - 6, cy + 8, cx + wx + 6, cy + 20],
                         fill=INK)
        for i in range(4):
            draw.rectangle([cx + 8 + (i % 2) * 5, cy - 24 + (i // 2) * 5,
                            cx + 13 + (i % 2) * 5, cy - 19 + (i // 2) * 5],
                           fill=INK if (i % 2 == 0) == (i // 2 == 0) else PAPER)
        draw.line([(cx + 10, cy - 14), (cx + 10, cy - 2)], fill=ink, width=1)
    elif kind == "coin":
        draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=GOLD,
                     outline=ink, width=2)
        f = font(SANS_B, 26)
        t = "B"
        draw.text((cx - f.getlength(t) / 2, cy - 16), t, font=f, fill=INK)
        draw.line([(cx + 24, cy + 16), (cx + 24, cy - 2)], fill=TEAL, width=3)
        draw.polygon([(cx + 18, cy - 2), (cx + 30, cy - 2), (cx + 24, cy - 10)],
                     fill=TEAL)
    elif kind == "pylon":
        draw.line([(cx - 14, cy + 20), (cx - 4, cy - 18)], fill=ink, width=2)
        draw.line([(cx + 14, cy + 20), (cx + 4, cy - 18)], fill=ink, width=2)
        draw.line([(cx - 10, cy - 6), (cx + 10, cy - 6)], fill=ink, width=2)
        draw.line([(cx - 12, cy + 8), (cx + 12, cy + 8)], fill=ink, width=2)
        draw.polygon([(cx + 14, cy - 22), (cx + 4, cy - 2), (cx + 10, cy - 2),
                      (cx + 2, cy + 16), (cx + 12, cy - 6), (cx + 6, cy - 6),
                      (cx + 16, cy - 22)], fill=GOLD)
    elif kind == "houses":
        for dx, hh in ((-20, 10), (0, 16), (20, 8)):
            draw.rectangle([cx + dx - 8, cy - hh + 8, cx + dx + 8, cy + 18],
                           fill=NAVY_SOFT)
            draw.polygon([(cx + dx - 10, cy - hh + 8), (cx + dx, cy - hh - 4),
                          (cx + dx + 10, cy - hh + 8)], fill=accent)
        draw.polygon([(cx, cy - 24), (cx - 10, cy - 8), (cx + 10, cy - 8)],
                     fill=ORANGE)
        draw.text((cx - 2, cy - 10), "!", font=font(SANS_B, 12), fill=INK)
    elif kind == "missile":
        draw.polygon([(cx, cy - 24), (cx - 7, cy - 6), (cx + 7, cy - 6)],
                     fill=ink)
        draw.rectangle([cx - 7, cy - 6, cx + 7, cy + 12], fill=accent)
        draw.polygon([(cx - 7, cy + 12), (cx - 14, cy + 20), (cx - 7, cy + 14)],
                     fill=ink)
        draw.polygon([(cx + 7, cy + 12), (cx + 14, cy + 20), (cx + 7, cy + 14)],
                     fill=ink)
        for yy in (22, 26):
            draw.arc([cx - 22, cy + yy - 4, cx + 22, cy + yy + 4], 0, 180,
                     fill=TEAL, width=2)
    elif kind == "ballot":
        draw.rectangle([cx - 18, cy - 2, cx + 18, cy + 20], fill=NAVY_SOFT)
        draw.line([(cx - 10, cy + 2), (cx + 10, cy + 2)], fill=PAPER, width=2)
        draw.rectangle([cx - 10, cy - 20, cx + 10, cy - 4], fill=PAPER,
                       outline=ink, width=1)
        draw.line([(cx - 6, cy - 12), (cx - 1, cy - 6), (cx + 8, cy - 18)],
                  fill=TEAL, width=3)
    elif kind == "chip":
        draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=ink)
        draw.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)
        for d in (-10, 0, 10):
            draw.line([(cx + d, cy - 20), (cx + d, cy - 14)], fill=ink, width=2)
            draw.line([(cx + d, cy + 14), (cx + d, cy + 20)], fill=ink, width=2)
            draw.line([(cx - 20, cy + d), (cx - 14, cy + d)], fill=ink, width=2)
            draw.line([(cx + 14, cy + d), (cx + 20, cy + d)], fill=ink, width=2)
    elif kind == "beach":
        draw.pieslice([cx - 20, cy - 18, cx + 20, cy + 6], 180, 360, fill=accent)
        draw.line([(cx, cy - 6), (cx, cy + 16)], fill=ink, width=2)
        for yy in (20, 25):
            draw.arc([cx - 22, cy + yy - 4, cx + 22, cy + yy + 4], 0, 180,
                     fill=TEAL, width=2)
    elif kind == "laptop":
        draw.rectangle([cx - 20, cy - 14, cx + 20, cy + 10], fill=ink)
        draw.rectangle([cx - 16, cy - 10, cx + 16, cy + 6], fill=PAPER)
        draw.arc([cx - 6, cy - 4, cx + 6, cy + 8], 180, 360, fill=TEAL, width=2)
        draw.rectangle([cx - 8, cy + 2, cx + 8, cy + 12], fill=TEAL)
        draw.line([(cx - 24, cy + 14), (cx + 24, cy + 14)], fill=ink, width=3)
    elif kind == "blast":
        draw.polygon([(cx - 22, cy + 20), (cx - 22, cy - 8), (cx - 12, cy - 8),
                      (cx - 12, cy - 16), (cx - 2, cy - 16), (cx - 2, cy + 20)],
                     fill=NAVY_SOFT)
        draw.polygon([(cx + 4, cy + 20), (cx + 4, cy - 2), (cx + 14, cy - 2),
                      (cx + 14, cy - 12), (cx + 22, cy - 12), (cx + 22, cy + 20)],
                     fill=NAVY_SOFT)
        starburst(draw, cx + 2, cy - 6, 14, ORANGE)
        draw.ellipse([cx - 14, cy - 26, cx + 2, cy - 12], fill=(120, 118, 110))


# ---------------------------------------------------------------- sections
def draw_masthead(draw):
    title = "THE WORLD IN ONE PAGE"
    require("masthead title", title, SERIF_B, 38, 620)
    draw_wrapped(draw, [title], MARGIN, 8, SERIF_B, 38, INK, 44)
    date = "MONDAY 7 DECEMBER 2026"
    dw = measure(date, SERIF_B, 20)
    draw.text((W - MARGIN - dw, 14), date, font=font(SERIF_B, 20), fill=INK)
    sub = "THE DAY'S NEWS, IN ONE IMAGE"
    require("masthead sub", sub, SANS_B, 11, 400)
    draw.text((MARGIN, 52), sub, font=font(SANS_B, 11), fill=MUTED)
    meta = "30 STORIES  ·  7 REGIONS  ·  13 ILLUSTRATED  ·  8 CLAIMS FLAGGED"
    mw = measure(meta, SANS_B, 11)
    draw.text((W - MARGIN - mw, 52), meta, font=font(SANS_B, 11), fill=MUTED)
    draw.line([(MARGIN, 68), (W - MARGIN, 68)], fill=RULE, width=2)
    draw.line([(MARGIN, 71), (W - MARGIN, 71)], fill=RULE, width=1)


def draw_hero(draw, story):
    x0, y0, x1, y1 = MARGIN, 76, W - MARGIN, 188
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    draw_pin(draw, x0 + 22, y0 + 24, story["id"], r=13, fill=GOLD, fg=NAVY)
    head = story["headline"]
    lines = require("hero headline", head, SERIF_B, 30, 640, max_lines=1)
    draw_wrapped(draw, lines, x0 + 44, y0 + 8, SERIF_B, 30, (255, 255, 255), 36)
    body_w = 640
    blines = require("hero body", story["body"], SANS, 14, body_w, max_lines=2)
    y = draw_wrapped(draw, blines, x0 + 44, y0 + 44, SANS, 14,
                     (232, 232, 232), 17)
    why = "WHY IT MATTERS: " + story["why"]
    wlines = require("hero why", why, SANS_I, 13, body_w, max_lines=1)
    y = draw_wrapped(draw, wlines, x0 + 44, y + 5, SANS_I, 13, GOLD, 16)
    src = story["source"] + "  ·  OFFICIAL"
    require("hero source", src, SANS, 10, body_w, max_lines=1)
    draw.text((x0 + 44, y + 4), src, font=font(SANS, 10), fill=(180, 190, 210))
    # Right illustration: Gaza skyline at dawn, blast over a rooftop.
    bx0, bx1 = 740, x1 - 14
    draw.line([(bx0 - 12, y0 + 14), (bx0 - 12, y1 - 14)], fill=NAVY_SOFT, width=1)
    ix, iy = (bx0 + bx1) // 2, (y0 + y1) // 2 + 6
    draw.polygon([(bx0, y1 - 14), (bx0, iy - 30), (bx0 + 26, iy - 30),
                  (bx0 + 26, iy - 44), (bx0 + 40, iy - 44), (bx0 + 40, iy - 30),
                  (bx0 + 70, iy - 30), (bx0 + 70, iy - 52), (bx0 + 88, iy - 52),
                  (bx0 + 88, iy - 30), (bx0 + 120, iy - 30), (bx0 + 120, iy - 40),
                  (bx0 + 140, iy - 40), (bx0 + 140, iy - 30), (bx1, iy - 30),
                  (bx1, y1 - 14)], fill=NAVY_SOFT)
    for wx in range(bx0 + 8, bx1 - 4, 14):
        for wy in range(iy - 24, y1 - 22, 12):
            draw.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD)
    starburst(draw, bx0 + 100, iy - 58, 16, (255, 180, 60))
    draw.ellipse([bx0 + 116, iy - 66, bx0 + 136, iy - 48], fill=(150, 148, 140))
    draw.ellipse([bx0 + 84, iy - 70, bx0 + 100, iy - 56], fill=(120, 118, 110))
    cap = "GAZA CITY, BEFORE DAWN"
    cw = measure(cap, SANS_B, 9)
    draw.text(((bx0 + bx1 - cw) / 2, y1 - 12), cap, font=font(SANS_B, 9),
              fill=(180, 190, 210))


# World map: rough continent polygons in (lon, lat).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-85, 70), (-80, 62),
     (-75, 45), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-95, 29),
     (-105, 22), (-110, 25), (-120, 35), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-40, -20),
     (-48, -28), (-55, -35), (-65, -45), (-70, -52), (-73, -40), (-75, -20),
     (-80, -5)],
    [(-18, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -28), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (32, 68), (40, 68),
     (44, 60), (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (20, 40),
     (15, 44), (12, 44), (8, 44), (3, 42), (0, 39), (-2, 37), (-6, 36)],
    [(32, 68), (45, 68), (60, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (155, 50),
     (142, 45), (140, 40), (135, 35), (127, 33), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
     (75, 8), (72, 20), (65, 25), (60, 25), (55, 26), (50, 29), (45, 30),
     (40, 32), (35, 36), (32, 40), (30, 42), (32, 46), (30, 50), (28, 55),
     (30, 60)],
    [(114, -22), (114, -32), (120, -34), (130, -32), (140, -38), (145, -38),
     (150, -37), (153, -27), (150, -22), (145, -15), (142, -11), (137, -12),
     (135, -15), (130, -13), (126, -14), (122, -17), (118, -20)],
]

MAP_Y0, MAP_Y1 = 212, 362


def project(lon, lat):
    x = MARGIN + (lon + 170) / 360.0 * CONTENT_W
    y = MAP_Y0 + (75 - lat) / 130.0 * (MAP_Y1 - MAP_Y0)
    return x, y


# Display offsets (px) for pins that would collide; leader line to true spot.
PIN_OFFSETS = {3: (18, -14), 4: (-18, -12), 5: (20, 16)}


def draw_map(draw):
    y0 = 194
    heading = "WHERE IT HAPPENED — THE WORLD, NUMBERED  ·  SCHEMATIC, NOT TO SCALE"
    require("map heading", heading, SANS_B, 12, CONTENT_W)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 12), fill=INK)
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    labels = [
        ("NORTH AMERICA", (-135, 55)), ("SOUTH AMERICA", (-62, -18)),
        ("AFRICA", (20, 8)), ("EUROPE", (12, 60)), ("ASIA", (100, 58)),
        ("OCEANIA", (128, -22)),
    ]
    for text, (lon, lat) in labels:
        x, y = project(lon, lat)
        require(f"map label {text}", text, SANS_B, 9, 120)
        draw.text((x, y), text, font=font(SANS_B, 9), fill=MUTED)
    for num in sorted(MAP_PINS):
        lon, lat = MAP_PINS[num]
        tx, ty = project(lon, lat)
        dx, dy = PIN_OFFSETS.get(num, (0, 0))
        cx, cy = tx + dx, ty + dy
        if (dx, dy) != (0, 0):
            draw.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=RED)
            draw.line([(tx, ty), (cx, cy)], fill=RED, width=1)
        draw_pin(draw, cx, cy, num)


def draw_numbers(draw):
    text = ("5 TANKERS ABLAZE  ·  72 KILLED  ·  8 HOSTAGES KILLED  ·  "
            "958 PAGES  ·  114 BREACHES  ·  120 ARRESTS  ·  "
            "$46,478 BTC  ·  $91.63 BRENT")
    require("numbers strip", text, SANS_B, 12, CONTENT_W, max_lines=1)
    y = 374
    draw.line([(MARGIN, 368), (W - MARGIN, 368)], fill=GOLD, width=1)
    tw = measure(text, SANS_B, 12)
    draw.text(((W - tw) / 2, y), text, font=font(SANS_B, 12), fill=INK)
    draw.line([(MARGIN, 392), (W - MARGIN, 392)], fill=GOLD, width=1)


def draw_big_card(draw, story, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255),
                   outline=CARD_LINE, width=1)
    draw.rectangle([x0, y0, x0 + w, y0 + 4], fill=RED)
    # Illustration panel, left.
    ix1 = x0 + 62
    draw.rectangle([x0, y0 + 4, ix1, y0 + h], fill=(240, 236, 224))
    draw.line([(ix1, y0 + 4), (ix1, y0 + h)], fill=CARD_LINE, width=1)
    draw_icon(draw, story["icon"], x0 + 33, y0 + 44)
    draw_pin(draw, x0 + 12, y0 + 14, story["id"], r=10)
    tx = x0 + 70
    text_w = w - 70 - 8
    region = story["region"].upper()
    require(f"card {story['id']} region", region, SANS_B, 9, 130)
    draw.text((tx, y0 + 6), region, font=font(SANS_B, 9), fill=MUTED)
    chip(draw, x0 + w - 8, y0 + 6, story["label"], LABEL_BG[story["label"]],
         size=9)
    hlines = require(f"card {story['id']} headline", story["headline"],
                     SERIF_B, 16, text_w, max_lines=1)
    draw_wrapped(draw, hlines, tx, y0 + 19, SERIF_B, 16, INK, 19)
    blines = require(f"card {story['id']} body", story["body"],
                     SANS, 11, text_w, max_lines=2)
    y = draw_wrapped(draw, blines, tx, y0 + 36, SANS, 11, (51, 51, 51), 11)
    why = "WHY: " + story["why"]
    require(f"card {story['id']} why", why, SANS_I, 9, text_w, max_lines=1)
    draw.text((tx, y0 + 59), why, font=font(SANS_I, 9), fill=(90, 30, 30))
    src = story["source"]
    require(f"card {story['id']} source", src, SANS, 8, text_w, max_lines=1)
    draw.text((tx, y0 + 68), src, font=font(SANS, 8), fill=MUTED)


def draw_grid(draw):
    bigs = [s for s in STORIES if s["kind"] == "big" and s["id"] != 1]
    assert len(bigs) == 12, f"expected 12 grid cards, got {len(bigs)}"
    cw, ch = 322, 76
    gap_x, gap_y = 13, 6
    y_start = 398
    for i, story in enumerate(bigs):
        row, col = divmod(i, 3)
        x0 = MARGIN + col * (cw + gap_x)
        y0 = y_start + row * (ch + gap_y)
        draw_big_card(draw, story, x0, y0, cw, ch)


def draw_one_liners(draw):
    y0 = 728
    heading = "ALSO TODAY"
    require("strip heading", heading, SANS_B, 13, 200)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 13), fill=INK)
    draw.line([(MARGIN + 110, y0 + 8), (W - MARGIN, y0 + 8)],
              fill=CARD_LINE, width=1)
    ones = [s for s in STORIES if s["kind"] == "one-liner"]
    assert len(ones) == 17, f"expected 17 one-liners, got {len(ones)}"
    col_w = 488
    row_h = 11
    for i, s in enumerate(ones):
        col, row = divmod(i, 9)
        x = MARGIN + col * (col_w + 16)
        y = y0 + 18 + row * row_h
        lead = f"{s['headline']} — "
        rest = f"{s['body']} · {s['source']} · {s['label']}"
        total = measure(lead, SANS_B, 11) + measure(rest, SANS, 11)
        if total > col_w:
            VIOLATIONS.append(
                f"one-liner {s['id']}: {total:.0f}px > {col_w}px "
                f"({lead + rest[:40]!r})"
            )
        draw.text((x, y), lead, font=font(SANS_B, 11), fill=INK)
        lx = x + measure(lead, SANS_B, 11)
        draw.text((lx, y), rest, font=font(SANS, 11), fill=(51, 51, 51))


def draw_timeline(draw):
    y0 = 851
    heading = "WHEN THE NEWS BROKE — 6 DECEMBER, TIMES UTC"
    require("timeline heading", heading, SANS_B, 12, 600)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 12), fill=INK)
    line_y = y0 + 30
    x_start, x_end = MARGIN + 10, W - MARGIN - 10
    draw.line([(x_start, line_y), (x_end, line_y)], fill=RULE, width=1)
    n = len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        cx = x_start + (x_end - x_start) * i / (n - 1)
        draw.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=RED)
        tw = measure(when, SANS_B, 9)
        tx = min(max(cx - tw / 2, MARGIN), W - MARGIN - tw)
        draw.text((tx, y0 + 14), when, font=font(SANS_B, 9), fill=INK)
        wlines = require(f"timeline {i}", what, SANS, 9, 150, max_lines=2)
        ty = line_y + 8
        for j, ln in enumerate(wlines):
            lw = measure(ln, SANS, 9)
            lx = min(max(cx - lw / 2, MARGIN), W - MARGIN - lw)
            draw.text((lx, ty + j * 11), ln, font=font(SANS, 9), fill=MUTED)


def draw_date_check(draw):
    y0 = 915
    heading = "DATE CHECK — DELIBERATELY LEFT OUT"
    require("datecheck heading", heading, SANS_B, 11, 500)
    draw.text((MARGIN, y0), heading, font=font(SANS_B, 11), fill=RED)
    y = y0 + 16
    for i, line in enumerate(DATE_CHECK):
        require(f"datecheck {i}", line, SANS, 10, CONTENT_W, max_lines=1)
        draw.text((MARGIN, y + i * 13), line, font=font(SANS, 10), fill=MUTED)


def draw_footer(draw):
    y0 = 960
    draw.line([(MARGIN, y0), (W - MARGIN, y0)], fill=RULE, width=1)
    y = y0 + 7
    for i, line in enumerate(FOOTER):
        require(f"footer {i}", line, SANS, 9, CONTENT_W, max_lines=1)
        draw.text((MARGIN, y + i * 13), line, font=font(SANS, 9), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    hero = next(s for s in STORIES if s["id"] == 1)
    draw_masthead(draw)
    draw_hero(draw, hero)
    draw_map(draw)
    draw_numbers(draw)
    draw_grid(draw)
    draw_one_liners(draw)
    draw_timeline(draw)
    draw_date_check(draw)
    draw_footer(draw)
    if VIOLATIONS:
        print("FIT GATE FAILED — %d violation(s):" % len(VIOLATIONS))
        for v in VIOLATIONS:
            print("  " + v)
        sys.exit(1)
    out = HERE / "entry.png"
    img.save(out, "PNG")
    print(f"FIT OK — wrote {out} ({out.stat().st_size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
