#!/usr/bin/env python3
"""news-image-20261203 entry renderer (account 2) — V4 REBUILD.

Flat-vector newspaper front page for Thursday 3 December 2026, Pillow
only. V4 drops the 3-5-5 REGION-LED + 3-colour element formula (Sensei
did not like it) and rebuilds the page on the top-1/2/3 structure
(observed live on the bounty page, 4 Des 12:51 WIB; see
dev/TOP3-REFERENCE.md): cream paper; dark-navy masthead band with the
name + giant white serif date + meta line; red ticker; "THURSDAY IN
NUMBERS" 6-stat strip; 3 hero cards + 10 small cards (2 rows x 5) =
13 drawn scenes; each hero with a category label, a WHY IT MATTERS box,
a source line and a CONFIRMED/REPORTED badge; realistic world map with
numbered red pins bottom-left ("THE DAY ON THE MAP"); "ALSO ON
THURSDAY 3 DECEMBER" list bottom-right; pink "EXCLUDED · NOT 3 DEC"
strip; sources footer. Palette: cream + navy + crimson only (no element
colours). Fonts clarified: bigger decks (hero 13pt, small 11pt, source
10pt), darker ink, more line height, white-on-navy masthead.

All 32 stories, facts, numbers, headlines and decks are unchanged from
RESEARCH.md (3-5-5 text kept, only the layout/formula changed). No
network, no clock, no randomness: two runs write identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

from land2 import POLYS

W, H = 1024, 1024
PAPER = (246, 241, 229)
CARD = (255, 253, 246)
INK = (26, 26, 26)
DECK = (45, 43, 38)
NAVY = (24, 44, 80)
NAVY_DK = (18, 34, 62)
CRIMSON = (178, 32, 42)
RED_PIN = (198, 28, 38)
GREY = (88, 84, 74)
GREY_DK = (70, 66, 58)
HAIR = (158, 151, 135)
WHITE = (255, 255, 255)
NIGHT = (16, 24, 48)
GREEN = (34, 120, 60)
GOLD_DK = (150, 101, 8)
LAND = (222, 207, 168)
LAND_LINE = (168, 156, 128)
WHY_TINT = (228, 234, 242)
EXCL_BG = (255, 240, 235)

FD = "/usr/share/fonts/truetype"


def F(path, size):
    return ImageFont.truetype(os.path.join(FD, path), size)


SERIF_B = "dejavu/DejaVuSerif-Bold.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
DJ_B = "dejavu/DejaVuSans-Bold.ttf"


def wrap(draw, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, fill, width, lh, max_lines=None):
    """Draw wrapped text; return y just below the last line."""
    lines = wrap(draw, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def center(draw, cx, y, text, font, fill):
    draw.text((cx - draw.textlength(text, font=font) / 2, y), text,
              font=font, fill=fill)


def chip(draw, x, y, text, font, bg, fg=WHITE, pad_x=7, pad_y=3):
    w = int(draw.textlength(text, font=font)) + 2 * pad_x
    h = font.size + 2 * pad_y
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    draw.text((x + pad_x, y + pad_y - 1), text, font=font, fill=fg)
    return w, h


def card_strip(draw, x, y, w, h):
    """4px navy strip on the left edge of a card (uniform, top-1 style)."""
    draw.rectangle([x, y, x + 3, y + h], fill=NAVY)


STATUS_COL = {"CONFIRMED": GREEN, "REPORTED": GOLD_DK, "OFFICIAL": NAVY}


def source_line(draw, x, y, w, source, status):
    """'REUTERS · BBC — ✓ CONFIRMED' in 10pt; returns y below."""
    f = F(SANS, 10)
    fb = F(SANS_B, 10)
    fc = F("dejavu/DejaVuSans-Bold.ttf", 10)  # Liberation lacks U+2713
    draw.text((x, y), source + "  —  ", font=f, fill=GREY)
    tw = draw.textlength(source + "  —  ", font=f)
    draw.text((x + tw, y), "✓", font=fc, fill=STATUS_COL[status])
    tw2 = draw.textlength("✓", font=fc)
    draw.text((x + tw + tw2 + 2, y), status, font=fb,
              fill=STATUS_COL[status])
    return y + 13


def why_box(draw, x, y, w, text):
    """Tinted navy WHY IT MATTERS box (2 lines max); returns y below."""
    draw.rectangle([x, y, x + w, y + 34], fill=WHY_TINT)
    draw.rectangle([x, y, x + 3, y + 34], fill=NAVY)
    draw.text((x + 8, y + 3), "WHY IT MATTERS", font=F(SANS_B, 9), fill=NAVY)
    para(draw, x + 8, y + 16, text, F(SANS, 11), INK, w - 16, 13,
         max_lines=1)
    return y + 34


# ---------------------------------------------------------------- scenes
# (V4: every scene enriched — shadows, extra layers, specific detail —
#  while staying flat-vector and readable at ~300 px.)
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(18, 12), (52, 26), (96, 10), (150, 20), (210, 12),
                   (268, 24), (300, 10), (130, 34), (240, 36), (80, 40)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=WHITE)
    # rear skyline silhouettes (behind the mall)
    for bx, bw, bh in [(0, 34, 26), (w - 40, 30, 30), (w - 110, 26, 20)]:
        d.rectangle([x + bx, y + h - 30 - bh, x + bx + bw, y + h - 30],
                    fill=(30, 38, 66))
    # searchlight beams from the ground
    d.polygon([(x + 40, y + h), (x + 120, y + 6), (x + 132, y + 6),
               (x + 64, y + h)], fill=(60, 70, 110))
    d.polygon([(x + w - 30, y + h), (x + w - 120, y + 10),
               (x + w - 108, y + 10), (x + w - 8, y + h)],
              fill=(60, 70, 110))
    # ground shadow strip
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(12, 18, 36))
    # mall block (raised: text must sit inside it at h=74)
    d.rectangle([x + 30, y + 44, x + w - 26, y + h - 32], fill=(214, 200, 170))
    d.rectangle([x + 30, y + 44, x + w - 26, y + 52], fill=(140, 20, 30))
    d.text((x + w // 2 - 22, y + 54), "OASIS", font=F(SANS_B, 14), fill=(40, 40, 40))
    # windows, skipping the columns the OASIS sign covers
    tx0, tx1 = w // 2 - 22, w // 2 + 30
    for i, wx in enumerate(range(96, w - 40, 26)):
        if wx + 15 < tx0 or wx > tx1:
            col = (30, 30, 34) if i in (2, 5) else (250, 220, 90)
            d.rectangle([x + wx, y + 62, x + wx + 15, y + 70], fill=col)
    # flames licking the roof + fire glow
    for fx in (w - 108, w - 84, w - 60):
        d.polygon([(x + fx, y + 44), (x + fx + 6, y + 28),
                   (x + fx + 12, y + 44)], fill=(255, 120, 20))
    d.ellipse([x + w - 92, y + 18, x + w - 48, y + 48], fill=(255, 140, 20))
    d.ellipse([x + w - 84, y + 26, x + w - 56, y + 44], fill=(255, 210, 60))
    # smoke + sparks
    for cx, cy, r in [(w - 76, 20, 10), (w - 54, 6, 13), (w - 92, 10, 8),
                      (w - 40, 16, 7), (w - 66, 30, 5)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 120, 125))
    for sx, sy in [(w - 70, 52), (w - 52, 56), (w - 96, 58)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1],
                  fill=(255, 180, 60))
    # two drones with motion trails
    d.line([x + 14, y + 22, x + 44, y + 22], fill=(200, 200, 200), width=2)
    d.ellipse([x + 44, y + 18, x + 62, y + 26], fill=(30, 30, 34))
    d.ellipse([x + 58, y + 20, x + 62, y + 24], fill=(255, 60, 60))
    d.line([x + w - 120, y + 12, x + w - 96, y + 12], fill=(200, 200, 200),
           width=2)
    d.ellipse([x + w - 96, y + 8, x + w - 80, y + 16], fill=(30, 30, 34))
    d.ellipse([x + w - 82, y + 10, x + w - 78, y + 14], fill=(255, 60, 60))
    # fire truck + ambulance on the ground strip
    d.rectangle([x + 8, y + h - 24, x + 40, y + h - 10], fill=(200, 16, 46))
    d.rectangle([x + 26, y + h - 30, x + 40, y + h - 24], fill=(200, 16, 46))
    d.ellipse([x + 13, y + h - 12, x + 19, y + h - 6], fill=(20, 20, 20))
    d.ellipse([x + 29, y + h - 12, x + 35, y + h - 6], fill=(20, 20, 20))
    d.rectangle([x + 48, y + h - 22, x + 82, y + h - 10], fill=WHITE)
    d.rectangle([x + 61, y + h - 20, x + 65, y + h - 12], fill=CRIMSON)
    d.rectangle([x + 57, y + h - 17, x + 69, y + h - 15], fill=CRIMSON)
    chip(d, x + 8, y + 8, "4 DEAD · 30+ HURT", F(SANS_B, 12), CRIMSON)


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(122, 20, 28))
    # sun glow, top-right
    d.ellipse([x + w - 44, y + 2, x + w - 12, y + 34], fill=(255, 190, 90))
    d.ellipse([x + w - 38, y + 8, x + w - 18, y + 28], fill=(255, 220, 140))
    # globe
    d.ellipse([x + 12, y + 12, x + 84, y + 84], fill=(70, 130, 190))
    d.ellipse([x + 24, y + 26, x + 44, y + 42], fill=(90, 170, 90))
    d.ellipse([x + 48, y + 48, x + 70, y + 66], fill=(90, 170, 90))
    d.ellipse([x + 52, y + 20, x + 64, y + 30], fill=(90, 170, 90))
    # melting drops
    for dx, dy in [(86, 76), (92, 82), (80, 84)]:
        d.ellipse([x + dx, y + dy, x + dx + 4, y + dy + 5], fill=(150, 200, 240))
    # heat waves
    for wx in (92, 108, 124):
        d.line([x + wx, y + 72, x + wx + 7, y + 56, x + wx, y + 40,
                x + wx + 7, y + 24], fill=(255, 190, 80), width=3)
    # thermometer with highlight
    d.rounded_rectangle([x + 140, y + 12, x + 160, y + 68], radius=9,
                        fill=(240, 235, 220))
    d.rounded_rectangle([x + 146, y + 22, x + 154, y + 62], radius=4,
                        fill=(200, 200, 200))
    d.rounded_rectangle([x + 146, y + 22, x + 154, y + 38], radius=4,
                        fill=CRIMSON)
    d.ellipse([x + 136, y + 56, x + 164, y + 78], fill=CRIMSON)
    d.ellipse([x + 143, y + 63, x + 157, y + 73], fill=(255, 90, 90))
    d.ellipse([x + 141, y + 60, x + 147, y + 66], fill=(255, 160, 160))
    # rising bars, short, bottom-right only (below the text block)
    d.line([x + 176, y + h - 8, x + 272, y + h - 8], fill=(255, 220, 150),
           width=1)
    bx = x + 176
    for i, bh in enumerate((4, 6, 8, 10, 12, 12)):
        d.rectangle([bx + i * 16, y + h - 8 - bh, bx + i * 16 + 11,
                     y + h - 8], fill=(255, 190, 80) if i < 4 else (255, 120, 40))
    d.text((x + 176, y + 2), "2.05°C", font=F(SANS_B, 26), fill=WHITE)
    d.text((x + 176, y + 30), "FIRST MONTH", font=F(SANS_B, 11),
           fill=(255, 220, 150))
    d.text((x + 176, y + 44), "EVER PAST 2°C", font=F(SANS_B, 11),
           fill=(255, 220, 150))


def scene_tianjin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 78, 110))
    g = y + h - 36  # ground line
    # sun + birds
    d.ellipse([x + w - 40, y + 6, x + w - 18, y + 28], fill=(255, 220, 130))
    for bx, by in [(20, 10), (70, 8)]:
        d.line([x + bx, y + by, x + bx + 5, y + by - 3, x + bx + 10, y + by],
               fill=(200, 215, 230), width=2)
    # mountains behind the skyline
    d.polygon([(x, g), (x + 60, y + 14), (x + 120, g)], fill=(30, 74, 102))
    d.polygon([(x + 90, g), (x + 150, y + 20), (x + 210, g)], fill=(26, 66, 94))
    # clouds
    for cx, cy in [(52, 12), (150, 8)]:
        d.ellipse([x + cx, y + cy, x + cx + 26, y + cy + 10],
                  fill=(120, 160, 190))
        d.ellipse([x + cx + 12, y + cy - 5, x + cx + 34, y + cy + 8],
                  fill=(120, 160, 190))
    # skyline (base at g)
    for bx, bw, bh in [(10, 26, 22), (44, 20, 30), (72, 30, 19),
                       (110, 22, 27), (140, 26, 21), (172, 20, 29)]:
        d.rectangle([x + bx, g - bh, x + bx + bw, g], fill=(16, 48, 76))
        for wy in range(g - bh + 4, g - 4, 10):
            d.rectangle([x + bx + 5, wy, x + bx + 10, wy + 4],
                        fill=(250, 220, 90))
    # port cranes with flags
    d.line([x + 210, y + 14, x + 210, g], fill=(220, 220, 210), width=4)
    d.line([x + 210, y + 18, x + 246, y + 18], fill=(220, 220, 210), width=4)
    d.line([x + 210, y + 18, x + 196, y + 38], fill=(220, 220, 210), width=3)
    d.polygon([(x + 210, y + 14), (x + 228, y + 18), (x + 210, y + 22)],
              fill=CRIMSON)
    d.line([x + 258, y + 14, x + 258, g], fill=(200, 200, 190), width=4)
    d.line([x + 258, y + 18, x + 282, y + 18], fill=(200, 200, 190), width=4)
    # stacked containers (two rows, in front of buildings)
    cols = [(200, 16, 46), (240, 190, 60), (60, 140, 90), (220, 120, 40)]
    for i, c in enumerate(cols):
        d.rectangle([x + 12 + i * 46, g - 18, x + 52 + i * 46, g], fill=c)
    # water strip with reflections + a small ship
    d.rectangle([x, y + h - 36, x + w, y + h - 30], fill=(40, 100, 140))
    for rx in (20, 90, 170, 250):
        d.line([x + rx, y + h - 33, x + rx + 24, y + h - 33],
               fill=(150, 200, 240), width=2)
    d.polygon([(x + w - 60, y + h - 30), (x + w - 20, y + h - 30),
               (x + w - 28, y + h - 22), (x + w - 52, y + h - 22)],
              fill=(20, 40, 60))
    # track + train
    d.rectangle([x, y + h - 30, x + w, y + h - 24], fill=(90, 95, 105))
    d.rounded_rectangle([x + 196, y + h - 24, x + w - 10, y + h - 6], radius=4,
                        fill=(24, 24, 28))
    d.rectangle([x + 196, y + h - 24, x + w - 10, y + h - 19], fill=CRIMSON)
    for wx in range(206, w - 16, 22):
        d.rectangle([x + wx, y + h - 17, x + wx + 12, y + h - 9],
                    fill=(250, 220, 90))
    chip(d, x + 10, y + 8, "3 DAYS · TIANJIN", F(SANS_B, 12), (198, 134, 14),
         fg=INK)


def scene_india(d, x, y, w, h):
    # compressed for h=46 (small-card scene): dome + hall + columns
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    # sun
    d.ellipse([x + w - 36, y + 4, x + w - 16, y + 24], fill=(255, 210, 100))
    # flag on the dome
    d.line([x + w // 2, y + 1, x + w // 2, y + 8], fill=INK, width=2)
    d.rectangle([x + w // 2, y + 1, x + w // 2 + 16, y + 4], fill=(255, 153, 51))
    d.rectangle([x + w // 2, y + 4, x + w // 2 + 16, y + 7], fill=WHITE)
    d.rectangle([x + w // 2, y + 7, x + w // 2 + 16, y + 10], fill=(19, 136, 8))
    # parliament dome (half-dome + drum)
    d.pieslice([x + w // 2 - 26, y + 10, x + w // 2 + 26, y + 30], 180, 360,
               fill=NAVY)
    d.rectangle([x + w // 2 - 26, y + 26, x + w // 2 + 26, y + 30], fill=NAVY)
    d.rectangle([x + w // 2 - 26, y + 26, x + w // 2 + 26, y + 30],
                fill=(198, 134, 14))
    d.rectangle([x + w // 2 - 22, y + 28, x + w // 2 + 22, y + 32],
                fill=(250, 247, 238))
    # hall body + columns + steps + shadow
    d.rectangle([x + 26, y + 32, x + w - 26, y + h - 6], fill=(250, 247, 238))
    for cx in range(40, w - 34, 22):
        d.rectangle([x + cx, y + 34, x + cx + 8, y + h - 6], fill=(180, 170, 150))
    d.rectangle([x + 26, y + h - 6, x + w - 26, y + h - 2], fill=(200, 190, 170))
    # crowd dots at the base
    for px, py in [(60, h - 14), (84, h - 13), (w - 70, h - 14), (w - 92, h - 13),
                   (108, h - 13), (w - 116, h - 13)]:
        d.ellipse([x + px, y + py, x + px + 5, y + py + 5], fill=NAVY)
    chip(d, x + 8, y + 6, "177–65", F(SANS_B, 11), NAVY)
    chip(d, x + w - 62, y + 6, "850 SEATS", F(SANS_B, 11), (198, 134, 14),
         fg=INK)


def scene_boat(d, x, y, w, h):
    # compressed for h=46 (small-card scene)
    d.rectangle([x, y, x + w, y + h], fill=(18, 70, 110))
    # sun + rays + birds
    d.ellipse([x + w - 34, y + 4, x + w - 14, y + 24], fill=(255, 220, 120))
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([x + w - 24 + 14 * math.cos(a), y + 14 + 14 * math.sin(a),
                x + w - 24 + 19 * math.cos(a), y + 14 + 19 * math.sin(a)],
               fill=(255, 220, 120), width=2)
    for bx, by in [(30, 10), (52, 6), (150, 12)]:
        d.line([x + bx, y + by, x + bx + 5, y + by - 3, x + bx + 10, y + by],
               fill=(220, 225, 235), width=2)
    # waves + foam
    for wy in (h - 20, h - 13, h - 6):
        d.line([x + 6, y + wy, x + 34, y + wy - 5, x + 62, y + wy,
                x + 90, y + wy - 5, x + 118, y + wy, x + 146, y + wy - 5,
                x + w - 6, y + wy], fill=(120, 190, 230), width=3)
    for fx in (20, 70, 120, 160):
        d.ellipse([x + fx, y + h - 17, x + fx + 8, y + h - 13], fill=WHITE)
    # pirogue
    d.polygon([(x + 44, y + 24), (x + 142, y + 24), (x + 130, y + 38),
               (x + 56, y + 38)], fill=(120, 70, 30))
    d.line([x + 92, y + 24, x + 92, y + 6], fill=(90, 50, 20), width=3)
    d.polygon([(x + 92, y + 6), (x + 118, y + 20), (x + 92, y + 20)],
              fill=(240, 235, 220))
    # second small boat + life ring
    d.polygon([(x + w - 52, y + h - 13), (x + w - 16, y + h - 13),
               (x + w - 24, y + h - 6), (x + w - 44, y + h - 6)],
              fill=(90, 50, 20))
    d.ellipse([x + 20, y + h - 18, x + 36, y + h - 4], outline=(255, 90, 60),
              width=3)
    chip(d, x + 8, y + 6, "224 FEARED DEAD", F(SANS_B, 11), CRIMSON)


def scene_nepal(d, x, y, w, h):
    # compressed for h=46 (small-card scene)
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
    # sun
    d.ellipse([x + w - 36, y + 4, x + w - 16, y + 24], fill=(255, 210, 90))
    # ridges (three layers) + snow caps
    d.polygon([(x, y + h), (x + 70, y + 8), (x + 140, y + h)], fill=(90, 100, 120))
    d.polygon([(x + 60, y + 8), (x + 78, y + 26), (x + 96, y + 8)],
              fill=WHITE)
    d.polygon([(x + 90, y + h), (x + 150, y + 22), (x + w, y + h)],
              fill=(120, 128, 145))
    d.polygon([(x + 140, y + 22), (x + 156, y + 36), (x + 172, y + 22)],
              fill=WHITE)
    d.polygon([(x + w - 70, y + h), (x + w - 20, y + 30), (x + w, y + h)],
              fill=(140, 148, 165))
    # river rapids + foam
    d.line([x + 10, y + h - 12, x + 60, y + h - 17, x + 110, y + h - 10,
            x + w - 10, y + h - 15], fill=(60, 140, 200), width=4)
    for rx in (30, 70, 110, 150):
        d.line([x + rx, y + h - 15, x + rx + 8, y + h - 15], fill=WHITE, width=2)
    # houses + prayer flag line
    for hx in (30, 62, 96):
        d.polygon([(x + hx, y + h - 22), (x + hx + 12, y + h - 32),
                   (x + hx + 24, y + h - 22)], fill=(180, 60, 40))
        d.rectangle([x + hx, y + h - 22, x + hx + 24, y + h - 10],
                    fill=(240, 225, 200))
    d.line([x + 8, y + 30, x + 60, y + 30], fill=INK, width=1)
    for fx, fc in [(12, CRIMSON), (24, (198, 134, 14)), (36, (40, 140, 70)),
                   (48, NAVY)]:
        d.polygon([(x + fx, y + 30), (x + fx + 9, y + 30), (x + fx + 4, y + 38)],
                  fill=fc)
    chip(d, x + 8, y + 6, "3,915 MISSING → DEAD", F(SANS_B, 11),
         (198, 134, 14), fg=INK)


def scene_nvidia(d, x, y, w, h):
    # compressed for h=46 (small-card scene)
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 40))
    # circuit traces from the chip
    for ty in (14, 26, 38):
        d.line([x + 84, y + ty, x + 100, y + ty], fill=(90, 140, 90), width=1)
        d.ellipse([x + 98, y + ty - 2, x + 102, y + ty + 2], fill=(120, 200, 120))
    # chip with pins + AI label + glow
    d.ellipse([x + 6, y + 4, x + 86, y + h - 4], outline=(70, 90, 110), width=1)
    d.rounded_rectangle([x + 14, y + 8, x + 78, y + h - 8], radius=6,
                        fill=(40, 46, 66))
    d.text((x + 24, y + 14), "NVDA", font=F(SANS_B, 15), fill=(120, 200, 120))
    d.text((x + 30, y + 30), "AI", font=F(SANS_B, 13), fill=(120, 200, 120))
    for px in (22, 40, 58):
        d.line([x + px, y + 4, x + px, y + 8], fill=(150, 150, 160), width=2)
        d.line([x + px, y + h - 8, x + px, y + h - 4], fill=(150, 150, 160),
               width=2)
    for py in (16, 28, 40):
        d.line([x + 8, y + py, x + 14, y + py], fill=(150, 150, 160), width=2)
        d.line([x + 78, y + py, x + 84, y + py], fill=(150, 150, 160), width=2)
    # capitol dome (half-dome + drum) + flag + columns + steps
    d.pieslice([x + 116, y + 6, x + 164, y + 34], 180, 360,
               fill=(200, 200, 205))
    d.line([x + 140, y + 0, x + 140, y + 8], fill=INK, width=2)
    d.rectangle([x + 140, y + 0, x + 154, y + 4], fill=CRIMSON)
    d.rectangle([x + 116, y + 30, x + 164, y + 36], fill=(200, 200, 205))
    d.rectangle([x + 108, y + 36, x + w - 14, y + h - 6], fill=(220, 220, 225))
    for cx in range(116, w - 20, 16):
        d.rectangle([x + cx, y + 36, x + cx + 6, y + h - 6], fill=(160, 160, 165))
        d.rectangle([x + cx - 1, y + 36, x + cx + 7, y + 39], fill=(180, 180, 185))
    d.rectangle([x + 108, y + h - 6, x + w - 14, y + h - 2],
                fill=(190, 190, 195))
    chip(d, x + 92, y + h - 20, "SENATE", F(SANS_B, 11), NAVY)


def scene_gaza(d, x, y, w, h):
    # compressed for h=46 (small-card scene)
    d.rectangle([x, y, x + w, y + h], fill=(150, 160, 175))
    # storm clouds + lightning
    d.ellipse([x + 20, y + 2, x + 70, y + 16], fill=(90, 96, 110))
    d.ellipse([x + 55, y + 0, x + 100, y + 12], fill=(110, 116, 130))
    d.ellipse([x + 120, y + 0, x + 160, y + 14], fill=(100, 106, 120))
    d.polygon([(x + 96, y + 14), (x + 88, y + 26), (x + 96, y + 26),
               (x + 86, y + 38)], fill=(255, 220, 60))
    # rain
    for rx in range(10, w - 6, 18):
        d.line([x + rx, y + 4, x + rx - 6, y + 20], fill=(220, 225, 235), width=2)
    # back row of tents (smaller, dimmer)
    for tx in (34, 84, 134):
        d.polygon([(x + tx, y + 40), (x + tx + 16, y + 26),
                   (x + tx + 32, y + 40)], fill=(200, 195, 180))
    # front tents with poles
    for tx, tc in [(16, (240, 235, 220)), (66, (220, 215, 200)),
                   (116, (240, 235, 220))]:
        d.polygon([(x + tx, y + h - 10), (x + tx + 24, y + 28),
                   (x + tx + 48, y + h - 10)], fill=tc)
        d.line([x + tx + 24, y + 28, x + tx + 24, y + h - 10],
               fill=(120, 115, 100), width=2)
    # flood water + reflections + floating debris
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 110, 160))
    for rx in (30, 80, 130):
        d.line([x + rx, y + h - 7, x + rx + 18, y + h - 7], fill=(150, 200, 240),
               width=2)
    d.rectangle([x + 100, y + h - 10, x + 112, y + h - 7], fill=(120, 90, 60))
    chip(d, x + 8, y + 6, "67 CAMPS FLOODED", F(SANS_B, 11), CRIMSON)


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 22, 44))
    for sx, sy in [(8, 8), (60, 6), (120, 10), (150, 6), (170, 20),
                   (90, 34), (130, 36), (52, 14), (100, 20), (160, 34),
                   (30, 30), (145, 26)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=WHITE)
    # Jupiter hint, top-right
    d.ellipse([x + w - 22, y + 4, x + w - 8, y + 18], fill=(220, 180, 130))
    d.line([x + w - 22, y + 10, x + w - 8, y + 12], fill=(180, 130, 90), width=1)
    # Earth, bottom-left
    d.ellipse([x + 13, y + 22, x + 31, y + 40], fill=(70, 130, 190))
    d.ellipse([x + 17, y + 26, x + 24, y + 31], fill=(90, 170, 90))
    d.ellipse([x + 23, y + 32, x + 29, y + 36], fill=(90, 170, 90))
    # trajectory arc Earth -> probe
    d.line([x + 32, y + 24, x + 62, y + 12, x + 96, y + 12, x + 118, y + 22],
           fill=(150, 160, 180), width=1)
    # probe with solar panels (grid lines) + dish, centre-right
    d.rectangle([x + 118, y + 22, x + 138, y + 32], fill=(200, 205, 215))
    d.rectangle([x + 104, y + 25, x + 118, y + 29], fill=(90, 110, 180))
    d.line([x + 111, y + 25, x + 111, y + 29], fill=(60, 80, 140), width=1)
    d.rectangle([x + 138, y + 25, x + 152, y + 29], fill=(90, 110, 180))
    d.line([x + 145, y + 25, x + 145, y + 29], fill=(60, 80, 140), width=1)
    d.line([x + 128, y + 16, x + 128, y + 22], fill=(200, 200, 200), width=2)
    d.ellipse([x + 126, y + 13, x + 130, y + 17], fill=(255, 220, 120))
    chip(d, x + 8, y + 6, "3,200 KM", F(SANS_B, 11), (198, 134, 14), fg=INK)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(56, 64, 92))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 34, 48))
    for sx, sy in [(10, 6), (60, 10), (150, 6), (170, 12), (30, 18)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=WHITE)
    # skyline background (dimmer towers)
    for bx, bw, bh in [(4, 16, 18), (w - 66, 14, 14), (w - 20, 12, 20)]:
        d.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8],
                    fill=(70, 78, 108))
    # office tower, centre
    tx0 = x + w // 2 - 13
    d.rectangle([tx0, y + 8, tx0 + 26, y + h - 8], fill=(140, 146, 162))
    d.rectangle([tx0 - 3, y + h - 12, tx0 + 29, y + h - 8],
                fill=(120, 126, 142))
    for wy in range(y + 12, y + h - 12, 6):
        d.rectangle([tx0 + 4, wy, tx0 + 10, wy + 3], fill=(250, 220, 120))
        d.rectangle([tx0 + 16, wy, tx0 + 22, wy + 3], fill=(250, 220, 120))
    d.line([tx0 + 13, y + 2, tx0 + 13, y + 8], fill=(200, 200, 200), width=2)
    d.ellipse([tx0 + 10, y, tx0 + 16, y + 4], fill=(255, 60, 60))
    # fire glow on the tower's upper floors
    d.ellipse([tx0 + 2, y + 14, tx0 + 12, y + 24], fill=(255, 140, 20))
    # falling debris + smoke, right of the tower
    d.ellipse([x + w - 44, y + 10, x + w - 36, y + 18], fill=(150, 150, 155))
    d.ellipse([x + w - 30, y + 18, x + w - 24, y + 24], fill=(255, 140, 20))
    d.ellipse([x + w - 52, y + 22, x + w - 44, y + 30], fill=(150, 150, 155))
    d.rectangle([x + w - 34, y + 26, x + w - 28, y + 32], fill=(120, 120, 130))
    # street light pools on the ground
    for lx in (24, w - 30):
        d.ellipse([x + lx, y + h - 10, x + lx + 10, y + h - 6],
                  fill=(250, 220, 120))
    chip(d, x + 8, y + 6, "4 HURT", F(SANS_B, 11), CRIMSON)


def scene_pact(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    # EU stars ring, top-right
    for i in range(8):
        import math
        a = math.radians(i * 45)
        sx = x + w - 34 + int(11 * math.cos(a))
        sy = y + 14 + int(11 * math.sin(a))
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(198, 134, 14))
    # French + Danish flags (poles clear of the chip, top-left)
    d.line([x + 104, y + 6, x + 104, y + h - 6], fill=INK, width=2)
    d.rectangle([x + 104, y + 6, x + 110, y + 14], fill=(0, 85, 164))
    d.rectangle([x + 110, y + 6, x + 116, y + 14], fill=WHITE)
    d.rectangle([x + 116, y + 6, x + 122, y + 14], fill=(200, 16, 46))
    d.line([x + 130, y + 6, x + 130, y + h - 6], fill=INK, width=2)
    d.rectangle([x + 130, y + 6, x + 150, y + 14], fill=(200, 16, 46))
    d.rectangle([x + 138, y + 6, x + 142, y + 14], fill=WHITE)
    d.rectangle([x + 130, y + 9, x + 150, y + 12], fill=WHITE)
    # facade: pediment + columns + red carpet + document
    d.polygon([(x + 108, y + 26), (x + 140, y + 16), (x + 172, y + 26)],
              fill=(250, 247, 238))
    for cx in (114, 134, 154):
        d.rectangle([x + cx, y + 26, x + cx + 8, y + h - 8],
                    fill=(200, 190, 170))
    d.rectangle([x + 108, y + h - 8, x + 172, y + h - 4], fill=CRIMSON)
    d.rectangle([x + 76, y + h - 16, x + 96, y + h - 8], fill=WHITE,
                outline=(120, 115, 100))
    d.line([x + 80, y + h - 13, x + 92, y + h - 13], fill=GREY, width=1)
    chip(d, x + 8, y + 6, "NUCLEAR PACT", F(SANS_B, 10), NAVY)


def scene_jobless(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    # office window, top-right
    d.rectangle([x + w - 52, y + 4, x + w - 8, y + 18], fill=(180, 200, 220))
    d.line([x + w - 30, y + 4, x + w - 30, y + 18], fill=WHITE, width=2)
    d.line([x + w - 52, y + 11, x + w - 8, y + 11], fill=WHITE, width=2)
    # chart gridlines + descending bars + trend arrow
    base = y + h - 8
    for gy in (base - 10, base - 20):
        d.line([x + 70, gy, x + 140, gy], fill=(200, 196, 182), width=1)
    for i, bh in enumerate((22, 17, 12, 7)):
        bx = x + 76 + i * 16
        d.rectangle([bx, base - bh, bx + 11, base], fill=(34, 120, 60))
    d.line([x + 78, base - 24, x + 132, base - 9], fill=CRIMSON, width=2)
    d.polygon([(x + 132, base - 9), (x + 124, base - 12), (x + 130, base - 2)],
              fill=CRIMSON)
    # two people queueing, bottom-right (in front of the window's base)
    for px, pc in [(142, NAVY), (158, (90, 90, 96))]:
        d.ellipse([x + px, base - 12, x + px + 8, base - 4], fill=pc)
        d.polygon([(x + px - 1, base), (x + px + 2, base - 4),
                   (x + px + 6, base - 4), (x + px + 9, base)], fill=pc)
    # door, bottom-left
    d.rectangle([x + 8, y + h - 18, x + 26, y + h - 8], fill=(120, 100, 80))
    d.ellipse([x + 21, y + h - 13, x + 24, y + h - 10], fill=(250, 220, 90))
    chip(d, x + 8, y + 6, "181,000", F(SANS_B, 11), (198, 134, 14), fg=INK)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 48, 66))
    # spotlight cone
    d.polygon([(x + 60, y), (x + 120, y), (x + 150, y + h),
               (x + 30, y + h)], fill=(60, 64, 84))
    # board frame + board, 6x6 of 6px, left
    bx, by = x + 14, y + 2
    d.rectangle([bx - 2, by - 2, bx + 38, by + 38], outline=(198, 134, 14),
                width=1)
    for r in range(6):
        for c in range(6):
            fill = (240, 235, 220) if (r + c) % 2 == 0 else (30, 30, 36)
            d.rectangle([bx + c * 6, by + r * 6, bx + c * 6 + 6,
                         by + r * 6 + 6], fill=fill)
    # pawns, top-right of the board (clear of the chip)
    d.ellipse([bx + 30, by + 6, bx + 36, by + 12], fill=WHITE)
    d.ellipse([bx + 30, by + 18, bx + 36, by + 24], fill=(20, 20, 24),
              outline=WHITE, width=1)
    # white king + black king, lower half of the board
    d.ellipse([bx + 24, by + 24, bx + 32, by + 32], fill=WHITE)
    d.rectangle([bx + 27, by + 20, bx + 29, by + 26], fill=WHITE)
    d.rectangle([bx + 24, by + 22, bx + 32, by + 24], fill=WHITE)
    d.ellipse([bx + 12, by + 24, bx + 20, by + 32], fill=(20, 20, 24),
              outline=WHITE, width=1)
    d.rectangle([bx + 15, by + 20, bx + 17, by + 26], fill=(20, 20, 24),
                outline=WHITE)
    # match clock, right + table line
    for cx in (w - 44, w - 22):
        d.ellipse([x + cx, y + 10, x + cx + 16, y + 26], fill=(240, 235, 220))
        d.line([x + cx + 8, y + 18, x + cx + 8, y + 12], fill=INK, width=1)
        d.line([x + cx + 8, y + 18, x + cx + 13, y + 20], fill=INK, width=1)
    d.rectangle([x + w - 48, y + 28, x + w - 6, y + 32], fill=(120, 90, 50))
    d.line([x + 10, y + h - 4, x + w - 10, y + h - 4], fill=(90, 94, 110),
           width=1)
    chip(d, x + 8, y + 6, "5–3", F(SANS_B, 11), NAVY)


# ------------------------------------------------------------ world map
# pin: (story number, lon, lat) — all pins crimson red (top-1 style)
PINS = [(1, 30.5, 50.4), (2, 15.0, 78.0), (3, 117.2, 39.1),
        (4, 77.2, 28.6), (5, -16.5, 20.0), (6, 85.3, 27.7),
        (7, -77.0, 38.9), (8, 34.5, 31.5), (9, -20.0, 8.0),
        (10, 46.7, 24.6), (11, 2.35, 48.86), (12, -74.0, 40.7),
        (13, 6.14, 46.2)]


def draw_map(d, x, y, w, h):
    """Realistic world map (Natural Earth 110m polygons), pins 1-13."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 233, 218))
    lon0, lon1, lat0, lat1 = -170.0, 190.0, 84.0, -58.0

    def proj(lon, lat):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        return px, py

    # graticule
    for lon in (-120, -60, 0, 60, 120):
        px, _ = proj(lon, 0)
        d.line([px, y, px, y + h], fill=(226, 220, 204), width=1)
    for lat in (60, 30, 0, -30):
        _, py = proj(0, lat)
        d.line([x, py, x + w, py], fill=(226, 220, 204), width=1)
    # land
    for poly in POLYS:
        if max(lat for _, lat in poly) < -58:
            continue
        pts = []
        for lon, lat in poly:
            px, py = proj(lon, max(lat, -58))
            pts.append((max(x, min(x + w, px)), max(y, min(y + h, py))))
        if len(pts) >= 3:
            d.polygon(pts, fill=LAND, outline=LAND_LINE)
    # pins with de-collision (leader line from true position)
    placed = []
    for num, lon, lat in PINS:
        tx, ty = proj(lon, lat)
        px, py = tx, ty
        for ox, oy in [(14, -10), (-14, 10), (14, 10), (-14, -10), (0, -16)]:
            ok = all((px + ox - qx) ** 2 + (py + oy - qy) ** 2 >= 18 ** 2
                     for qx, qy in placed)
            if ok:
                px, py = tx + ox, ty + oy
                break
        if (px, py) != (tx, ty):
            d.line([tx, ty, px, py], fill=RED_PIN, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED_PIN)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED_PIN,
                  outline=WHITE, width=1)
        t = str(num)
        tw = d.textlength(t, font=F(SANS_B, 9))
        d.text((px - tw / 2, py - 6), t, font=F(SANS_B, 9), fill=WHITE)
        placed.append((px, py))
    d.rectangle([x, y, x + w, y + h], outline=HAIR, width=1)


# ------------------------------------------------------------ card layouts
# (V4 fonts: hero headline 20pt / deck 13pt; small headline 15pt /
#  deck 11pt; source 10pt — all darker ink, more line height.)
def hero_card(d, x, y, w, scene_fn, num, region, headline, deck,
              why, source, status, scene_h=78):
    scene_fn(d, x, y, w, scene_h)
    ty = y + scene_h + 8
    d.text((x, ty), "%s · %s" % (num, region), font=F(SANS_B, 11),
           fill=CRIMSON)
    ty += 15
    ty = para(d, x, ty, headline, F(SANS_B, 20), INK, w, 23, max_lines=2)
    ty = para(d, x, ty + 2, deck, F(SANS, 13), DECK, w, 16, max_lines=3)
    ty = why_box(d, x, ty + 4, w, why)
    ty = source_line(d, x, ty + 4, w, source, status)
    return ty


def small_card(d, x, y, w, scene_fn, num, region, headline, deck,
               source, status, scene_h=46):
    scene_fn(d, x, y, w, scene_h)
    ty = y + scene_h + 5
    d.text((x, ty), "%s · %s" % (num, region), font=F(SANS_B, 10),
           fill=CRIMSON)
    ty += 13
    ty = para(d, x, ty, headline, F(SANS_B, 15), INK, w, 18, max_lines=2)
    ty = para(d, x, ty + 2, deck, F(SANS, 11), DECK, w, 14, max_lines=3)
    ty = source_line(d, x, ty + 3, w, source, status)
    return ty


# ------------------------------------------------------------ content
# (scene, num, region, headline, deck, why, source, status) — facts
# unchanged from RESEARCH.md.
HEROES = [
    (scene_kyiv, "01", "E. EUROPE",
     "Drone hits Kyiv mall, four killed",
     "A Russian drone struck the Oasis mall in Obolon minutes after the "
     "all-clear — day three of daytime strikes. More than 30 people "
     "were hurt.",
     "Daytime strikes on civilians mark a new phase.",
     "REUTERS · BBC", "CONFIRMED"),
    (scene_climate, "02", "GLOBAL",
     "November tops 2°C for the first time",
     "November averaged 2.05°C above pre-industrial levels — the first "
     "month ever past 2°C. El Niño is the strongest since 1950.",
     "The first 2°C month puts the 1.5°C goal out of reach.",
     "BBC · WMO", "CONFIRMED"),
    (scene_tianjin, "03", "E. ASIA",
     "Kim wraps up first China state visit in 44 years",
     "Kim Jong Un toured Tianjin port and a smart factory with Wang Huning, "
     "then boarded his train home. Xi and Kim pledged deeper ties.",
     "Kim's first state visit in 44 years cements the axis.",
     "REUTERS · KCNA", "CONFIRMED"),
]

# 10 small cards (2 rows x 5): the former 5 mediums + 5 smalls, in the
# same 04-13 order. Mauritania headline/deck tightened so they fit the
# 2-line headline / 3-line deck grid (facts kept: 395 aboard, 171
# survived, record 15,754 to the Canaries).
SMALLS = [
    (scene_india, "04", "S. ASIA",
     "India votes to grow parliament to 850 seats",
     "Rajya Sabha passed it 177–65; the Lok Sabha grows 543 → 850, a "
     "third of seats for women.",
     "REUTERS · PTI", "CONFIRMED"),
    (scene_boat, "05", "AFRICA",
     "Boat capsizes off Mauritania",
     "A Senegal pirogue carried 395 people; 171 survived. A record "
     "15,754 reached the Canaries.",
     "BBC · IOM", "REPORTED"),
    (scene_nepal, "06", "S. ASIA",
     "Nepal lists 3,915 missing as dead",
     "The government declared the August flood missing dead; the toll "
     "now stands at 5,366.",
     "PTI", "OFFICIAL"),
    (scene_nvidia, "07", "N. AMERICA",
     "Senate grills Nvidia chief on China chips",
     "Jensen Huang faced the Banking Committee over smuggled chips; a "
     "top lawyer contradicted him.",
     "AL JAZEERA · BBC", "REPORTED"),
    (scene_gaza, "08", "MIDDLE EAST",
     "Winter storm floods 67 Gaza tent camps",
     "67 displacement sites flooded; 4,902 families hit, ~20,000 tents "
     "damaged; a boy of five drowned.",
     "AL JAZEERA · UN", "REPORTED"),
    (scene_clipper, "09", "SCIENCE",
     "Clipper flies past Earth",
     "Clipper swung by Earth at 20:14 UTC to calibrate nine instruments.",
     "NASA", "CONFIRMED"),
    (scene_riyadh, "10", "MIDDLE EAST",
     "Debris hits Riyadh tower",
     "Intercepted debris fell on an office tower — a first for the capital.",
     "REUTERS", "REPORTED"),
    (scene_pact, "11", "W. EUROPE",
     "Denmark signs French pact",
     "Frederiksen signed a French nuclear-deterrence pact in Paris.",
     "REUTERS", "CONFIRMED"),
    (scene_jobless, "12", "N. AMERICA",
     "US jobless claims lowest since 1969",
     "Claims fell to 181,000 from 189,000 — but Thanksgiving may skew it.",
     "AP", "OFFICIAL"),
    (scene_chess, "13", "SPORT",
     "Chess Game 8 drawn, Sindarov leads",
     "Game 8 in Geneva drawn in 41 moves; six games remain.",
     "CHESS.COM", "CONFIRMED"),
]

# (region label, [items]) — 19 items, 2 columns in the ALSO list
MORE = [
    ("MIDDLE EAST", [
        "Israel: six Bennett MKs defect to Eisenkot.",
        "Iran hosts ECO summit; US naval blockade “worse than war”.",
        "Trump authorises US military aid to Syria.",
        "Gaza peacekeeping force: up to 500 personnel in 60 days.",
        "Iran: tanker hit a sea mine in the Strait of Hormuz.",
    ]),
    ("AFRICA", [
        "Ethiopia adopts a presidential system; Abiy president.",
    ]),
    ("EUROPE", [
        "EU bans AI “nudifier” apps; DSA requests to big tech.",
        "Norway Labour ousts Nobel Peace committee chair Frydnes.",
        "Germany speeds IRIS-T missiles to Ukraine.",
    ]),
    ("E. EUROPE & CAUCASUS", [
        "Trump signs Azerbaijan pact, lifts Section 907 limits.",
    ]),
    ("GLOBAL & TECH", [
        "Eight tech giants urge post-quantum encryption.",
        "Pentagon: China tested space weapons in low orbit.",
        "Brent rises a third day to $95.53 amid Gulf tanker attacks.",
    ]),
    ("SOUTHEAST ASIA", [
        "Cambodia seizes three North Korea-linked cargo ships.",
        "ICC Duterte hearing: Maria Ressa cross-examined.",
        "Indonesia: Prabowo puts rare-earth reserves above $200bn.",
        "Myanmar: rulers lobby abroad as the army hits a hospital.",
    ]),
    ("N. AMERICA & CARIBBEAN", [
        "US snubs IMF and World Bank chiefs for Florida G20.",
        "Haiti: hospital reopens; Salvadoran troops guard a plant.",
    ]),
]

DATE_CHECK = ("EXCLUDED — NOT 3 DEC: Mexico M6.8 quake 30 Nov · Michael "
              "Caine died 1 Dec, aged 93 · Hasina return delayed to 4 Dec · "
              "Kyiv toll 24–25 was 2 Dec · Kim visit began 1 Dec")

TICKER = ("KYIV MALL HIT — 4 DEAD  ·  NOVEMBER PASSES 2°C  ·  KIM ENDS "
          "CHINA VISIT  ·  INDIA VOTES 850 SEATS")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = 24, 1000
    cw = x1 - x0

    # --- masthead band (navy): name + giant white serif date + meta line
    d.rectangle([2, 6, W - 2, 96], fill=NAVY)
    center(d, 512, 11, "THE WORLD IN ONE DAY", F(SERIF_B, 19), WHITE)
    center(d, 512, 34, "THURSDAY, 3 DECEMBER 2026", F(SERIF_B, 40), WHITE)
    center(d, 512, 80,
           "32 SOURCED STORIES · 13 DRAWN SCENES · 19 IN BRIEF · "
           "ALL TIMES UTC", F(SANS_B, 10), (220, 226, 236))

    # --- red ticker, one line
    d.text((x0, 104), TICKER, font=F(SANS_B, 12), fill=CRIMSON)

    # --- THURSDAY IN NUMBERS: header row + 6 stat cells
    d.text((x0, 124), "THURSDAY IN NUMBERS", font=F(SANS_B, 11), fill=NAVY)
    d.text((x1 - d.textlength("ALL FIGURES VERIFIED · 3 DECEMBER 2026",
                               font=F(SANS, 9)), 125),
           "ALL FIGURES VERIFIED · 3 DECEMBER 2026", font=F(SANS, 9),
           fill=GREY)
    sy, sh = 138, 44
    stats = [("4", "DEAD IN KYIV"), ("+2.05°C", "NOVEMBER HEAT"),
             ("550→850", "INDIA SEATS"), ("181,000", "US JOBLESS CLAIMS"),
             ("4,902", "GAZA FAMILIES"), ("3,915", "NEPAL MISSING")]
    sw = cw // 6
    d.rectangle([x0, sy, x1, sy + 2], fill=NAVY)
    for i, (num, lab) in enumerate(stats):
        cx0 = x0 + i * sw
        d.rectangle([cx0, sy + 2, cx0 + sw - 2, sy + sh], fill=CARD)
        center(d, cx0 + sw // 2, sy + 5, num, F(DJ_B, 22), NAVY)
        center(d, cx0 + sw // 2, sy + 30, lab, F(SANS_B, 9), GREY_DK)
        if i:
            d.line([cx0, sy + 6, cx0, sy + sh - 4], fill=HAIR, width=1)
    d.rectangle([x0 + 6 * sw, sy + 2, x1, sy + sh], fill=CARD)
    d.line([x0, sy + sh + 4, x1, sy + sh + 4], fill=INK, width=1)

    # --- heroes (3): strip drawn after the card, exact card height
    hy = sy + sh + 12
    hw = (cw - 2 * 12) // 3
    ends = []
    for i, (fn, num, region, head, deck, why, src, st) in enumerate(HEROES):
        hx = x0 + i * (hw + 12)
        end = hero_card(d, hx + 8, hy, hw - 8, fn, num, region,
                        head, deck, why, src, st)
        card_strip(d, hx, hy, hw, end - hy)
        ends.append(end)
    hy_end = max(ends)
    d.line([x0, hy_end + 6, x1, hy_end + 6], fill=HAIR, width=1)

    # --- smalls (10): two rows of 5
    mw = (cw - 4 * 10) // 5
    smy = hy_end + 14
    ends = []
    for i, (fn, num, region, head, deck, src, st) in enumerate(SMALLS[:5]):
        sx = x0 + i * (mw + 10)
        end = small_card(d, sx + 7, smy, mw - 7, fn, num, region,
                         head, deck, src, st)
        card_strip(d, sx, smy, mw, end - smy)
        ends.append(end)
    r1_end = max(ends)
    smy2 = r1_end + 8
    ends = []
    for i, (fn, num, region, head, deck, src, st) in enumerate(SMALLS[5:]):
        sx = x0 + i * (mw + 10)
        end = small_card(d, sx + 7, smy2, mw - 7, fn, num, region,
                         head, deck, src, st)
        card_strip(d, sx, smy2, mw, end - smy2)
        ends.append(end)
    r2_end = max(ends)
    d.line([x0, r2_end + 6, x1, r2_end + 6], fill=INK, width=1)

    # --- bottom: world map (left) + ALSO ON list (right, 2 cols)
    boy = r2_end + 10
    map_w = 300
    d.text((x0, boy), "THE DAY ON THE MAP", font=F(SANS_B, 13), fill=INK)
    more_x = x0 + map_w + 16
    more_w = x1 - more_x
    d.text((more_x, boy), "ALSO ON THURSDAY 3 DECEMBER",
           font=F(SANS_B, 15), fill=INK)
    d.text((x1 - d.textlength("19 STORIES", font=F(SANS_B, 11)), boy + 3),
           "19 STORIES", font=F(SANS_B, 11), fill=GREY)
    by = boy + 18
    draw_map(d, x0, by, map_w, 120)
    d.text((x0, by + 124), "13 scenes pinned — numbers match the stories "
           "above", font=F(SANS, 10), fill=GREY)
    # split MORE into 2 columns by group (10 items / 9 items)
    cols = [MORE[0:4], MORE[4:7]]
    colw = (more_w - 12) // 2
    col_ends = []
    for ci, groups in enumerate(cols):
        cx = more_x + ci * (colw + 12)
        cy = by
        for region, items in groups:
            d.rectangle([cx, cy + 1, cx + 9, cy + 10], fill=NAVY)
            d.text((cx + 13, cy), region, font=F(SANS_B, 10), fill=NAVY)
            cy += 12
            for it in items:
                cy = para(d, cx, cy, it, F(SANS, 10), (35, 33, 30),
                          colw, 11, max_lines=2)
        col_ends.append(cy)
    more_end = max(col_ends + [by + 140])

    # --- DATE CHECK (excluded strip)
    dcy = more_end + 4
    d.rectangle([x0, dcy, x1, dcy + 24], fill=EXCL_BG)
    d.text((x0 + 6, dcy + 6), "DATE CHECK", font=F(SANS_B, 11), fill=CRIMSON)
    dw = d.textlength("DATE CHECK", font=F(SANS_B, 11)) + 14
    para(d, x0 + dw, dcy + 6, DATE_CHECK, F(SANS, 11), INK,
         cw - dw - 6, 12, max_lines=1)

    # --- footer
    fy = dcy + 28
    center(d, 512, fy, "SOURCES: REUTERS · BBC · AP · AL JAZEERA · KCNA · "
           "NASA · WMO · COPERNICUS · PTI · YONHAP · CHESS.COM",
           F(SANS, 10), GREY)
    center(d, 512, fy + 13, "32 STORIES · 13 DRAWN SCENES · THURSDAY "
           "3 DECEMBER 2026", F(SANS_B, 10), INK)
    # --- outer frame: 2px ink rule around the whole page
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)
    return img, {"heroes_end": hy_end, "small_row1_end": r1_end,
                 "small_row2_end": r2_end, "more_end": more_end,
                 "date_check": dcy, "footer": fy + 13}


def main():
    img, info = render()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"), "bytes")
    print(info)


if __name__ == "__main__":
    main()
