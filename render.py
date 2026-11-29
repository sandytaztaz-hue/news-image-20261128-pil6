#!/usr/bin/env python3
"""Saturday 28 November 2026 — a one-day news broadsheet, 40 dated stories.

Renders the 1024x1024 front page with PIL: a navy top strip, a classic
serif masthead, a red italic subhead, justified region chips, a UTC strip,
three heroes above a big detailed world map flanked by ten medium cards,
a Day in Numbers strip, the ALSO list with a centre divider and a centred
heading, and the DATE CHECK footer block. All 40 stories are dated to
Saturday 28 November 2026 and drawn from verified reporting.
"""

import os

from PIL import Image, ImageDraw, ImageFont

from worldmap import draw_world_map

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 12
EDGE = PAGE_W - MARGIN

PAPER = (250, 244, 228)
CARD = (255, 252, 244)
NAVY = (18, 38, 74)
CRIMSON = (178, 34, 34)
MAROON = (128, 28, 38)
RULE = (200, 190, 168)
INK = (20, 20, 20)
BODY = (40, 40, 40)
MUTED = (90, 86, 78)
LEAF = (34, 120, 60)
OCEAN_BLUE = (36, 84, 160)
STONE = (110, 110, 110)
SKY = (196, 222, 238)
CHECK_FILL = (255, 240, 238)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
LIB_DIR = "/usr/share/fonts/truetype/liberation/"


def load_font(name, size):
    folder = LIB_DIR if name.startswith("Liberation") else FONT_DIR
    return ImageFont.truetype(os.path.join(folder, name), size)


F_TOP = load_font("DejaVuSans-Bold.ttf", 10)
F_MAST = load_font("DejaVuSerif-Bold.ttf", 45)
F_SUB = load_font("LiberationSerif-Italic.ttf", 17)
F_CHIP = load_font("DejaVuSans-Bold.ttf", 11)
F_UTC = load_font("DejaVuSans-Bold.ttf", 10)
F_KICK = load_font("DejaVuSans-Bold.ttf", 13)
F_CITY = load_font("DejaVuSans-Bold.ttf", 12)
F_TAG = load_font("DejaVuSans-Bold.ttf", 9)
F_REGION = load_font("DejaVuSans-Bold.ttf", 9)
F_HEAD = load_font("DejaVuSerif-Bold.ttf", 15)
F_TEXT = load_font("DejaVuSerif.ttf", 11)
F_WHY = load_font("DejaVuSans-Bold.ttf", 11)
F_SRC = load_font("DejaVuSans.ttf", 9)
F_PILL = load_font("DejaVuSans-Bold.ttf", 9)
F_MAPHEAD = load_font("DejaVuSans-Bold.ttf", 12)
F_MCITY = load_font("DejaVuSans-Bold.ttf", 10)
F_MREGION = load_font("DejaVuSans-Bold.ttf", 8)
F_MHEAD = load_font("DejaVuSerif-Bold.ttf", 12)
F_MTEXT = load_font("DejaVuSerif.ttf", 11)
F_MSOURCE = load_font("DejaVuSans.ttf", 8)
F_SECT = load_font("DejaVuSans-Bold.ttf", 12)
F_FIG = load_font("DejaVuSerif-Bold.ttf", 19)
F_LAB = load_font("DejaVuSerif.ttf", 9)
F_ACITY = load_font("DejaVuSerif-Bold.ttf", 10)
F_ASTORY = load_font("DejaVuSerif.ttf", 10)
F_ASRC = load_font("DejaVuSans.ttf", 8)
F_BOT = load_font("DejaVuSerif.ttf", 10)
F_BOTB = load_font("DejaVuSerif-Bold.ttf", 10)
F_FOOT = load_font("DejaVuSerif-Bold.ttf", 12)
F_LEG = load_font("DejaVuSans.ttf", 9)

canvas = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
pen = ImageDraw.Draw(canvas)


def text_w(text, font):
    return pen.textlength(text, font=font)


def wrap_lines(text, font, max_width):
    lines = []
    current = ""
    for word in text.split(" "):
        trial = (current + " " + word).strip()
        if text_w(trial, font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centred(y, text, font, fill, x0=0, x1=PAGE_W):
    width = text_w(text, font)
    pen.text((x0 + (x1 - x0 - width) / 2, y), text, font=font, fill=fill)


def number_disc(cx, cy, radius, number, font):
    pen.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                fill=CRIMSON)
    label = str(number)
    lw = text_w(label, font)
    pen.text((cx - lw / 2, cy - radius + 1), label, font=font, fill=WHITE)


def status_pill(x_right, y, status):
    fill = {"CONFIRMED": LEAF, "OFFICIAL": OCEAN_BLUE,
            "REPORTED": STONE}[status]
    width = text_w(status, F_PILL) + 12
    x0 = x_right - width
    pen.rounded_rectangle([x0, y, x_right, y + 11], radius=3, fill=fill)
    pen.text((x0 + 6, y + 1), status, font=F_PILL, fill=WHITE)
    return x0

# ------------------------------------------------------------------ data
TOP_LINE = ("THE WORLD IN ONE DAY  ·  40 DATED STORIES  ·  11 REGIONS  ·  "
            "25 FIELDS  ·  ALL FROM SATURDAY 28 NOVEMBER 2026")
MASTHEAD_LINE = "Saturday 28 November 2026"
SUBHEAD_LINE = ("Russian drones hit Ukraine  ·  KMT keeps Taipei as DPP gains  ·  "
                "Netanyahu offers Eisenkot first turn as PM")
REGION_CHIPS = ["N. AMERICA 3", "LATIN AM. 4", "EUROPE 6", "RUS/UKR 4",
                "MID. EAST 4", "AFRICA 4", "S. ASIA 3", "E. ASIA 4",
                "SE ASIA 4", "OCEANIA 2", "GLOBAL 2"]
UTC_LINE = ("THE DAY IN UTC — 06:00 Ukraine drone tally  ·  07:00 Victoria polls "
            "shut  ·  08:00 Taiwan polls shut  ·  13:15 Kamchatka quake  ·  "
            "17:30 LA quake  ·  19:00 Algeria polls shut")
KICKER_LINE = "— HOT VIRAL NEWS —"

HEROES = [
    {"num": 1, "city": "KYIV", "tag": "162 DRONES",
     "region": "EUROPE · RUSSIA–UKRAINE", "scene": "night",
     "headline": "Russian drones hit 13 sites in Ukraine",
     "body": ["162 drones launched overnight, 141 downed by 08:00;",
              "one woman dead in Kyiv."],
     "why": "WHY IT MATTERS: Power, water at risk",
     "source": "[AP]", "status": "CONFIRMED"},
    {"num": 2, "city": "TAIPEI", "tag": "LOCAL POLLS",
     "region": "EAST ASIA · TAIWAN", "scene": "tower",
     "headline": "KMT keeps Taipei; DPP gains",
     "body": ["Chiang Wan-an wins 53.7%, Puma Shen concedes; DPP",
              "takes 10 of 22 cities and counties, up from 5."],
     "why": "WHY IT MATTERS: Beijing watched it",
     "source": "[Taiwan CEC]", "status": "OFFICIAL"},
    {"num": 3, "city": "JERUSALEM", "tag": "OFFER",
     "region": "MIDDLE EAST · ISRAEL", "scene": "domes",
     "headline": "Netanyahu offers to share PM post",
     "body": ["Eisenkot would serve first; he gives Netanyahu 24",
              "hours to answer."],
     "why": "WHY IT MATTERS: Offer, not yet a deal",
     "source": "[CNN]", "status": "CONFIRMED"},
]

MEDIUMS_LEFT = [
    {"num": 4, "city": "MELBOURNE", "region": "OCEANIA", "scene": "ballot",
     "headline": "Labor ousted in Victoria vote",
     "body": "Wilson premier; Carroll loses seat.",
     "source": "[ABC]", "status": "CONFIRMED"},
    {"num": 5, "city": "RIYADH", "region": "MID. EAST", "scene": "missile",
     "headline": "Houthi missile at Riyadh shot down",
     "body": "Sanaa hit; 13 hurt per Houthi media.",
     "source": "[Arab News]", "status": "CONFIRMED"},
    {"num": 6, "city": "ASADABAD", "region": "S. ASIA", "scene": "mountains",
     "headline": "School blast kills 10 pupils",
     "body": "110 hurt; explosives store blamed.",
     "source": "[AFP]", "status": "CONFIRMED"},
    {"num": 7, "city": "MOE BYE", "region": "SE ASIA", "scene": "smoke",
     "headline": "Myanmar strikes kill at least 30",
     "body": "Wedding and market hit, groups say.",
     "source": "[Al Jazeera]", "status": "REPORTED"},
    {"num": 8, "city": "FALKLANDS", "region": "GLOBAL", "scene": "rig",
     "headline": "Sea court rejects Argentina oil bid",
     "body": "Oil plan goes on; 18 votes to 3.",
     "source": "[UN News]", "status": "OFFICIAL"},
]

MEDIUMS_RIGHT = [
    {"num": 9, "city": "MONTEVIDEO", "region": "LATIN AM.", "scene": "stadium",
     "headline": "Palmeiras win Copa Libertadores",
     "body": "Sosa scores; club's fourth title.",
     "source": "[Reuters]", "status": "CONFIRMED"},
    {"num": 10, "city": "TBILISI", "region": "EUROPE", "scene": "crowd",
     "headline": "Thousands rally for EU in Tbilisi",
     "body": "Two years after EU talks halted.",
     "source": "[Arab News]", "status": "CONFIRMED"},
    {"num": 11, "city": "ALGIERS", "region": "AFRICA", "scene": "ballot",
     "headline": "Algeria votes in local elections",
     "body": "Councils and assemblies renewed.",
     "source": "[APS]", "status": "OFFICIAL"},
    {"num": 12, "city": "LOS ANGELES", "region": "N. AMERICA", "scene": "quake",
     "headline": "Quake rattles Los Angeles area",
     "body": "M5.0 and 40+ aftershocks followed.",
     "source": "[CNN]", "status": "CONFIRMED"},
    {"num": 13, "city": "LUSAIL", "region": "MID. EAST", "scene": "race",
     "headline": "Russell on pole for Qatar GP",
     "body": "0.128s clear of Antonelli.",
     "source": "[Reuters]", "status": "CONFIRMED"},
]

DAY_NUMBERS = [
    {"figure": "1,246", "label": "drones downed, per Moscow"},
    {"figure": "61.99%", "label": "Taiwan yes to nuclear power"},
    {"figure": "M6.7", "label": "Kamchatka quake (USGS)"},
    {"figure": "44,500",
     "label": "protesters across France, per Interior Ministry (12,500 in Paris)"},
    {"figure": "34.52%", "label": "Algeria local-vote turnout"},
]

ALSO_ITEMS = [
    {"num": 14, "city": "Moscow", "story": "MoD: drones shot down",
     "source": "AP", "flag": "Russia"},
    {"num": 15, "city": "Rostov", "story": "Kyiv says it hit a refinery",
     "source": "AP", "flag": "Russia"},
    {"num": 16, "city": "Kamchatka", "story": "deep quake, no damage",
     "source": "USGS", "flag": "Russia"},
    {"num": 17, "city": "Manchester", "story": "Brentford beat Utd 4-0",
     "source": "Reuters", "flag": "England"},
    {"num": 18, "city": "London", "story": "All Blacks beat England 26-8",
     "source": "SMH", "flag": "UK"},
    {"num": 19, "city": "Paris", "story": "femicide, prices protests",
     "source": "Reuters", "flag": "France"},
    {"num": 20, "city": "Tirana", "story": "Rama protest clashes",
     "source": "AP", "flag": "Albania"},
    {"num": 21, "city": "Gavdos", "story": "2 migrants die off Crete",
     "source": "Reuters", "flag": "Greece"},
    {"num": 22, "city": "NYC", "story": "delayed 100th Macy's parade",
     "source": "CBS", "flag": "USA"},
    {"num": 23, "city": "Columbus", "story": "Ohio State 45, Michigan 0",
     "source": "Dispatch", "flag": "USA"},
    {"num": 24, "city": "Piura", "story": "El Niño floods, 400 saved",
     "source": "Euronews", "flag": "Peru"},
    {"num": 25, "city": "Chiapas", "story": "Zapatista caravan sets off",
     "source": "AP", "flag": "Mexico"},
    {"num": 26, "city": "Balhaf", "story": "pirates seize, quit UAE ship",
     "source": "AFP", "flag": "Yemen"},
    {"num": 27, "city": "Japan", "story": "signs Gaza recovery pact",
     "source": "Sawa", "flag": "Japan"},
    {"num": 28, "city": "Bissau", "story": "ECOWAS urges vote rethink",
     "source": "Xinhua", "flag": "Guinea-Bissau"},
    {"num": 29, "city": "Sudan", "story": "Burhan: neighbours aid RSF",
     "source": "S. Tribune", "flag": "Sudan"},
    {"num": 30, "city": "Morocco", "story": "film prize to Cameroon",
     "source": "M. Times", "flag": "Morocco"},
    {"num": 31, "city": "Gurugram", "story": "Meta protest hosed",
     "source": "Reuters", "flag": "India"},
    {"num": 32, "city": "Dhaka", "story": "bomb, arson attacks",
     "source": "TBS", "flag": "Bangladesh"},
    {"num": 33, "city": "Taiwan", "story": "yes to nuclear power",
     "source": "T. Times", "flag": "Taiwan"},
    {"num": 34, "city": "Tiangong", "story": "Shenzhou crew handover",
     "source": "Xinhua", "flag": "China"},
    {"num": 35, "city": "Tokyo", "story": "Malinin wins NHK Trophy",
     "source": "Reuters", "flag": "Japan"},
    {"num": 36, "city": "Kuching", "story": "GPS: 29 seats unopposed",
     "source": "Malay Mail", "flag": "Malaysia"},
    {"num": 37, "city": "Vietnam", "story": "floods hit 1,700 homes",
     "source": "VnExpress", "flag": "Vietnam"},
    {"num": 38, "city": "Bangkok", "story": "to ban mine chemicals from Mon.",
     "source": "Reuters", "flag": "Thailand"},
    {"num": 39, "city": "Canberra", "story": "Matildas beat Colombia 3-1",
     "source": "One Turn", "flag": "Australia"},
    {"num": 40, "city": "Chess", "story": "title match level at 2-2",
     "source": "Chess.com", "flag": None},
]

DATE_CHECK_TEXT = (
    "DATE CHECK — Every story on this page happened or was first reported "
    "on Saturday 28 November 2026 (any time zone). Left out, other days: "
    "Kuwait drone strike Thu 26 Nov · S&P on France Fri 27 Nov · Kenya "
    "cult verdict Fri 27 Nov · Spain's election Sun 29 Nov")
HOW_SURE_TEXT = (
    "OFFICIAL — authority's own record · CONFIRMED — 2+ independent outlets "
    "· REPORTED — one outlet · CLAIM — one side's account, attributed")
SOURCES_TEXT = (
    "SOURCES — AP · Reuters · AFP · CNN · Al Jazeera · USGS · Taiwan CEC · "
    "APS · UN News · F1 · ESPN · Xinhua · CBS News · Columbus Dispatch · "
    "Euronews · Sawa · Moorish Times · The Business Standard · Malay Mail · "
    "VnExpress · Chess.com")
FOOTER_TEXT = ("Drawn from verified reporting  ·  All 40 stories dated "
               "Saturday 28 November 2026")

# ------------------------------------------------------------- drawn scenes
NIGHT_SKY = (28, 42, 70)
NIGHT_GROUND = (12, 20, 40)
DRONE = (255, 220, 120)
BLAST = (255, 120, 30)
SUN_YELLOW = (255, 200, 80)
DOME = (150, 120, 80)
GROUND_TAN = (190, 170, 130)
STEEL = (120, 140, 160)
BRICK = (120, 70, 40)
BRICK_LT = (150, 90, 50)


def paint_hero_scene(kind, x0, y0):
    if kind == "night":
        pen.rectangle([x0 + 1, y0 + 34, x0 + 327, y0 + 50], fill=NIGHT_SKY)
        pen.rectangle([x0 + 1, y0 + 51, x0 + 327, y0 + 58], fill=NIGHT_GROUND)
        for dx0, dy0, dx1, dy1 in [(113, 36, 117, 40), (47, 39, 51, 43),
                                   (178, 40, 182, 44), (292, 41, 296, 45)]:
            pen.ellipse([x0 + dx0, y0 + dy0, x0 + dx1, y0 + dy1], fill=DRONE)
        pen.ellipse([x0 + 203, y0 + 36, x0 + 255, y0 + 50], fill=BLAST)
    elif kind == "tower":
        pen.rectangle([x0 + 1, y0 + 34, x0 + 327, y0 + 46], fill=SKY)
        pen.rectangle([x0 + 1, y0 + 47, x0 + 327, y0 + 58], fill=STEEL)
        pen.rectangle([x0 + 137, y0 + 47, x0 + 203, y0 + 56], fill=BRICK_LT)
        pen.rectangle([x0 + 124, y0 + 43, x0 + 216, y0 + 46], fill=BRICK)
        pen.rectangle([x0 + 154, y0 + 36, x0 + 186, y0 + 44], fill=WHITE)
    else:  # domes
        pen.rectangle([x0 + 1, y0 + 34, x0 + 327, y0 + 49], fill=SKY)
        pen.rectangle([x0 + 1, y0 + 50, x0 + 327, y0 + 58], fill=GROUND_TAN)
        pen.ellipse([x0 + 254, y0 + 35, x0 + 300, y0 + 46], fill=SUN_YELLOW)
        pen.ellipse([x0 + 65, y0 + 42, x0 + 125, y0 + 52], fill=DOME)
        pen.ellipse([x0 + 179, y0 + 44, x0 + 223, y0 + 52], fill=DOME)


def paint_medium_scene(kind, x0, y0):
    if kind == "race":
        pen.rectangle([x0 + 1, y0 + 18, x0 + 251, y0 + 27], fill=(220, 220, 220))
        pen.rectangle([x0 + 196, y0 + 19, x0 + 200, y0 + 27], fill=(0, 0, 0))
        pen.rectangle([x0 + 204, y0 + 19, x0 + 208, y0 + 27], fill=(0, 0, 0))
        pen.polygon([(x0 + 26, y0 + 22), (x0 + 28, y0 + 22),
                     (x0 + 87, y0 + 27), (x0 + 44, y0 + 27)], fill=(60, 60, 60))
        pen.polygon([(x0 + 224, y0 + 22), (x0 + 226, y0 + 22),
                     (x0 + 199, y0 + 27), (x0 + 165, y0 + 27)], fill=(60, 60, 60))
        return
    pen.rectangle([x0 + 1, y0 + 18, x0 + 251, y0 + 27], fill=SKY)
    if kind == "ballot":
        pen.rectangle([x0 + 118, y0 + 19, x0 + 143, y0 + 22], fill=WHITE)
        pen.rectangle([x0 + 96, y0 + 21, x0 + 166, y0 + 22], fill=BRICK)
        pen.rectangle([x0 + 1, y0 + 23, x0 + 251, y0 + 27], fill=STEEL)
        pen.rectangle([x0 + 106, y0 + 24, x0 + 156, y0 + 27], fill=BRICK_LT)
    elif kind == "missile":
        pen.polygon([(x0 + 126, y0 + 22), (x0 + 146, y0 + 22),
                     (x0 + 76, y0 + 25), (x0 + 51, y0 + 25)], fill=WHITE)
        pen.ellipse([x0 + 146, y0 + 19, x0 + 196, y0 + 24], fill=(255, 140, 40))
        pen.rectangle([x0 + 1, y0 + 26, x0 + 251, y0 + 27], fill=(150, 120, 90))
    elif kind == "mountains":
        pen.polygon([(x0 + 76, y0 + 18), (x0 + 1, y0 + 28),
                     (x0 + 151, y0 + 28)], fill=(110, 130, 150))
        pen.polygon([(x0 + 188, y0 + 21), (x0 + 100, y0 + 28),
                     (x0 + 251, y0 + 28)], fill=(90, 110, 130))
        pen.ellipse([x0 + 156, y0 + 21, x0 + 196, y0 + 26], fill=BLAST)
    elif kind == "smoke":
        pen.rectangle([x0 + 51, y0 + 20, x0 + 76, y0 + 24], fill=(120, 120, 120))
        pen.rectangle([x0 + 151, y0 + 19, x0 + 176, y0 + 24], fill=(100, 100, 100))
        pen.rectangle([x0 + 1, y0 + 25, x0 + 251, y0 + 27], fill=(120, 160, 90))
    elif kind == "rig":
        pen.rectangle([x0 + 1, y0 + 24, x0 + 251, y0 + 27], fill=(40, 110, 170))
        pen.rectangle([x0 + 88, y0 + 23, x0 + 163, y0 + 25], fill=(30, 30, 30))
        pen.rectangle([x0 + 113, y0 + 20, x0 + 138, y0 + 22], fill=(30, 30, 30))
    elif kind == "stadium":
        pen.rectangle([x0 + 1, y0 + 18, x0 + 251, y0 + 23], fill=(90, 90, 110))
        pen.rectangle([x0 + 1, y0 + 24, x0 + 251, y0 + 27], fill=(40, 140, 60))
        pen.ellipse([x0 + 116, y0 + 21, x0 + 141, y0 + 25], fill=WHITE)
    elif kind == "crowd":
        pen.rectangle([x0 + 156, y0 + 19, x0 + 231, y0 + 27], fill=(0, 51, 153))
        for dx in (24, 54, 84, 114, 139):
            pen.ellipse([x0 + dx, y0 + 22, x0 + dx + 4, y0 + 26],
                        fill=(40, 40, 40))
    elif kind == "quake":
        pen.rectangle([x0 + 1, y0 + 24, x0 + 251, y0 + 27], fill=(90, 100, 120))
        for bx0, bx1 in [(26, 61), (76, 111), (138, 173), (188, 223)]:
            pen.rectangle([x0 + bx0, y0 + 20, x0 + bx1, y0 + 24],
                          fill=(60, 70, 90))
        pen.line([(x0 + 115, y0 + 18), (x0 + 138, y0 + 23)],
                 fill=BLAST, width=5)
        pen.line([(x0 + 138, y0 + 23), (x0 + 115, y0 + 27)],
                 fill=BLAST, width=5)


# ------------------------------------------------------------------- flags
def h_bands(x0, y0, w, h, colours):
    n = len(colours)
    for i, colour in enumerate(colours):
        pen.rectangle([x0, y0 + i * h / n, x0 + w, y0 + (i + 1) * h / n],
                      fill=colour)


def v_bands(x0, y0, w, h, colours):
    n = len(colours)
    for i, colour in enumerate(colours):
        pen.rectangle([x0 + i * w / n, y0, x0 + (i + 1) * w / n, y0 + h],
                      fill=colour)


def paint_flag(name, x0, y0, w=14, h=9):
    blue = (0, 57, 166)
    red = (213, 0, 50)
    green = (0, 122, 61)
    if name == "Russia":
        h_bands(x0, y0, w, h, [WHITE, blue, red])
    elif name == "England":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=WHITE)
        pen.rectangle([x0 + w // 2 - 1, y0, x0 + w // 2 + 1, y0 + h], fill=red)
        pen.rectangle([x0, y0 + h // 2 - 1, x0 + w, y0 + h // 2 + 1], fill=red)
    elif name == "UK":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=(0, 36, 125))
        pen.line([(x0, y0), (x0 + w, y0 + h)], fill=WHITE, width=2)
        pen.line([(x0 + w, y0), (x0, y0 + h)], fill=WHITE, width=2)
        pen.rectangle([x0 + w // 2 - 1, y0, x0 + w // 2 + 1, y0 + h], fill=red)
        pen.rectangle([x0, y0 + h // 2 - 1, x0 + w, y0 + h // 2 + 1], fill=red)
    elif name == "France":
        v_bands(x0, y0, w, h, [blue, WHITE, red])
    elif name == "Albania":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=red)
        pen.ellipse([x0 + 5, y0 + 2, x0 + 9, y0 + 7], fill=(0, 0, 0))
    elif name == "Greece":
        h_bands(x0, y0, w, h, [blue, WHITE, blue, WHITE, blue])
        pen.rectangle([x0, y0, x0 + 6, y0 + 5], fill=blue)
    elif name == "USA":
        h_bands(x0, y0, w, h, [red, WHITE, red, WHITE, red])
        pen.rectangle([x0, y0, x0 + 6, y0 + 5], fill=(0, 36, 125))
    elif name == "Peru":
        v_bands(x0, y0, w, h, [red, WHITE, red])
    elif name == "Mexico":
        v_bands(x0, y0, w, h, [green, WHITE, red])
    elif name == "Yemen":
        h_bands(x0, y0, w, h, [red, WHITE, (0, 0, 0)])
    elif name == "Japan":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=WHITE)
        pen.ellipse([x0 + 5, y0 + 2, x0 + 9, y0 + 7], fill=red)
    elif name == "Guinea-Bissau":
        pen.rectangle([x0, y0, x0 + 5, y0 + h], fill=red)
        pen.rectangle([x0 + 5, y0, x0 + w, y0 + h / 2], fill=green)
        pen.rectangle([x0 + 5, y0 + h / 2, x0 + w, y0 + h], fill=(255, 220, 0))
    elif name == "Sudan":
        h_bands(x0, y0, w, h, [red, WHITE, (0, 0, 0)])
        pen.rectangle([x0, y0, x0 + 4, y0 + h], fill=green)
    elif name == "Morocco":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=red)
        pen.ellipse([x0 + 5, y0 + 2, x0 + 9, y0 + 7], fill=green)
    elif name == "India":
        h_bands(x0, y0, w, h, [(255, 140, 40), WHITE, green])
        pen.ellipse([x0 + 6, y0 + 3, x0 + 8, y0 + 6], fill=NAVY)
    elif name == "Bangladesh":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=green)
        pen.ellipse([x0 + 5, y0 + 2, x0 + 9, y0 + 7], fill=red)
    elif name == "Taiwan":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=red)
        pen.rectangle([x0, y0, x0 + 7, y0 + 5], fill=blue)
    elif name == "China":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=red)
        pen.ellipse([x0 + 2, y0 + 1, x0 + 5, y0 + 4], fill=(255, 220, 0))
    elif name == "Malaysia":
        h_bands(x0, y0, w, h, [red, WHITE, red, WHITE, red])
        pen.rectangle([x0, y0, x0 + 7, y0 + 5], fill=(0, 36, 125))
    elif name == "Vietnam":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=red)
        pen.ellipse([x0 + 5, y0 + 2, x0 + 9, y0 + 7], fill=(255, 220, 0))
    elif name == "Thailand":
        h_bands(x0, y0, w, h, [red, WHITE, blue, WHITE, red])
    elif name == "Australia":
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=(0, 36, 125))
        pen.rectangle([x0, y0, x0 + 7, y0 + 5], fill=(0, 36, 125))
        pen.line([(x0, y0), (x0 + 7, y0 + 5)], fill=WHITE, width=1)
        pen.line([(x0 + 7, y0), (x0, y0 + 5)], fill=WHITE, width=1)
        pen.ellipse([x0 + 10, y0 + 2, x0 + 12, y0 + 4], fill=WHITE)
        pen.ellipse([x0 + 10, y0 + 6, x0 + 12, y0 + 8], fill=WHITE)
    else:
        pen.rectangle([x0, y0, x0 + w, y0 + h], fill=MUTED)


def paint_pawn(x0, y0):
    pen.ellipse([x0 + 4, y0 + 1, x0 + 10, y0 + 7], fill=NAVY)
    pen.rectangle([x0 + 5, y0 + 6, x0 + 9, y0 + 9], fill=NAVY)
    pen.rectangle([x0 + 2, y0 + 9, x0 + 12, y0 + 11], fill=NAVY)

# ------------------------------------------------------------------ top
F_NUM = load_font("DejaVuSans-Bold.ttf", 12)
F_NUMS = load_font("DejaVuSans-Bold.ttf", 8)

pen.rectangle([0, 0, PAGE_W, 24], fill=NAVY)
centred(4, TOP_LINE, F_TOP, WHITE)
centred(28, MASTHEAD_LINE, F_MAST, INK)
pen.line([(MARGIN, 80), (EDGE, 80)], fill=INK, width=1)
centred(84, SUBHEAD_LINE, F_SUB, CRIMSON)

chip_widths = [text_w(c, F_CHIP) + 16 for c in REGION_CHIPS]
chip_gap = (EDGE - MARGIN - sum(chip_widths)) / (len(REGION_CHIPS) - 1)
chip_x = MARGIN
for chip, width in zip(REGION_CHIPS, chip_widths):
    pen.rounded_rectangle([chip_x, 104, chip_x + width, 124], radius=4,
                          fill=MAROON)
    pen.text((chip_x + 8, 109), chip, font=F_CHIP, fill=WHITE)
    chip_x += width + chip_gap

pen.rectangle([0, 128, PAGE_W, 150], fill=NAVY)
centred(132, UTC_LINE, F_UTC, WHITE)
centred(150, KICKER_LINE, F_KICK, CRIMSON)


# ---------------------------------------------------------------- heroes
def draw_hero(hero, x0):
    y0 = 166
    pen.rectangle([x0, y0, x0 + 328, 294], fill=CARD, outline=RULE)
    pen.rectangle([x0, y0, x0 + 328, 186], fill=NAVY)
    number_disc(x0 + 13, 176, 8, hero["num"], F_NUM)
    pen.text((x0 + 30, 172), hero["city"], font=F_CITY, fill=WHITE)
    tag_width = text_w(hero["tag"], F_TAG) + 12
    tag_x = x0 + 323 - tag_width
    pen.rounded_rectangle([tag_x, 170, x0 + 323, 182], radius=3, fill=CRIMSON)
    pen.text((tag_x + 6, 171), hero["tag"], font=F_TAG, fill=WHITE)
    pen.text((x0 + 8, 188), hero["region"], font=F_REGION, fill=MUTED)
    paint_hero_scene(hero["scene"], x0, y0)
    pen.text((x0 + 8, 227), hero["headline"], font=F_HEAD, fill=INK)
    for i, line in enumerate(hero["body"]):
        pen.text((x0 + 8, 245 + i * 11), line, font=F_TEXT, fill=BODY)
    pen.text((x0 + 8, 271), hero["why"], font=F_WHY, fill=CRIMSON)
    pen.text((x0 + 8, 281), hero["source"], font=F_SRC, fill=MUTED)
    status_pill(x0 + 323, 281, hero["status"])


for idx, hero in enumerate(HEROES):
    draw_hero(hero, MARGIN + idx * 336)

# -------------------------------------------------------------- map band
def draw_medium(med, x0, y0):
    pen.rectangle([x0, y0, x0 + 252, y0 + 61], fill=CARD, outline=RULE)
    pen.rectangle([x0, y0, x0 + 252, y0 + 17], fill=NAVY)
    number_disc(x0 + 11, y0 + 8, 7, med["num"], F_NUMS)
    pen.text((x0 + 22, y0 + 3), med["city"], font=F_MCITY, fill=WHITE)
    reg_width = text_w(med["region"], F_MREGION) + 10
    reg_x = x0 + 246 - reg_width
    pen.rounded_rectangle([reg_x, y0 + 3, x0 + 246, y0 + 14], radius=3,
                          fill=MAROON)
    pen.text((reg_x + 5, y0 + 4), med["region"], font=F_MREGION, fill=WHITE)
    paint_medium_scene(med["scene"], x0, y0)
    pen.text((x0 + 8, y0 + 29), med["headline"], font=F_MHEAD, fill=INK)
    pen.text((x0 + 8, y0 + 42), med["body"], font=F_MTEXT, fill=BODY)
    pen.text((x0 + 8, y0 + 51), med["source"], font=F_MSOURCE, fill=MUTED)
    status_pill(x0 + 244, y0 + 49, med["status"])


for row, med in enumerate(MEDIUMS_LEFT):
    draw_medium(med, MARGIN, 298 + row * 69)
for row, med in enumerate(MEDIUMS_RIGHT):
    draw_medium(med, 760, 298 + row * 69)

pen.rectangle([272, 298, 752, 634], fill=CARD, outline=RULE)
pen.rectangle([272, 298, 752, 322], fill=NAVY)
centred(305, "WHERE IT HAPPENED", F_MAPHEAD, WHITE, 272, 752)
draw_world_map(canvas, (278, 328, 746, 610))
pen.text((280, 614), "Pins: stories 1–13, coloured by country.",
         font=F_LEG, fill=MUTED)


# --------------------------------------------------------- day in numbers
pen.rectangle([MARGIN, 638, EDGE, 706], fill=CARD, outline=RULE)
pen.rectangle([MARGIN, 638, EDGE, 658], fill=NAVY)
centred(641, "THE DAY IN NUMBERS", F_SECT, WHITE)
for col, item in enumerate(DAY_NUMBERS):
    col_x = MARGIN + col * 200
    centred(661, item["figure"], F_FIG, CRIMSON, col_x, col_x + 200)
    label_lines = wrap_lines(item["label"], F_LAB, 188)
    for line_no, line in enumerate(label_lines):
        centred(683 + line_no * 11, line, F_LAB, INK, col_x, col_x + 200)

# ------------------------------------------------------------------ also
pen.rectangle([MARGIN, 710, EDGE, 730], fill=NAVY)
centred(713, "ALSO ON SATURDAY 28 NOVEMBER 2026 — 27 MORE DATED STORIES",
        F_SECT, WHITE)
pen.line([(MARGIN, 731), (EDGE, 731)], fill=NAVY, width=1)

for i, item in enumerate(ALSO_ITEMS):
    col = 0 if i < 13 else 1
    row = i if i < 13 else i - 13
    ax = MARGIN if col == 0 else 520
    ay = 733 + row * 13.5
    if item["flag"] is None:
        paint_pawn(ax, ay)
    else:
        paint_flag(item["flag"], ax, ay + 2)
    pen.text((ax + 18, ay), item["city"], font=F_ACITY, fill=INK)
    story_x = ax + 18 + text_w(item["city"], F_ACITY) + 4
    pen.text((story_x, ay), "— " + item["story"], font=F_ASTORY, fill=BODY)
    src_w = text_w(item["source"], F_ASRC)
    pen.text((ax + 492 - src_w, ay), item["source"], font=F_ASRC, fill=MUTED)

pen.line([(512, 732), (512, 921)], fill=NAVY, width=2)


# ----------------------------------------------------------------- bottom
pen.rectangle([MARGIN, 923, EDGE, 957], fill=CHECK_FILL, outline=CRIMSON,
              width=2)
check_lines = wrap_lines(DATE_CHECK_TEXT, F_BOT, 984)
for line_no, line in enumerate(check_lines):
    pen.text((20, 928 + line_no * 12), line, font=F_BOT, fill=INK)

pen.text((MARGIN, 961), "HOW SURE:", font=F_BOTB, fill=NAVY)
sure_x = MARGIN + text_w("HOW SURE: ", F_BOTB)
pen.text((sure_x, 961), HOW_SURE_TEXT, font=F_BOT, fill=INK)

source_lines = wrap_lines(SOURCES_TEXT, F_BOT, 1000)
for line_no, line in enumerate(source_lines):
    pen.text((MARGIN, 973 + line_no * 12), line, font=F_BOT, fill=INK)

centred(998, FOOTER_TEXT, F_FOOT, NAVY)

canvas.save("entry.png")
print("saved entry.png", canvas.size)
