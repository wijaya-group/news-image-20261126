#!/usr/bin/env python3
"""Render the VERDANT news image for Thursday 26 November 2026.

Draws a single 1024x1024 PNG with PIL only. All story data is in this file;
nothing is fetched from the network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (247, 242, 231)
PAPER = (252, 249, 240)
GREEN = (20, 66, 44)        # dark forest green
GREEN2 = (27, 84, 56)
GREEN3 = (46, 110, 78)
GOLD = (176, 141, 44)
GOLD_L = (201, 162, 39)
INK = (28, 32, 28)
MUTED = (96, 96, 88)
RULE = (176, 141, 44)
RED = (158, 42, 32)
BLUE = (38, 74, 110)
TEAL = (24, 96, 104)

# ---------------------------------------------------------------- stories
# Each panel: (number, region, field, headline, summary, why, source, label, art)
LEADS = [
    (1, "EUROPE", "Politics",
     "EU SUMMIT OPENS ON \u20ac1.58 TRILLION BUDGET",
     "Leaders meet in Brussels for a two-day summit on the 2028\u20132034 "
     "budget; conclusions due Friday. Macron warned he will walk out "
     "without a deal by December.",
     "The seven-year budget sets EU spending, defence and Ukraine aid.",
     "European Council / Reuters", "CONFIRMED", "summit"),
    (2, "MIDDLE EAST", "Markets",
     "OIL JUMPS AS HOUTHIS HIT SAUDI REFINERY",
     "Brent $94.71 after the Houthis said they hit Saudi Arabia\u2019s "
     "largest refinery; Iran says mines hit ships in Hormuz. "
     "OPEC+ meets on 29 Nov.",
     "A wider Gulf disruption would push fuel prices up worldwide.",
     "Reuters", "REPORTED", "oil"),
    (3, "WORLD", "Conflict",
     "DRONE WAR: RYAZAN REFINERY ABLAZE",
     "200+ Ukrainian drones hit the Ryazan region, fires at the Rosneft "
     "refinery, 1 hurt; Russia struck Kharkiv and 17 settlements with "
     "80+ drones, 6 hurt, incl. a child.",
     "Both sides now hit energy and logistics deep behind the front.",
     "Al Jazeera", "REPORTED", "drones"),
]

MEDIUM = [
    (4, "EUROPE", "Diplomacy",
     "EU PLEDGES \u20ac45BN FOR UKRAINE IN 2027",
     "\u20ac20bn EU budget + \u20ac25bn military aid \u2014 two-thirds "
     "of Kyiv\u2019s \u20ac70bn gap.",
     "European Council / Reuters", "CONFIRMED", "euro"),
    (5, "EUROPE", "Society",
     "LONDON TUBE STRIKES BEGIN",
     "RMT walkout noon Thu\u2013noon Fri, first of eight; no Circle "
     "or Piccadilly.",
     "The Times", "CONFIRMED", "tube"),
    (6, "MIDDLE EAST", "Conflict",
     "THREE KILLED IN GAZA CITY DRONE STRIKE",
     "Drone hits Tuffah, Gaza City, Thu; three killed, Anadolu "
     "reports.",
     "Anadolu", "REPORTED", "gaza"),
    (7, "EAST ASIA", "Markets",
     "ASIA SHARES BOUNCE BACK",
     "Nikkei +1.6%, KOSPI +1.9%; gold $3,566; US Q3 growth up "
     "to 4.3%.",
     "Reuters", "CONFIRMED", "chart"),
    (8, "NORTH AMERICA", "Politics",
     "TRUMP TARIFF PLAN: 20\u201340% ON 14 PARTNERS",
     "Made Wed; markets react Thu. Duties won't stack on July "
     "rates.",
     "Reuters", "CONFIRMED", "tariff"),
    (9, "NORTH AMERICA", "Markets",
     "NVIDIA SLIDES 3.9% TO $149.30",
     "$2.3 trillion below its October peak of $243.37 as AI "
     "doubts grow.",
     "Reuters", "CONFIRMED", "chip"),
    (10, "NORTH AMERICA", "Society",
     "MACY\u2019S 100TH THANKSGIVING PARADE",
     "8:30am\u2013noon, 2.5 miles, ~3.5m fans; winds may ground "
     "balloons.",
     "Macy's / NWS", "CONFIRMED", "balloon"),
    (11, "NORTH AMERICA", "Society",
     "NOR\u2019EASTER DISRUPTS THANKSGIVING TRAVEL",
     "Airlines waive fees at 9 airports; FAA sees 417,000 flights "
     "in 9 days.",
     "que.com / TheTravel", "REPORTED", "plane"),
    (12, "EAST ASIA", "Business",
     "BANK OF KOREA RAISES RATE TO 3.25%",
     "25bp hike after October pause; chip boom keeps inflation "
     "high.",
     "Reuters", "OFFICIAL", "won"),
    (13, "WORLD", "Sport",
     "CHESS: GAME 3 TODAY, SCORES LEVEL 1\u20131",
     "Gukesh v Sindarov, World Championship, Geneva; games 1\u20132 "
     "both drawn.",
     "FIDE / ChessBase", "CONFIRMED", "chess"),
]

# ALSO ON: (number, region, field, one-liner, source, label)
ALSO_ON = [
    (14, "AFRICA", "Markets",
     "Nigeria FX -82% to $164m (Punch)",
     "Punch", "REPORTED"),
    (15, "SOUTHEAST ASIA", "Diplomacy",
     "Manila to raise H-6 (M. Times)",
     "Manila Times", "REPORTED"),
    (16, "EAST ASIA", "Business",
     "BOJ Tamura: faster hikes (Reuters)",
     "Reuters", "OFFICIAL"),
    (17, "SOUTH ASIA", "Business",
     "Uber names Ranjan, India (Reuters)",
     "Reuters", "OFFICIAL"),
    (18, "EAST ASIA", "Business",
     "China firms top Japan rival (Reuters)",
     "Reuters / JETRO", "CONFIRMED"),
    (19, "NORTH AMERICA", "Tech",
     "Vance: restore Huang at Nvidia (ABC)",
     "ABC", "REPORTED"),
    (20, "OCEANIA", "Society",
     "Heavy rain floods Otago homes (RNZ)",
     "RNZ", "CONFIRMED"),
    (21, "OCEANIA", "Politics",
     "NZ petition seeks $30k cap (RNZ)",
     "RNZ", "CONFIRMED"),
    (22, "OCEANIA", "Society",
     "NZ coroner urges midwifery fix (RNZ)",
     "RNZ", "CONFIRMED"),
    (23, "OCEANIA", "Sport",
     "Oceania Rugby suspended (RNZ)",
     "RNZ", "CONFIRMED"),
    (24, "OCEANIA", "Politics",
     "Victoria $14.47bn plan (Guardian)",
     "The Guardian", "CONFIRMED"),
    (25, "OCEANIA", "Sport",
     "Beale back in Wallabies (ABC)",
     "ABC", "CONFIRMED"),
    (26, "OCEANIA", "Courts",
     "Haydon walks free, Snowtown (ABC)",
     "ABC", "CONFIRMED"),
    (27, "EUROPE", "Politics",
     "Spain votes Sun, PP+Vox 186 (Reuters)",
     "Reuters", "CONFIRMED"),
    (28, "MIDDLE EAST", "Sport",
     "Qatar GP goes ahead (Reuters)",
     "Reuters", "CONFIRMED"),
    (29, "WORLD", "Markets",
     "OPEC+ meets 29 Nov on output (Reuters)",
     "Reuters", "CONFIRMED"),
    (30, "EUROPE", "Business",
     "Bank of England report out (BoE)",
     "Bank of England", "OFFICIAL"),
    (31, "EUROPE", "Society",
     "1,990 migrants reach Canaries (Africanews)",
     "Africanews", "REPORTED"),
    (32, "AFRICA", "Conflict",
     "Nigeria sends terror police (Africanews)",
     "Africanews", "REPORTED"),
    (33, "AFRICA", "Politics",
     "Mkhwanazi to lead Hawks (B. Day)",
     "Business Day", "REPORTED"),
    (34, "NORTH AMERICA", "Politics",
     "US split over Huang claims (Reuters)",
     "Reuters", "REPORTED"),
    (35, "MIDDLE EAST", "Courts",
     "Judges doubt Netanyahu charge (IBC)",
     "IBC Global Times", "REPORTED"),
    (36, "EUROPE", "Diplomacy",
     "NATO chief: ready Europe for war (NATO)",
     "NATO", "REPORTED"),
    (37, "EUROPE", "Diplomacy",
     "Poland urges NATO action (Pol. govt)",
     "Polish govt", "REPORTED"),
    (38, "WORLD", "Conflict",
     "Ukraine hits Samara refineries (SBU)",
     "SBU", "CLAIM"),
    (39, "NORTH AMERICA", "Society",
     "Cessna crash in Gulf, six aboard (USCG)",
     "US Coast Guard", "REPORTED"),
    (40, "WORLD", "Society",
     "Barreto crowned Miss Universe (MU)",
     "Miss Universe", "CONFIRMED"),
    (41, "NORTH AMERICA", "Tech",
     "FCC clears SpaceX data centres (FCC)",
     "FCC", "OFFICIAL"),
    (42, "MIDDLE EAST", "Conflict",
     "Gaza meningitis warning (Gaza health)",
     "Gaza health authorities", "REPORTED"),
    (43, "NORTH AMERICA", "Sport",
     "England make five changes (Eng Rugby)",
     "England Rugby", "CONFIRMED"),
    (44, "SOUTH AMERICA", "Society",
     "Brazil rain toll reaches 8 (Xinhua)",
     "Xinhua", "REPORTED"),
]

NUMBERS = [
    ("\u20ac1.58T", "EU 2028\u201334 budget on the table"),
    ("$94.71", "Brent crude after refinery hit"),
    ("200+", "Ukrainian drones over Ryazan"),
    ("417,000", "Thanksgiving flights in 9 days"),
    ("3.5M", "Macy\u2019s parade spectators"),
    ("1,990", "migrants reach Canaries in a day"),
]

TIMELINE = [
    ("00:54", "Nigeria FX turnover crashes 82%"),
    ("01:37", "Brent $94.71 as Houthis claim refinery hit"),
    ("03:35", "Three killed in Gaza City drone strike"),
    ("10:30", "Bank of England stability report out"),
    ("12:00", "London Tube strike begins"),
    ("13:30", "Macy\u2019s 100th parade steps off, New York"),
    ("14:00", "Chess Game 3: Gukesh v Sindarov, Geneva"),
]

LEFT_OUT = [
    "Savasleyka airbase strike \u2014 25 Nov",
    "Sudan Blue Nile drone strikes \u2014 25 Nov",
    "Ramaphosa Phala Phala win \u2014 25 Nov",
    "Malaysia sues Google $146M \u2014 25 Nov",
    "Poundland collapse \u2014 25 Nov",
    "Shenzhou-24 docks at Tiangong \u2014 25 Nov",
    "JAXA LUPEX rover unveiled \u2014 25 Nov",
]
NOT_YET = [
    "Taiwan votes Sat 28 Nov",
    "Chess Game 4 Sat 28 Nov",
    "Fed decision 8\u20139 Dec",
    "OPEC+ meets 29 Nov",
    "Spain election Sun 29 Nov",
]

REGIONS = ["EUROPE", "MIDDLE EAST", "AFRICA", "EAST ASIA", "SOUTH ASIA",
           "SOUTHEAST ASIA", "NORTH AMERICA", "SOUTH AMERICA", "OCEANIA",
           "WORLD"]
FIELDS = ["Politics", "Diplomacy", "Business", "Markets", "Tech", "Sport",
          "Science", "Conflict", "Courts", "Society"]

ALL_STORIES = [(n, r, f) for (n, r, f, *_rest) in LEADS + MEDIUM] + \
              [(n, r, f) for (n, r, f, *_rest) in ALSO_ON]
TOTAL = len(ALL_STORIES)

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu/"


def font(size, bold=False, serif=False, italic=False):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else (
            "DejaVuSerif-Italic.ttf" if italic else "DejaVuSerif.ttf")
    else:
        if bold:
            name = "DejaVuSans-Bold.ttf"
        elif italic:
            name = "DejaVuSans-Oblique.ttf"
        else:
            name = "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(FD + name, size)
    except OSError:
        return ImageFont.truetype(FD + "DejaVuSans.ttf", size)


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, f, fill, leading=None, align="left", box_w=None):
    if leading is None:
        leading = int(f.size * 1.22)
    for ln in lines:
        if align == "center" and box_w is not None:
            draw.text((x + (box_w - tw(draw, ln, f)) / 2, y), ln, font=f, fill=fill)
        else:
            draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def label_color(label):
    return {"CONFIRMED": (46, 110, 78), "OFFICIAL": (38, 74, 110),
            "REPORTED": (158, 110, 20), "CLAIM": (158, 42, 32),
            "ONGOING": (96, 96, 88)}[label]


def region_counts():
    counts = {r: 0 for r in REGIONS}
    for (_n, r, _f) in ALL_STORIES:
        counts[r] += 1
    return counts


def field_counts():
    counts = {f: 0 for f in FIELDS}
    for (_n, _r, f) in ALL_STORIES:
        counts[f] += 1
    return counts


def source_count():
    srcs = set()
    for s in LEADS + MEDIUM:
        srcs.add(s[7])
    for s in ALSO_ON:
        srcs.add(s[4])
    return len(srcs)


# ---------------------------------------------------------------- art scenes
def draw_stars(draw, cx, cy, r, n=12, size=3, fill=GOLD_L):
    import math
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        x = cx + r * math.cos(a)
        y = cy + r * math.sin(a)
        draw.ellipse([x - size, y - size, x + size, y + size], fill=fill)


def art_scene(draw, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if kind == "summit":
        draw.rectangle(box, fill=(24, 48, 84))
        draw_stars(draw, x0 + w // 2, y0 + h // 2 - 6, 34, size=4)
        draw.ellipse([x0 + w // 2 - 9, y0 + h // 2 - 15, x0 + w // 2 + 9,
                      y0 + h // 2 + 3], fill=GOLD_L)
        for i in range(5):
            cx = x0 + 30 + i * (w - 60) // 4
            draw.rectangle([cx - 7, y1 - 26, cx + 7, y1 - 8], fill=(210, 210, 200))
            draw.rectangle([cx - 12, y1 - 30, cx + 12, y1 - 26], fill=(210, 210, 200))
        draw.rectangle([x0, y1 - 8, x1, y1], fill=(210, 210, 200))
    elif kind == "oil":
        draw.rectangle(box, fill=(42, 28, 20))
        draw.polygon([(x0 + w * 0.62, y1 - 8), (x0 + w * 0.72, y0 + 14),
                      (x0 + w * 0.82, y1 - 8)], fill=(20, 20, 18))
        draw.polygon([(x0 + w * 0.68, y0 + 30), (x0 + w * 0.72, y0 + 14),
                      (x0 + w * 0.76, y0 + 30)], fill=(230, 120, 30))
        draw.ellipse([x0 + w * 0.66, y0 + 8, x0 + w * 0.78, y0 + 34],
                     fill=(245, 170, 40))
        draw.rectangle([x0 + 18, y1 - 34, x0 + 52, y1 - 8], fill=(120, 60, 30))
        draw.rectangle([x0 + 18, y1 - 40, x0 + 52, y1 - 34], fill=(150, 80, 40))
        draw.line([x0 + w * 0.72, y0 + 14, x0 + w * 0.55, y0 + 40],
                  fill=(245, 170, 40), width=3)
    elif kind == "drones":
        draw.rectangle(box, fill=(16, 20, 34))
        import random
        rnd = random.Random(7)
        for _ in range(26):
            sx = x0 + rnd.randint(4, w - 4)
            sy = y0 + rnd.randint(4, h - 30)
            draw.point((sx, sy), fill=(220, 220, 200))
        draw.ellipse([x0 + w * 0.60, y0 + h - 46, x0 + w * 0.95, y0 + h - 6],
                     fill=(245, 140, 30))
        draw.ellipse([x0 + w * 0.66, y0 + h - 58, x0 + w * 0.88, y0 + h - 20],
                     fill=(250, 200, 60))
        for i in range(3):
            bx = x0 + 16 + i * 34
            draw.rectangle([bx, y1 - 34, bx + 24, y1 - 8], fill=(60, 60, 70))
            draw.rectangle([bx + 4, y1 - 46, bx + 20, y1 - 34], fill=(60, 60, 70))
        for dx, dy in ((w * 0.30, 18), (w * 0.45, 30), (w * 0.55, 14)):
            cx, cy = x0 + dx, y0 + dy
            draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(200, 200, 190))
            draw.line([cx - 12, cy, cx + 12, cy], fill=(200, 200, 190), width=2)
            draw.line([cx, cy - 8, cx, cy + 8], fill=(200, 200, 190), width=2)
    else:
        draw.rectangle(box, fill=GREEN2)


def art_band(draw, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = x0 + w // 2, y0 + h // 2
    f_big = font(30, bold=True)
    if kind == "euro":
        draw.rectangle(box, fill=(24, 48, 84))
        draw.text((cx - 11, cy - 8), "\u20ac", font=f_big, fill=GOLD_L)
    elif kind == "tube":
        draw.rectangle(box, fill=(158, 42, 32))
        draw.rounded_rectangle([x0 + w // 2 - 34, y0 + 8, x0 + w // 2 + 34, y1 - 8],
                               radius=8, fill=(240, 240, 235))
        draw.rectangle([x0 + w // 2 - 26, y0 + 14, x0 + w // 2 + 26, y0 + 26],
                       fill=(38, 74, 110))
        draw.line([x0 + w // 2 - 34, y1 - 16, x0 + w // 2 + 34, y1 - 16],
                  fill=(158, 42, 32), width=3)
    elif kind == "gaza":
        draw.rectangle(box, fill=(90, 60, 40))
        for i, r in enumerate((16, 12, 8)):
            draw.ellipse([cx - r, cy - 14 - i * 6, cx + r, cy + 6 - i * 6],
                         fill=(200 - i * 30, 180 - i * 25, 160 - i * 20))
        draw.rectangle([x0 + 10, y1 - 12, x1 - 10, y1 - 6], fill=(60, 40, 28))
    elif kind == "chart":
        draw.rectangle(box, fill=(27, 84, 56))
        pts = [(x0 + 12, y1 - 14), (x0 + w * 0.3, y1 - 30), (x0 + w * 0.5, y1 - 22),
               (x0 + w * 0.7, y1 - 40), (x1 - 12, y1 - 48)]
        draw.line(pts, fill=(255, 255, 255), width=3, joint="curve")
        draw.polygon([(x1 - 22, y1 - 48), (x1 - 8, y1 - 48), (x1 - 14, y1 - 38)],
                     fill=(255, 255, 255))
    elif kind == "tariff":
        draw.rectangle(box, fill=(120, 30, 26))
        draw.text((cx - 14, cy - 8), "%", font=f_big, fill=(255, 235, 200))
    elif kind == "chip":
        draw.rectangle(box, fill=(20, 50, 38))
        draw.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(40, 90, 66),
                       outline=GOLD_L, width=2)
        draw.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD_L)
        for dx in (-22, 22):
            draw.line([cx + dx, cy - 10, cx + dx, cy + 10], fill=GOLD_L, width=2)
    elif kind == "balloon":
        draw.rectangle(box, fill=(120, 170, 205))
        draw.ellipse([cx - 20, y0 + 4, cx + 20, y0 + 36], fill=(200, 60, 60))
        draw.ellipse([cx - 20, y0 + 4, cx - 2, y0 + 36], fill=(220, 90, 90))
        draw.line([cx, y0 + 36, cx - 6, y1 - 4], fill=(90, 90, 90), width=2)
        draw.rectangle([cx - 14, y1 - 10, cx + 14, y1 - 4], fill=(240, 240, 235))
    elif kind == "plane":
        draw.rectangle(box, fill=(90, 110, 130))
        draw.polygon([(x0 + 20, cy), (x0 + w - 20, cy - 8), (x0 + w - 20, cy + 8)],
                     fill=(245, 245, 240))
        draw.polygon([(x0 + w * 0.55, cy), (x0 + w * 0.62, cy - 16),
                      (x0 + w * 0.68, cy)], fill=(245, 245, 240))
        for i in range(4):
            draw.line([x0 + 14 + i * 10, y0 + 6, x0 + 10 + i * 10, y0 + 14],
                      fill=(200, 210, 220), width=2)
    elif kind == "won":
        draw.rectangle(box, fill=TEAL)
        draw.text((cx - 13, cy - 8), "\u20a9", font=f_big, fill=(255, 255, 255))
    elif kind == "chess":
        for r in range(2):
            for c in range(8):
                col = (245, 242, 230) if (r + c) % 2 == 0 else (30, 30, 28)
                draw.rectangle([x0 + c * w // 8, y0 + r * h // 2,
                                x0 + (c + 1) * w // 8, y0 + (r + 1) * h // 2],
                               fill=col)
        draw.text((cx - 11, cy - 10), "\u265e", font=font(30, bold=True),
                  fill=(158, 42, 32))
    else:
        draw.rectangle(box, fill=GREEN2)


# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 20), (-90, 15), (-95, 16), (-100, 20), (-105, 22),
     (-110, 25), (-115, 30), (-120, 35), (-125, 42), (-125, 49), (-135, 58),
     (-150, 60), (-165, 60)],
    [(-80, 10), (-75, 10), (-70, 12), (-60, 8), (-52, 5), (-50, 0),
     (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-60, -40),
     (-65, -45), (-70, -52), (-73, -50), (-75, -40), (-72, -30), (-70, -18),
     (-78, -10), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 66),
     (40, 68), (45, 68), (50, 69), (55, 68), (60, 69), (65, 69), (68, 66),
     (60, 60), (55, 55), (50, 52), (45, 48), (40, 45), (35, 45), (30, 45),
     (28, 44), (23, 40), (20, 40), (18, 42), (15, 44), (12, 44), (8, 44),
     (3, 43), (0, 40), (-2, 37), (-6, 36)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 20), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, 0), (13, -5),
     (12, -12), (13, -18), (14, -22), (16, -28), (19, -34), (26, -34),
     (32, -28), (35, -22), (40, -15), (40, -10), (42, -5), (46, 0), (51, 2),
     (51, 10), (48, 11), (43, 12), (40, 15), (38, 18), (37, 22), (35, 28),
     (32, 31), (25, 32), (20, 32), (15, 32), (10, 34)],
    [(68, 66), (75, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 67), (178, 65), (170, 60), (160, 55), (155, 50), (145, 45),
     (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 32),
     (118, 25), (110, 20), (105, 10), (100, 8), (98, 12), (95, 16),
     (92, 20), (90, 22), (86, 20), (82, 16), (80, 13), (76, 10), (73, 15),
     (70, 20), (66, 25), (62, 25), (58, 26), (56, 28), (52, 28), (50, 30),
     (48, 30), (44, 29), (42, 15), (40, 12), (43, 12), (45, 12), (48, 14),
     (50, 16), (55, 17), (58, 20), (60, 25), (62, 25), (65, 30), (66, 35),
     (68, 40), (70, 42), (72, 45), (75, 48), (78, 50), (80, 55), (85, 60),
     (90, 62), (95, 65), (100, 68)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12),
     (135, -12), (132, -11), (130, -12), (126, -14), (122, -17), (118, -20)],
]

# panel number -> (lon, lat) of its pin
PINS = {1: (4.4, 50.9), 2: (30.5, 50.5), 3: (39.7, 54.6), 4: (50.1, 26.6),
        5: (34.5, 31.5), 6: (139.7, 35.7), 7: (-77.0, 38.9), 8: (-122.0, 37.4),
        9: (-74.0, 40.7), 10: (-71.0, 42.4), 11: (127.0, 37.5),
        12: (-0.1, 51.5), 13: (6.1, 46.2)}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(216, 228, 216), outline=GREEN, width=1)
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58

    def proj(lon, lat):
        px = x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0)
        py = y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0)
        return px, py

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(125, 168, 122), outline=(70, 110, 70))
    f_pin = font(10, bold=True)
    offs = {1: (14, -12), 2: (12, 10), 3: (16, -4), 4: (12, 8),
            5: (-14, 10), 9: (-14, 10), 10: (14, -10),
            12: (-16, -8), 13: (14, 12)}
    for num, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        dx, dy = offs.get(num, (0, 0))
        qx, qy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            draw.line([px, py, qx, qy], fill=(120, 120, 110), width=1)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        r = 9
        draw.ellipse([qx - r, qy - r, qx + r, qy + r], fill=GOLD,
                     outline=(255, 255, 255), width=1)
        t = str(num)
        draw.text((qx - tw(draw, t, f_pin) / 2, qy - 7), t, font=f_pin,
                  fill=(255, 255, 255))

# ---------------------------------------------------------------- layout
def fit_lines(draw, text, f, max_w, max_lines):
    lines = wrap(draw, text, f, max_w)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    while lines and tw(draw, lines[-1] + " \u2026", f) > max_w:
        words = lines[-1].split()
        if len(words) <= 1:
            break
        lines[-1] = " ".join(words[:-1])
    lines[-1] = lines[-1] + " \u2026"
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 96], fill=GREEN)
    draw.rectangle([0, 96, W, 99], fill=GOLD)
    f_title = font(38, bold=True, serif=True)
    f_date = font(19, bold=True)
    f_tag = font(10, bold=True)
    draw.text((16, 8), "THE WORLD IN ONE DAY", font=f_title, fill=(252, 249, 240))
    draw.text((16, 52), "Thursday 26 November 2026", font=f_date, fill=GOLD_L)
    draw.text((16, 78), "THE DAY\u2019S NEWS, IN ONE PAGE \u2014 VERIFIED FROM THE WIRES",
              font=f_tag, fill=(190, 205, 190))
    stats = [("STORIES", str(TOTAL)), ("REGIONS", str(len(REGIONS))),
             ("SOURCES", str(source_count())),
             ("FIELDS", str(sum(1 for v in field_counts().values() if v > 0)))]
    bx = W - 16 - 4 * 108
    for i, (lab, val) in enumerate(stats):
        x = bx + i * 108
        draw.rectangle([x, 12, x + 100, 84], outline=GOLD, width=1)
        draw.rectangle([x, 12, x + 100, 34], fill=GREEN2)
        f_v = font(24, bold=True)
        f_l = font(9, bold=True)
        draw.text((x + (100 - tw(draw, val, f_v)) / 2, 38), val, font=f_v,
                  fill=(252, 249, 240))
        draw.text((x + (100 - tw(draw, lab, f_l)) / 2, 14), lab, font=f_l,
                  fill=(252, 249, 240))


def draw_region_bar(draw):
    draw.rectangle([0, 99, W, 124], fill=GREEN2)
    rc = region_counts()
    parts = [f"{r} {rc[r]}" for r in REGIONS]
    txt = " \u00b7 ".join(parts)
    for size in (11, 10, 9):
        f = font(size, bold=True)
        if tw(draw, txt, f) <= 1000:
            break
    draw.text(((W - tw(draw, txt, f)) / 2, 105), txt, font=f,
              fill=(252, 249, 240))


def draw_fields_row(draw):
    fc = field_counts()
    parts = [f"{f} {fc[f]}" for f in FIELDS if fc[f] > 0]
    f = font(11, bold=True)
    txt = "FIELDS \u2014 " + "  \u00b7  ".join(parts)
    draw.text(((W - tw(draw, txt, f)) / 2, 127), txt, font=f, fill=INK)


def draw_lead(draw, item, x, y, w, h):
    num, region, field, head, summ, why, src, lab, art = item
    draw.rectangle([x, y, x + w, y + h], fill=PAPER, outline=GREEN, width=1)
    art_scene(draw, (x + 1, y + 1, x + w - 1, y + 73), art)
    f_num = font(13, bold=True)
    draw.ellipse([x + 8, y + 6, x + 30, y + 28], fill=GOLD)
    t = str(num)
    draw.text((x + 19 - tw(draw, t, f_num) / 2, y + 9), t, font=f_num,
              fill=(255, 255, 255))
    f_reg = font(9, bold=True)
    reg_txt = f"{region} \u00b7 {field.upper()}"
    draw.rectangle([x + 33, y + 5, x + 43 + tw(draw, reg_txt, f_reg), y + 25],
                   fill=(16, 40, 30))
    draw.text((x + 36, y + 10), reg_txt, font=f_reg, fill=(255, 255, 255))
    f_head = font(15, bold=True)
    hy = y + 78
    for ln in fit_lines(draw, head, f_head, w - 20, 2):
        draw.text((x + 10, hy), ln, font=f_head, fill=INK)
        hy += 17
    f_sum = font(11)
    sy = hy + 2
    for ln in fit_lines(draw, summ, f_sum, w - 20, 3):
        draw.text((x + 10, sy), ln, font=f_sum, fill=INK)
        sy += 13
    f_why = font(10, italic=True)
    wy = sy + 2
    for ln in fit_lines(draw, "WHY IT MATTERS: " + why, f_why, w - 20, 2):
        draw.text((x + 10, wy), ln, font=f_why, fill=(70, 70, 60))
        wy += 12
    f_src = font(9, bold=True)
    draw.text((x + 10, y + h - 15), f"Source: {src}", font=f_src, fill=MUTED)
    lab_w = tw(draw, lab, f_src) + 10
    draw.rectangle([x + w - lab_w - 8, y + h - 16, x + w - 8, y + h - 3],
                   fill=label_color(lab))
    draw.text((x + w - lab_w - 3, y + h - 14), lab, font=f_src,
              fill=(255, 255, 255))


def draw_medium(draw, item, x, y, w, h):
    num, region, field, head, summ, src, lab, art = item
    draw.rectangle([x, y, x + w, y + h], fill=PAPER, outline=GREEN, width=1)
    art_band(draw, (x + 1, y + 1, x + w - 1, y + 33), art)
    f_num = font(11, bold=True)
    draw.ellipse([x + 6, y + 4, x + 24, y + 22], fill=GOLD)
    t = str(num)
    draw.text((x + 15 - tw(draw, t, f_num) / 2, y + 6), t, font=f_num,
              fill=(255, 255, 255))
    f_reg = font(8, bold=True)
    reg_txt = f"{region} \u00b7 {field.upper()}"
    draw.rectangle([x + 26, y + 3, x + 32 + tw(draw, reg_txt, f_reg), y + 21],
                   fill=(16, 40, 30))
    draw.text((x + 28, y + 7), reg_txt, font=f_reg, fill=(255, 255, 255))
    f_head = font(11, bold=True)
    hy = y + 36
    for ln in fit_lines(draw, head, f_head, w - 14, 2):
        draw.text((x + 7, hy), ln, font=f_head, fill=INK)
        hy += 13
    f_sum = font(9)
    sy = hy + 2
    for ln in fit_lines(draw, summ, f_sum, w - 14, 2):
        draw.text((x + 7, sy), ln, font=f_sum, fill=INK)
        sy += 10
    f_src = font(8, bold=True)
    draw.text((x + 7, y + h - 12), f"{src}", font=f_src, fill=MUTED)
    lab_w = tw(draw, lab, f_src) + 8
    draw.rectangle([x + w - lab_w - 5, y + h - 13, x + w - 5, y + h - 2],
                   fill=label_color(lab))
    draw.text((x + w - lab_w - 1, y + h - 11), lab, font=f_src,
              fill=(255, 255, 255))


def draw_numbers(draw, y0, y1):
    draw.rectangle([0, y0, W, y1], fill=GREEN)
    draw.rectangle([0, y0, W, y0 + 2], fill=GOLD)
    f_title = font(11, bold=True)
    draw.text((16, y0 + 5), "THE DAY IN NUMBERS", font=f_title, fill=GOLD_L)
    col_w = (W - 32) / 3
    f_num = font(64, bold=True)
    f_lab = font(10)
    for row in range(2):
        for i in range(3):
            val, lab = NUMBERS[row * 3 + i]
            cx = 16 + i * col_w + col_w / 2
            ny = y0 + 14 + row * 74
            draw.text((cx - tw(draw, val, f_num) / 2, ny), val, font=f_num,
                      fill=(252, 249, 240))
            draw.text((cx - tw(draw, lab, f_lab) / 2, ny + 64), lab,
                      font=f_lab, fill=(200, 215, 200))


def draw_timeline(draw, y0, y1):
    draw.rectangle([0, y0, W, y1], fill=CREAM)
    f_title = font(11, bold=True)
    draw.text((16, y0 + 4), "UTC TIMELINE", font=f_title, fill=GREEN)
    col_w = (W - 32 - 110) / 7
    f_time = font(12, bold=True)
    f_txt = font(9)
    for i, (t, txt) in enumerate(TIMELINE):
        x = 130 + i * col_w
        draw.text((x, y0 + 4), t, font=f_time, fill=RED)
        for j, ln in enumerate(fit_lines(draw, txt, f_txt, col_w - 8, 2)):
            draw.text((x, y0 + 20 + j * 11), ln, font=f_txt, fill=INK)
    draw.line([0, y1 - 1, W, y1 - 1], fill=GOLD, width=1)


def draw_also_on(draw, x0, y0, x1, y1):
    f_head = font(12, bold=True)
    draw.text((x0, y0), f"ALSO ON \u2014 {len(ALSO_ON)} MORE STORIES",
              font=f_head, fill=GREEN)
    col_w = (x1 - x0 - 16) / 3
    avail_h = y1 - (y0 + 22)
    items = [(n, f"{n} \u00b7 {t}") for (n, _r, _f, t, _s, _l) in ALSO_ON]
    cols = [items[i::3] for i in range(3)]
    chosen = None
    for size in (9, 8.5, 8, 7.5):
        f_item = ImageFont.truetype(FD + "DejaVuSans.ttf", int(size))
        leading = int(size) + 3
        heights = []
        for col in cols:
            total = 0
            for (_n, txt) in col:
                total += len(wrap(draw, txt, f_item, col_w - 4)) * leading + 2
            heights.append(total)
        if max(heights) <= avail_h:
            chosen = (f_item, leading, heights)
            break
    if chosen is None:
        raise AssertionError(f"ALSO ON does not fit: {heights} > {avail_h}")
    f_item, leading, _heights = chosen
    max_y = 0
    for ci, col in enumerate(cols):
        cx = x0 + ci * (col_w + 8)
        cy = y0 + 22
        for (_n, txt) in col:
            for ln in wrap(draw, txt, f_item, col_w - 4):
                draw.text((cx, cy), ln, font=f_item, fill=INK)
                cy += leading
            cy += 2
        max_y = max(max_y, cy)
    assert max_y <= y1, f"ALSO ON overflow: {max_y} > {y1}"
    return max_y


def draw_footer(draw, y0, y1):
    draw.rectangle([0, y0, W, y1], fill=GREEN)
    f_head = font(10, bold=True)
    f_txt = font(9)
    cols = [
        (16, 340, "DATE CHECK \u2014 LEFT OUT (NOT 26 NOV)",
         " \u00b7 ".join(LEFT_OUT)),
        (366, 330, "NOT YET (AFTER 26 NOV)",
         " \u00b7 ".join(NOT_YET)),
        (706, 302, "HOW SURE ARE WE?",
         "REPORTED = as reported  \u00b7  CONFIRMED = cross-checked  \u00b7  "
         "OFFICIAL = from the institution  \u00b7  CLAIM = one side\u2019s claim  "
         "\u00b7  ONGOING = still developing"),
    ]
    for x, w, head, body in cols:
        draw.text((x, y0 + 5), head, font=f_head, fill=GOLD_L)
        yy = y0 + 20
        for ln in wrap(draw, body, f_txt, w):
            draw.text((x, yy), ln, font=f_txt, fill=(230, 235, 225))
            yy += 12


def build():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_region_bar(draw)
    draw_fields_row(draw)
    lead_w, lead_h = 322, 194
    for i, item in enumerate(LEADS):
        draw_lead(draw, item, 16 + i * (lead_w + 13), 142, lead_w, lead_h)
    med_w, med_h = 190, 97
    for row in range(2):
        for i in range(5):
            item = MEDIUM[row * 5 + i]
            draw_medium(draw, item, 16 + i * (med_w + 10),
                        336 + row * 97, med_w, med_h)
    draw_numbers(draw, 530, 700)
    draw_timeline(draw, 700, 744)
    f_map = font(12, bold=True)
    draw.text((16, 750), "WHERE IT HAPPENED \u2014 PANEL STORIES 1\u201313",
              font=f_map, fill=GREEN)
    draw_map(draw, (16, 768, 426, 948))
    draw_also_on(draw, 442, 750, 1008, 948)
    draw_footer(draw, 956, 1024)
    img.save(OUT, optimize=True)
    return OUT


if __name__ == "__main__":
    path = build()
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")
