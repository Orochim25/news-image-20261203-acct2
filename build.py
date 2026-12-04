#!/usr/bin/env python3
"""news-image-20261203 entry renderer (account 2, 3-5-5 REGION-LED).

Draws a flat-vector newspaper front page for Thursday 3 December 2026
with Pillow only. No network, no clock, no randomness: two runs write
identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
CARD = (255, 253, 246)
INK = (26, 26, 26)
NAVY = (18, 40, 75)
CRIMSON = (200, 16, 46)
GOLD = (227, 160, 8)
GOLD_DK = (143, 100, 0)
GREY = (105, 99, 88)
HAIR = (158, 151, 135)
WHITE = (255, 255, 255)
NIGHT = (16, 24, 48)
SEA = (24, 90, 130)

FD = "/usr/share/fonts/truetype"


def F(path, size):
    return ImageFont.truetype(os.path.join(FD, path), size)


SERIF_B = "dejavu/DejaVuSerif-Bold.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SANS_I = "liberation/LiberationSans-Italic.ttf"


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


def card_strip(draw, x, y, w, h, color):
    """4px colour strip on the left edge of a card."""
    draw.rectangle([x, y, x + 3, y + h], fill=color)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    # stars
    for sx, sy in [(18, 12), (52, 26), (96, 10), (150, 20), (210, 12),
                   (268, 24), (300, 10), (130, 34), (240, 36), (80, 40)]:
        d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=WHITE)
    # mall block
    d.rectangle([x + 30, y + 62, x + w - 26, y + h - 6], fill=(214, 200, 170))
    d.rectangle([x + 30, y + 62, x + w - 26, y + 70], fill=(140, 20, 30))
    d.text((x + 44, y + 72), "OASIS", font=F(SANS_B, 15), fill=(40, 40, 40))
    for wx in range(48, w - 40, 26):
        d.rectangle([x + wx, y + 94, x + wx + 15, y + 110], fill=(250, 220, 90))
    # fire glow on roof
    d.ellipse([x + w - 92, y + 34, x + w - 48, y + 66], fill=(255, 140, 20))
    d.ellipse([x + w - 84, y + 42, x + w - 56, y + 64], fill=(255, 210, 60))
    # smoke
    for cx, cy, r in [(w - 76, 34, 10), (w - 54, 14, 13), (w - 92, 18, 8)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 120, 125))
    # drone (upper left) with motion trail
    d.line([x + 14, y + 22, x + 44, y + 22], fill=(200, 200, 200), width=2)
    d.ellipse([x + 44, y + 18, x + 62, y + 26], fill=(30, 30, 34))
    d.ellipse([x + 58, y + 20, x + 62, y + 24], fill=(255, 60, 60))
    # fire truck
    d.rectangle([x + 8, y + h - 22, x + 40, y + h - 8], fill=(200, 16, 46))
    d.rectangle([x + 26, y + h - 28, x + 40, y + h - 22], fill=(200, 16, 46))
    d.ellipse([x + 13, y + h - 10, x + 19, y + h - 4], fill=(20, 20, 20))
    d.ellipse([x + 29, y + h - 10, x + 35, y + h - 4], fill=(20, 20, 20))
    cw, _ = chip(d, x + 8, y + 8, "4 DEAD · 30+ HURT", F(SANS_B, 12),
                  CRIMSON)
    return cw


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(122, 20, 28))
    # globe
    d.ellipse([x + 16, y + 18, x + 96, y + 98], fill=(70, 130, 190))
    d.ellipse([x + 30, y + 34, x + 52, y + 52], fill=(90, 170, 90))
    d.ellipse([x + 58, y + 58, x + 82, y + 78], fill=(90, 170, 90))
    d.ellipse([x + 62, y + 26, x + 76, y + 38], fill=(90, 170, 90))
    # heat waves
    for wx in (110, 128, 146):
        d.line([x + wx, y + 84, x + wx + 8, y + 66, x + wx, y + 48,
                x + wx + 8, y + 30], fill=(255, 190, 80), width=3)
    # thermometer
    d.rounded_rectangle([x + 168, y + 16, x + 190, y + 96], radius=10,
                        fill=(240, 235, 220))
    d.rounded_rectangle([x + 174, y + 30, x + 184, y + 88], radius=4,
                        fill=(200, 200, 200))
    d.rounded_rectangle([x + 174, y + 30, x + 184, y + 52], radius=4,
                        fill=CRIMSON)
    d.ellipse([x + 162, y + 88, x + 196, y + 118], fill=CRIMSON)
    d.ellipse([x + 170, y + 96, x + 188, y + 110], fill=(255, 90, 90))
    # rising bars
    bx = x + 212
    for i, bh in enumerate((14, 22, 32, 42)):
        d.rectangle([bx + i * 24, y + h - 12 - bh, bx + i * 24 + 16,
                     y + h - 12], fill=(255, 190, 80) if i < 3 else GOLD)
    d.text((x + 212, y + 8), "2.05°C", font=F(SANS_B, 26), fill=WHITE)
    d.text((x + 212, y + 38), "FIRST MONTH", font=F(SANS_B, 11), fill=(255, 220, 150))
    d.text((x + 212, y + 52), "EVER PAST 2°C", font=F(SANS_B, 11),
           fill=(255, 220, 150))


def scene_tianjin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 78, 110))
    # clouds
    for cx, cy in [(52, 16), (150, 10)]:
        d.ellipse([x + cx, y + cy, x + cx + 26, y + cy + 10],
                  fill=(120, 160, 190))
        d.ellipse([x + cx + 12, y + cy - 5, x + cx + 34, y + cy + 8],
                  fill=(120, 160, 190))
    # skyline
    for bx, bw, bh in [(10, 26, 46), (44, 20, 62), (72, 30, 40),
                       (110, 22, 56), (140, 26, 44), (172, 20, 60)]:
        d.rectangle([x + bx, y + h - 58 - bh, x + bx + bw, y + h - 58],
                    fill=(16, 48, 76))
    # port cranes
    d.line([x + 210, y + 18, x + 210, y + h - 58], fill=(220, 220, 210), width=4)
    d.line([x + 210, y + 22, x + 272, y + 22], fill=(220, 220, 210), width=4)
    d.line([x + 210, y + 22, x + 196, y + 44], fill=(220, 220, 210), width=3)
    d.line([x + 258, y + 18, x + 258, y + h - 58], fill=(200, 200, 190), width=4)
    d.line([x + 258, y + 22, x + 300, y + 22], fill=(200, 200, 190), width=4)
    # containers
    cols = [(200, 16, 46), (240, 190, 60), (60, 140, 90), (220, 120, 40)]
    for i, c in enumerate(cols):
        d.rectangle([x + 12 + i * 46, y + h - 58, x + 52 + i * 46, y + h - 34],
                    fill=c)
    # train
    d.rounded_rectangle([x + 196, y + h - 34, x + w - 10, y + h - 8], radius=4,
                        fill=(24, 24, 28))
    d.rectangle([x + 196, y + h - 34, x + w - 10, y + h - 28], fill=CRIMSON)
    for wx in range(206, w - 16, 22):
        d.rectangle([x + wx, y + h - 26, x + wx + 12, y + h - 16],
                    fill=(250, 220, 90))
    chip(d, x + 10, y + 10, "3 DAYS · TIANJIN", F(SANS_B, 12), GOLD, fg=INK)


def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    # parliament dome (flattened) + drum base
    d.ellipse([x + w // 2 - 40, y + 14, x + w // 2 + 40, y + 54], fill=NAVY)
    d.rectangle([x + w // 2 - 34, y + 46, x + w // 2 + 34, y + 58],
                fill=(250, 247, 238))
    d.rectangle([x + w // 2 - 2, y + 6, x + w // 2 + 2, y + 16], fill=GOLD)
    d.rectangle([x + 26, y + 50, x + w - 26, y + h - 8], fill=(250, 247, 238))
    for cx in range(40, w - 34, 22):
        d.rectangle([x + cx, y + 56, x + cx + 8, y + h - 8], fill=(180, 170, 150))
    chip(d, x + 8, y + h - 26, "177–65", F(SANS_B, 11), NAVY)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 70, 110))
    for wy in (y + 52, y + 64, y + 76):
        d.line([x + 6, wy, x + 34, wy - 6, x + 62, wy, x + 90, wy - 6,
                x + 118, wy, x + 146, wy - 6, x + w - 6, wy],
               fill=(120, 190, 230), width=3)
    # pirogue
    d.polygon([(x + 44, y + 34), (x + 142, y + 34), (x + 130, y + 52),
               (x + 56, y + 52)], fill=(120, 70, 30))
    d.line([x + 92, y + 34, x + 92, y + 12], fill=(90, 50, 20), width=3)
    d.polygon([(x + 92, y + 12), (x + 118, y + 30), (x + 92, y + 30)],
              fill=(240, 235, 220))
    chip(d, x + 8, y + 8, "224 FEARED DEAD", F(SANS_B, 11), CRIMSON)


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
    d.polygon([(x, y + h), (x + 70, y + 12), (x + 140, y + h)], fill=(90, 100, 120))
    d.polygon([(x + 60, y + 12), (x + 78, y + 34), (x + 96, y + 12)],
              fill=WHITE)
    d.polygon([(x + 90, y + h), (x + 150, y + 30), (x + w, y + h)],
              fill=(120, 128, 145))
    # river
    d.line([x + 10, y + h - 14, x + 60, y + h - 20, x + 110, y + h - 12,
            x + w - 10, y + h - 18], fill=(60, 140, 200), width=4)
    # houses
    for hx in (30, 62, 96):
        d.polygon([(x + hx, y + h - 26), (x + hx + 12, y + h - 36),
                   (x + hx + 24, y + h - 26)], fill=(180, 60, 40))
        d.rectangle([x + hx, y + h - 26, x + hx + 24, y + h - 12],
                    fill=(240, 225, 200))
    chip(d, x + 8, y + 8, "3,915 MISSING → DEAD", F(SANS_B, 11), GOLD, fg=INK)


def scene_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 40))
    # chip
    d.rounded_rectangle([x + 14, y + 14, x + 78, y + 70], radius=6,
                        fill=(40, 46, 66))
    d.text((x + 24, y + 30), "NVDA", font=F(SANS_B, 15), fill=(120, 200, 120))
    for px in (22, 40, 58):
        d.line([x + px, y + 8, x + px, y + 14], fill=(150, 150, 160), width=2)
        d.line([x + px, y + 70, x + px, y + 76], fill=(150, 150, 160), width=2)
    # capitol dome (half-dome + drum)
    d.pieslice([x + 116, y + 12, x + 164, y + 56], 180, 360,
               fill=(200, 200, 205))
    d.rectangle([x + 116, y + 50, x + 164, y + 58], fill=(200, 200, 205))
    d.rectangle([x + 108, y + 56, x + w - 14, y + h - 10], fill=(220, 220, 225))
    for cx in range(116, w - 20, 16):
        d.rectangle([x + cx, y + 56, x + cx + 6, y + h - 10], fill=(160, 160, 165))
    chip(d, x + 92, y + h - 24, "SENATE", F(SANS_B, 11), NAVY)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 160, 175))
    # rain
    for rx in range(10, w - 6, 18):
        d.line([x + rx, y + 8, x + rx - 6, y + 26], fill=(220, 225, 235), width=2)
    # tents
    for tx, tc in [(16, (240, 235, 220)), (66, (220, 215, 200)),
                   (116, (240, 235, 220))]:
        d.polygon([(x + tx, y + h - 12), (x + tx + 24, y + 44),
                   (x + tx + 48, y + h - 12)], fill=tc)
        d.line([x + tx + 24, y + 44, x + tx + 24, y + h - 12],
               fill=(120, 115, 100), width=2)
    # flood water
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(60, 110, 160))
    chip(d, x + 8, y + 8, "67 CAMPS FLOODED", F(SANS_B, 11), CRIMSON)


# ------------------------------------------------------------ small glyphs
def glyph_clipper(d, x, y, w, h):
    d.ellipse([x + 4, y + 2, x + 30, y + 28], fill=(70, 130, 190))
    d.ellipse([x + 10, y + 8, x + 18, y + 15], fill=(90, 170, 90))
    d.ellipse([x + 18, y + 16, x + 26, y + 24], fill=(90, 170, 90))
    d.line([x + 30, y + 14, x + 44, y + 6], fill=GREY, width=2)
    d.rectangle([x + 40, y + 2, x + 50, y + 10], fill=(120, 120, 130))


def glyph_tower(d, x, y, w, h):
    d.rectangle([x + 14, y + 2, x + 34, y + 28], fill=(120, 125, 140))
    for wy in range(6, 26, 6):
        d.rectangle([x + 18, y + wy, x + 30, y + wy + 3], fill=(240, 230, 180))
    d.ellipse([x + 36, y + 4, x + 46, y + 14], fill=(255, 140, 20))


def glyph_flags(d, x, y, w, h):
    d.line([x + 12, y + 2, x + 12, y + 28], fill=INK, width=2)
    d.rectangle([x + 12, y + 2, x + 32, y + 13], fill=(200, 16, 46))
    d.line([x + 34, y + 2, x + 34, y + 28], fill=INK, width=2)
    d.rectangle([x + 34, y + 2, x + 50, y + 13], fill=(18, 40, 75))
    d.text((x + 36, y + 15), "EU", font=F(SANS_B, 10), fill=NAVY)


def glyph_chart(d, x, y, w, h):
    d.line([x + 4, y + 24, x + 46, y + 4], fill=(40, 140, 70), width=3)
    for px, py in [(6, 22), (16, 17), (26, 12), (36, 8), (44, 5)]:
        d.ellipse([x + px - 2, y + py - 2, x + px + 2, y + py + 2],
                  fill=(40, 140, 70))


def glyph_chess(d, x, y, w, h):
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else WHITE
            d.rectangle([x + 8 + c * 9, y + r * 7, x + 16 + c * 9,
                         y + 6 + r * 7], fill=fill, outline=GREY)
    d.ellipse([x + 40, y + 4, x + 50, y + 14], fill=INK)


# ------------------------------------------------------------ card layouts
def hero_card(d, x, y, w, scene_fn, num, region, color, headline, deck):
    scene_h = 120
    scene_fn(d, x, y, w, scene_h)
    ty = y + scene_h + 8
    d.text((x, ty), "%s · %s" % (num, region), font=F(SANS_B, 11), fill=color)
    ty += 15
    ty = para(d, x, ty, headline, F(SANS_B, 19), INK, w, 22, max_lines=2)
    ty = para(d, x, ty + 2, deck, F(SANS, 12), (60, 58, 50), w, 14,
              max_lines=3)
    return ty


def medium_card(d, x, y, w, scene_fn, num, region, color, headline, deck):
    scene_h = 78
    scene_fn(d, x, y, w, scene_h)
    ty = y + scene_h + 6
    d.text((x, ty), "%s · %s" % (num, region), font=F(SANS_B, 10), fill=color)
    ty += 14
    ty = para(d, x, ty, headline, F(SANS_B, 15), INK, w, 17, max_lines=3)
    ty = para(d, x, ty + 2, deck, F(SANS, 11), (60, 58, 50), w, 13,
              max_lines=4)
    return ty


def small_card(d, x, y, w, glyph_fn, big, color, headline, deck):
    glyph_fn(d, x, y, 52, 28)
    d.text((x + 56, y - 2), big, font=F(SANS_B, 22), fill=color)
    ty = y + 30
    ty = para(d, x, ty, headline, F(SANS_B, 13), INK, w, 15, max_lines=2)
    ty = para(d, x, ty + 2, deck, F(SANS, 11), (60, 58, 50), w, 12,
              max_lines=2)
    return ty


# ------------------------------------------------------------ content
HEROES = [
    (scene_kyiv, "01", "E. EUROPE", CRIMSON,
     "Drone hits Kyiv mall, four killed",
     "A Russian drone struck the Oasis mall in Obolon minutes after the "
     "all-clear — day three of daytime strikes. More than 30 people "
     "were hurt."),
    (scene_climate, "02", "GLOBAL", GOLD_DK,
     "November tops 2°C for the first time",
     "November averaged 2.05°C above pre-industrial levels — the first "
     "month ever past 2°C. El Niño is the strongest since 1950."),
    (scene_tianjin, "03", "E. ASIA", GOLD_DK,
     "Kim wraps up first China state visit in 44 years",
     "Kim Jong Un toured Tianjin port and a smart factory with Wang Huning, "
     "then boarded his train home. Xi and Kim pledged deeper ties."),
]

MEDIUMS = [
    (scene_india, "04", "S. ASIA", GOLD_DK,
     "India votes to grow parliament to 850 seats",
     "Rajya Sabha passed it 177–65; the Lok Sabha grows 543 → 850, a "
     "third of seats for women."),
    (scene_boat, "05", "AFRICA", CRIMSON,
     "Boat capsizes off Mauritania; 224 feared dead",
     "A Senegal pirogue carried 395 people; 171 survived. A record "
     "15,754 reached the Canaries in November."),
    (scene_nepal, "06", "S. ASIA", GOLD_DK,
     "Nepal lists 3,915 missing as dead",
     "The government declared the August flood missing dead; the toll "
     "now stands at 5,366."),
    (scene_nvidia, "07", "N. AMERICA", NAVY,
     "Senate grills Nvidia chief on China chips",
     "Jensen Huang faced the Banking Committee over smuggled chips; a "
     "top lawyer contradicted him."),
    (scene_gaza, "08", "MIDDLE EAST", CRIMSON,
     "Winter storm floods 67 Gaza tent camps",
     "67 displacement sites flooded; 4,902 families hit, ~20,000 tents "
     "damaged; a boy of five drowned."),
]

SMALLS = [
    (glyph_clipper, "3,200 KM", NAVY,
     "Clipper flies past Earth",
     "Clipper swung by Earth at 20:14 UTC to calibrate nine instruments."),
    (glyph_tower, "4 HURT", CRIMSON,
     "Debris hits Riyadh tower",
     "Intercepted debris fell on an office tower — a first for the capital."),
    (glyph_flags, "NUCLEAR PACT", NAVY,
     "Denmark signs French pact",
     "Frederiksen signed a French nuclear-deterrence pact in Paris."),
    (glyph_chart, "181,000", GOLD_DK,
     "US jobless claims lowest since 1969",
     "Claims fell to 181,000 from 189,000 — but Thanksgiving may skew it."),
    (glyph_chess, "5–3", NAVY,
     "Chess Game 8 drawn, Sindarov leads",
     "Game 8 in Geneva drawn in 41 moves; six games remain."),
]

# (region label, element colour, [items]) — REGION-LED, 19 items
MORE = [
    ("MIDDLE EAST", CRIMSON, [
        "Israel: six Bennett MKs defect to Eisenkot.",
        "Iran hosts ECO summit; US naval blockade “worse than war”.",
        "Trump authorises US military aid to Syria.",
        "Gaza peacekeeping force: up to 500 personnel in 60 days.",
        "Iran: tanker hit a sea mine in the Strait of Hormuz.",
    ]),
    ("AFRICA", CRIMSON, [
        "Ethiopia adopts a presidential system; Abiy president.",
    ]),
    ("EUROPE", NAVY, [
        "EU bans AI “nudifier” apps; DSA requests to big tech.",
        "Norway Labour ousts Nobel Peace committee chair Frydnes.",
        "Germany speeds IRIS-T missiles to Ukraine.",
    ]),
    ("E. EUROPE & CAUCASUS", NAVY, [
        "Trump signs Azerbaijan pact, lifts Section 907 limits.",
    ]),
    ("GLOBAL & TECH", GOLD_DK, [
        "Eight tech giants urge post-quantum encryption.",
        "Pentagon: China tested space weapons in low orbit.",
        "Brent rises a third day to $95.53 amid Gulf tanker attacks.",
    ]),
    ("SOUTHEAST ASIA", GOLD_DK, [
        "Cambodia seizes three North Korea-linked cargo ships.",
        "ICC Duterte hearing: Maria Ressa cross-examined.",
        "Indonesia: Prabowo puts rare-earth reserves above $200bn.",
        "Myanmar: rulers lobby abroad as the army hits a hospital.",
    ]),
    ("N. AMERICA & CARIBBEAN", NAVY, [
        "US snubs IMF and World Bank chiefs for Florida G20.",
        "Haiti: hospital reopens; Salvadoran troops guard a plant.",
    ]),
]

DATE_CHECK = ("NOT 3 DEC: Mexico M6.8 quake 30 Nov · Michael Caine died 1 Dec, "
              "aged 93 · Hasina return delayed to 4 Dec · Kyiv toll 24–25 was "
              "2 Dec · Kim visit began 1 Dec")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = 24, 1000
    cw = x1 - x0

    # --- top border: three element segments (navy / crimson / gold)
    seg = cw // 3
    for i, col in enumerate((NAVY, CRIMSON, GOLD)):
        d.rectangle([x0 + i * seg, 0, x0 + (i + 1) * seg - 1, 10], fill=col)
    d.rectangle([x0 + 3 * seg, 0, x1, 10], fill=GOLD)

    # --- masthead
    d.text((x0, 16), "THE WORLD IN ONE DAY", font=F(SERIF_B, 26), fill=INK)
    tw = d.textlength("THE WORLD IN ONE DAY", font=F(SERIF_B, 26))
    d.line([x0 + tw + 12, 32, x1, 32], fill=HAIR, width=1)
    center(d, 512, 48, "THURSDAY, 3 DECEMBER 2026", F(SERIF_B, 44), INK)
    d.line([x0, 96, x1, 96], fill=INK, width=2)

    # --- element legend
    ly = 102
    legend = [("THE RECORD", NAVY), ("THE CONFLICT", CRIMSON),
              ("THE TURNING POINT", GOLD_DK)]
    total = sum(d.textlength(t, font=F(SANS_B, 11)) + 14 for t, _ in legend)
    lx = 512 - total // 2 - 20
    for text, col in legend:
        d.rectangle([lx, ly + 2, lx + 9, ly + 11], fill=col)
        lx += 14
        d.text((lx, ly), text, font=F(SANS_B, 11), fill=col)
        lx += int(d.textlength(text, font=F(SANS_B, 11))) + 40

    # --- stats strip (colour-coded by element)
    sy, sh = 122, 38
    stats = [("32", "STORIES", NAVY), ("10", "REGIONS", NAVY),
             ("2.05°C", "NOVEMBER HEAT", GOLD),
             ("4", "DEAD IN KYIV", CRIMSON), ("850", "SEATS IN INDIA", GOLD)]
    sw = cw // 5
    for i, (num, lab, col) in enumerate(stats):
        cx0 = x0 + i * sw
        d.rectangle([cx0, sy, cx0 + sw - 1, sy + sh], fill=col)
        fg = WHITE if col != GOLD else INK
        center(d, cx0 + sw // 2, sy + 3, num, F(SANS_B, 20), fg)
        center(d, cx0 + sw // 2, sy + 24, lab, F(SANS_B, 10), fg)
    d.line([x0, 166, x1, 166], fill=INK, width=1)

    # --- heroes (3)
    hy = 174
    hw = (cw - 2 * 12) // 3
    ends = []
    for i, (fn, num, region, col, head, deck) in enumerate(HEROES):
        hx = x0 + i * (hw + 12)
        card_strip(d, hx, hy, hw, 236, col)
        ends.append(hero_card(d, hx + 8, hy, hw - 8, fn, num, region, col,
                              head, deck))
    hy_end = max(ends)
    d.line([x0, hy_end + 8, x1, hy_end + 8], fill=HAIR, width=1)

    # --- mediums (5)
    my = hy_end + 16
    mw = (cw - 4 * 10) // 5
    ends = []
    for i, (fn, num, region, col, head, deck) in enumerate(MEDIUMS):
        mx = x0 + i * (mw + 10)
        card_strip(d, mx, my, mw, 172, col)
        ends.append(medium_card(d, mx + 7, my, mw - 7, fn, num, region, col,
                                head, deck))
    my_end = max(ends)
    d.line([x0, my_end + 8, x1, my_end + 8], fill=HAIR, width=1)

    # --- smalls (5)
    smy = my_end + 16
    ends = []
    for i, (glyph, big, col, head, deck) in enumerate(SMALLS):
        sx = x0 + i * (mw + 10)
        d.rectangle([sx, smy, sx + mw - 1, smy + 2], fill=col)
        ends.append(small_card(d, sx, smy + 8, mw, glyph, big, col, head,
                               deck))
    smy_end = max(ends)
    d.line([x0, smy_end + 8, x1, smy_end + 8], fill=INK, width=1)

    # --- MORE, region-led, 3 columns
    moy = smy_end + 16
    d.text((x0, moy), "MORE FROM THURSDAY", font=F(SANS_B, 15), fill=INK)
    d.text((x1 - d.textlength("19 STORIES · 7 REGIONS", font=F(SANS_B, 11)),
            moy + 3), "19 STORIES · 7 REGIONS", font=F(SANS_B, 11), fill=GREY)
    moy += 24
    cols = [MORE[0:2], MORE[2:5], MORE[5:7]]
    colw = (cw - 2 * 12) // 3
    col_ends = []
    for ci, groups in enumerate(cols):
        cx = x0 + ci * (colw + 12)
        cy = moy
        for region, col, items in groups:
            d.rectangle([cx, cy + 1, cx + 9, cy + 10], fill=col)
            d.text((cx + 13, cy), region, font=F(SANS_B, 11), fill=col)
            cy += 15
            for item in items:
                cy = para(d, cx, cy, item, F(SANS, 11), (40, 38, 34),
                          colw, 13, max_lines=2)
                cy += 3
            cy += 5
        col_ends.append(cy)
    more_end = max(col_ends)

    # --- DATE CHECK
    dcy = more_end + 6
    d.rectangle([x0, dcy, x1, dcy + 26], fill=(255, 240, 235))
    d.text((x0 + 6, dcy + 7), "DATE CHECK", font=F(SANS_B, 11), fill=CRIMSON)
    dw = d.textlength("DATE CHECK", font=F(SANS_B, 11)) + 14
    para(d, x0 + dw, dcy + 7, DATE_CHECK, F(SANS, 11), INK,
         cw - dw - 6, 12, max_lines=2)

    # --- footer
    fy = dcy + 34
    center(d, 512, fy, "SOURCES: REUTERS · BBC · AP · AL JAZEERA · KCNA · "
           "NASA · WMO · COPERNICUS · PTI · YONHAP · CHESS.COM",
           F(SANS, 10), GREY)
    center(d, 512, fy + 14, "32 STORIES · 10 REGIONS · 3-5-5 REGION-LED · "
           "THURSDAY 3 DECEMBER 2026", F(SANS_B, 10), INK)
    return img, {"heroes_end": hy_end, "medium_end": my_end,
                 "small_end": smy_end, "more_end": more_end, "footer": fy}


def main():
    img, info = render()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"), "bytes")
    print(info)


if __name__ == "__main__":
    main()
