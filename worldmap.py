"""Detailed world map for the Sum 28 news broadsheet (Saturday 28 Nov 2026).

Draws a realistic world map into a box on a PIL image: shaded blue ocean with
a light graticule, tan land with recognisable coastlines (Americas with the
Gulf of Mexico and the South America taper, Europe, Africa with the bulge and
the horn, Asia with India / SE Asia / Japan, Australia), faint country
borders in the regions that matter (Europe / Middle East especially), inland
seas, and the 13 story pins coloured by country flag with non-overlapping
city labels.

Projection: plain equirectangular stretched to fill the given box exactly
(latitude 84N to 58S), so the map fills its band with no empty sea at the
bottom. All coastline coordinates below are typed from general geographic
knowledge as (longitude, latitude) pairs.
"""

from PIL import Image, ImageDraw, ImageFont

LAT_TOP = 84.0
LAT_BOTTOM = -58.0

OCEAN_TOP = (206, 226, 240)
OCEAN_BOTTOM = (168, 199, 224)
OCEAN_DEEP = (150, 186, 216)
LAND_FILL = (232, 220, 192)
LAND_EDGE = (179, 155, 109)
BORDER_COLOUR = (154, 143, 122)
GRATICULE_COLOUR = (255, 255, 255)
OCEAN_LABEL_COLOUR = (96, 128, 158)
INK = (18, 32, 66)

_FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def _load_font(size, bold=True):
    path = _FONT_DIRS[0] if bold else _FONT_DIRS[1]
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def _project(lon, lat, box):
    x0, y0, x1, y1 = box
    w = float(x1 - x0)
    h = float(y1 - y0)
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (LAT_TOP - lat) / (LAT_TOP - LAT_BOTTOM) * h
    return (x, y)


def _poly(points, box):
    return [_project(lon, lat, box) for lon, lat in points]


def _ocean_base(box):
    """Vertical ocean gradient with soft deeper patches in the big basins."""
    x0, y0, x1, y1 = box
    w = max(1, x1 - x0)
    h = max(1, y1 - y0)
    img = Image.new("RGB", (w, h), OCEAN_TOP)
    px = img.load()
    for yy in range(h):
        t = yy / max(1, h - 1)
        r = int(OCEAN_TOP[0] + (OCEAN_BOTTOM[0] - OCEAN_TOP[0]) * t)
        g = int(OCEAN_TOP[1] + (OCEAN_BOTTOM[1] - OCEAN_TOP[1]) * t)
        b = int(OCEAN_TOP[2] + (OCEAN_BOTTOM[2] - OCEAN_TOP[2]) * t)
        for xx in range(w):
            px[xx, yy] = (r, g, b)
    over = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    for cx, cy, rx, ry in [
        (0.16, 0.42, 0.13, 0.16),
        (0.50, 0.62, 0.10, 0.12),
        (0.74, 0.66, 0.09, 0.10),
        (0.38, 0.30, 0.08, 0.09),
    ]:
        od.ellipse(
            [(cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h],
            fill=OCEAN_DEEP + (38,),
        )
    img = Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")
    return img


# ---------------------------------------------------------------- continents
# One polygon per landmass, traced clockwise from general knowledge.

AMERICAS = [
    (-168, 65.8), (-161, 58.5), (-158, 58.0), (-153, 57.0), (-147, 60.5),
    (-140, 59.8), (-135, 57.0), (-131, 54.5), (-128, 50.5), (-125, 48.5),
    (-124, 42.0), (-124, 38.0), (-121, 34.5), (-117, 32.5), (-114, 29.0),
    (-111, 25.5), (-109, 23.0), (-105, 20.0), (-102, 17.5), (-97, 16.0),
    (-94, 18.5), (-91, 18.8), (-90, 21.5), (-87, 21.3), (-88, 16.0),
    (-86, 13.0), (-83, 9.5), (-80, 8.5), (-77, 7.0), (-77, 4.0),
    (-80, 0.0), (-81, -3.0), (-80, -6.0), (-77, -12.0), (-72, -18.0),
    (-70, -23.0), (-70, -30.0), (-72, -37.0), (-73, -44.0), (-74, -50.0),
    (-70, -54.0), (-68, -55.0), (-65, -52.0), (-65, -47.0), (-62, -41.0),
    (-58, -38.0), (-57, -34.0), (-52, -32.0), (-48, -28.0), (-41, -23.0),
    (-39, -17.0), (-35, -9.0), (-35, -6.0), (-40, -3.0), (-44, -2.0),
    (-50, 0.0), (-53, 4.0), (-55, 6.0), (-58, 8.0), (-61, 9.0),
    (-64, 10.0), (-68, 11.0), (-72, 12.0), (-75, 10.0), (-77, 8.0),
    (-79, 9.0), (-80, 9.5), (-83, 9.5), (-86, 12.0), (-88, 14.0),
    (-91, 14.0), (-92, 15.0), (-94, 16.0), (-97, 16.0), (-97, 19.0),
    (-97, 22.0), (-97, 26.0), (-94, 29.0), (-90, 29.0), (-85, 30.0),
    (-83, 30.0), (-82, 28.0), (-81, 26.0), (-80, 25.5), (-80, 27.0),
    (-81, 30.0), (-79, 33.0), (-76, 35.0), (-75, 38.0), (-74, 40.0),
    (-70, 42.0), (-68, 44.0), (-65, 44.0), (-60, 46.0), (-59, 48.0),
    (-55, 47.0), (-53, 48.0), (-60, 52.0), (-62, 55.0), (-65, 58.0),
    (-68, 58.0), (-77, 55.0), (-82, 55.0), (-87, 57.0), (-90, 57.0),
    (-93, 60.0), (-95, 62.0), (-92, 65.0), (-90, 66.0), (-87, 66.0),
    (-85, 68.0), (-82, 68.0), (-75, 68.0), (-70, 68.0), (-65, 66.0),
    (-68, 66.0), (-75, 68.0), (-85, 68.0), (-95, 68.0), (-110, 68.0),
    (-125, 70.0), (-135, 69.0), (-145, 70.0), (-155, 71.0), (-162, 71.0),
]

GREENLAND = [
    (-45, 60.0), (-40, 63.0), (-32, 68.0), (-22, 70.0), (-20, 74.0),
    (-25, 77.0), (-32, 80.0), (-45, 81.0), (-55, 80.0), (-60, 76.0),
    (-58, 72.0), (-55, 68.0), (-52, 64.0), (-50, 60.0),
]

EURASIA = [
    (-5.5, 36.0), (-9.0, 37.0), (-9.0, 39.0), (-9.0, 43.0), (-2.0, 43.5),
    (-1.0, 46.0), (-2.0, 48.0), (-4.0, 48.5), (-1.0, 49.5), (1.0, 51.0),
    (3.0, 52.0), (5.0, 53.5), (7.0, 54.0), (8.0, 57.0), (10.0, 57.5),
    (11.0, 56.0), (13.0, 55.0), (16.0, 56.0), (18.0, 58.0), (21.0, 59.0),
    (24.0, 59.5), (28.0, 60.0), (30.0, 62.0), (27.0, 66.0), (24.0, 68.0),
    (20.0, 70.0), (26.0, 71.0), (31.0, 70.0), (35.0, 68.0), (40.0, 67.0),
    (45.0, 68.0), (50.0, 68.0), (55.0, 68.0), (60.0, 69.0), (65.0, 69.0),
    (68.0, 70.0), (73.0, 71.0), (75.0, 72.0), (80.0, 73.0), (85.0, 73.0),
    (90.0, 74.0), (95.0, 76.0), (100.0, 76.0), (105.0, 77.0), (110.0, 74.0),
    (115.0, 73.0), (120.0, 73.0), (125.0, 72.0), (130.0, 71.0), (135.0, 71.0),
    (140.0, 72.0), (145.0, 72.0), (150.0, 70.0), (155.0, 69.0), (158.0, 66.0),
    (162.0, 62.0), (160.0, 58.0), (158.0, 54.0), (156.0, 51.0), (150.0, 59.0),
    (142.0, 55.0), (141.0, 50.0), (140.0, 46.0), (138.0, 42.0), (135.0, 43.0),
    (132.0, 43.0), (130.0, 42.0), (127.0, 40.0), (126.0, 38.0), (124.0, 36.0),
    (122.0, 38.0), (120.0, 35.0), (122.0, 32.0), (121.0, 28.0), (118.0, 25.0),
    (114.0, 22.0), (110.0, 21.0), (108.0, 18.0), (109.0, 15.0), (109.0, 12.0),
    (106.0, 10.0), (105.0, 9.0), (103.0, 8.5), (102.0, 6.0), (100.0, 5.0),
    (101.0, 3.0), (104.0, 1.5), (103.0, 2.5), (100.0, 6.0), (99.0, 9.0),
    (98.0, 12.0), (97.0, 15.0), (94.0, 16.0), (92.0, 19.0), (91.0, 22.0),
    (89.0, 22.0), (88.0, 21.0), (86.0, 19.0), (84.0, 17.0), (82.0, 15.0),
    (80.0, 13.0), (80.0, 10.0), (77.0, 8.0), (76.0, 10.0), (73.0, 15.0),
    (72.0, 19.0), (70.0, 22.0), (68.0, 23.0), (66.0, 25.0), (62.0, 25.0),
    (58.0, 26.0), (56.0, 27.0), (54.0, 28.0), (52.0, 26.0), (50.0, 27.0),
    (50.0, 29.0), (48.0, 30.0), (48.0, 27.0), (50.0, 25.0), (51.0, 26.0),
    (54.0, 26.0), (57.0, 27.0), (59.0, 23.0), (58.0, 21.0), (55.0, 17.0),
    (52.0, 16.0), (48.0, 14.0), (45.0, 13.0), (43.0, 12.0), (43.0, 15.0),
    (41.0, 18.0), (39.0, 21.0), (37.0, 24.0), (35.0, 28.0), (34.5, 28.0),
    (35.0, 29.0), (36.0, 33.0), (35.0, 36.0), (33.0, 36.0), (30.0, 36.0),
    (28.0, 37.0), (27.0, 37.0), (26.0, 36.0), (23.0, 36.0), (22.0, 37.0),
    (21.0, 38.0), (20.0, 39.0), (19.0, 41.0), (18.0, 40.0), (16.0, 38.5),
    (15.8, 40.0), (14.0, 42.0), (12.0, 44.0), (12.0, 45.0), (10.0, 44.0),
    (8.0, 44.0), (6.0, 43.0), (3.0, 43.0), (2.0, 41.5), (0.0, 39.0),
    (-0.5, 38.0), (-2.0, 36.8),
]

AFRICA = [
    (-6.0, 35.0), (-9.0, 32.0), (-10.0, 29.0), (-15.0, 27.0), (-17.0, 21.0),
    (-17.0, 15.0), (-16.0, 12.0), (-13.0, 9.0), (-8.0, 5.0), (-4.0, 5.0),
    (0.0, 6.0), (2.0, 6.0), (6.0, 4.0), (9.0, 4.0), (9.0, 2.0),
    (12.0, 0.0), (13.0, -2.0), (12.0, -6.0), (13.0, -10.0), (13.0, -14.0),
    (12.0, -18.0), (14.0, -22.0), (16.0, -28.0), (18.0, -32.0), (20.0, -35.0),
    (26.0, -34.0), (28.0, -33.0), (32.0, -29.0), (35.0, -24.0), (40.0, -16.0),
    (40.0, -11.0), (42.0, -5.0), (44.0, -2.0), (46.0, 0.0), (51.0, 2.0),
    (51.0, 10.0), (48.0, 11.0), (44.0, 11.0), (43.0, 12.0), (40.0, 15.0),
    (38.0, 18.0), (37.0, 21.0), (36.0, 24.0), (34.0, 27.0), (33.0, 28.0),
    (32.0, 31.0), (31.0, 31.0), (30.0, 31.0), (25.0, 32.0), (20.0, 32.0),
    (15.0, 32.0), (11.0, 33.0), (10.0, 34.0), (8.0, 35.0), (10.0, 37.0),
    (8.0, 36.0), (5.0, 36.0), (0.0, 35.0), (-2.0, 35.0),
]

AUSTRALIA = [
    (114.0, -22.0), (114.0, -30.0), (115.0, -34.0), (118.0, -35.0),
    (124.0, -33.0), (129.0, -32.0), (132.0, -32.0), (135.0, -35.0),
    (138.0, -35.0), (140.0, -38.0), (145.0, -38.0), (150.0, -37.0),
    (153.0, -32.0), (153.0, -27.0), (150.0, -23.0), (146.0, -19.0),
    (142.0, -15.0), (142.0, -11.0), (137.0, -12.0), (135.0, -15.0),
    (132.0, -12.0), (130.0, -13.0), (126.0, -14.0), (122.0, -17.0),
    (118.0, -20.0), (114.0, -22.0),
]

TASMANIA = [
    (145.0, -41.0), (148.0, -41.0), (148.0, -43.0), (146.0, -43.5),
    (145.0, -42.0),
]

UK = [
    (-5.0, 50.0), (-3.0, 53.0), (-5.0, 55.0), (-3.0, 57.0), (-2.0, 58.0),
    (0.0, 53.0), (1.0, 51.0),
]

IRELAND = [
    (-10.0, 52.0), (-8.0, 55.0), (-6.0, 55.0), (-6.0, 52.0),
]

ICELAND = [
    (-22.0, 64.0), (-18.0, 63.0), (-14.0, 64.0), (-15.0, 66.0),
    (-20.0, 66.0), (-24.0, 65.0),
]

MADAGASCAR = [
    (44.0, -16.0), (47.0, -15.0), (50.0, -16.0), (49.0, -20.0),
    (47.0, -24.0), (45.0, -25.0), (44.0, -21.0), (43.0, -17.0),
]

SUMATRA = [
    (95.0, 5.0), (98.0, 3.0), (101.0, 0.0), (104.0, -3.0), (106.0, -6.0),
    (104.0, -5.0), (101.0, -2.0), (98.0, 1.0), (95.0, 4.0),
]

BORNEO = [
    (109.0, 1.0), (111.0, 2.0), (113.0, 4.0), (116.0, 6.0), (118.0, 2.0),
    (117.0, -2.0), (115.0, -4.0), (111.0, -3.0), (109.0, -1.0),
]

JAVA = [
    (105.0, -6.0), (110.0, -7.0), (114.0, -8.0), (112.0, -8.0),
    (108.0, -7.0),
]

NEW_GUINEA = [
    (131.0, -1.0), (136.0, -2.0), (141.0, -3.0), (146.0, -6.0),
    (150.0, -9.0), (147.0, -9.0), (142.0, -8.0), (137.0, -6.0),
    (132.0, -4.0),
]

PHILIPPINES = [
    (120.0, 18.0), (122.0, 17.0), (122.0, 14.0), (121.0, 11.0),
    (120.0, 13.0), (119.0, 16.0),
]

HONSHU = [
    (130.0, 31.0), (132.0, 33.0), (135.0, 34.0), (137.0, 35.0),
    (139.0, 35.0), (140.0, 38.0), (141.0, 41.0), (140.0, 42.0),
    (138.0, 39.0), (136.0, 37.0), (133.0, 36.0), (131.0, 34.0),
]

HOKKAIDO = [
    (140.0, 42.0), (143.0, 42.0), (145.0, 44.0), (143.0, 45.0),
    (141.0, 45.0), (140.0, 44.0),
]

KYUSHU = [
    (130.0, 31.0), (131.0, 33.0), (130.0, 34.0), (129.0, 33.0),
]

TAIWAN_ISLE = [
    (120.0, 22.0), (121.0, 25.0), (121.0, 23.0),
]

SRI_LANKA = [
    (80.0, 6.0), (81.0, 8.0), (80.0, 9.0),
]

NZ_NORTH = [
    (174.0, -37.0), (177.0, -38.0), (178.0, -40.0), (175.0, -41.0),
    (174.0, -39.0),
]

NZ_SOUTH = [
    (168.0, -44.0), (170.0, -43.0), (173.0, -42.0), (172.0, -41.0),
    (168.0, -46.0),
]

LAND_POLYGONS = [
    AMERICAS, GREENLAND, EURASIA, AFRICA, AUSTRALIA, TASMANIA, UK, IRELAND,
    ICELAND, MADAGASCAR, SUMATRA, BORNEO, JAVA, NEW_GUINEA, PHILIPPINES,
    HONSHU, HOKKAIDO, KYUSHU, TAIWAN_ISLE, SRI_LANKA, NZ_NORTH, NZ_SOUTH,
]

# Inland seas drawn back in ocean colour so the Black Sea and Caspian read.
BLACK_SEA = [
    (28.0, 45.0), (33.0, 46.0), (38.0, 47.0), (41.0, 46.0), (41.0, 43.0),
    (38.0, 41.0), (33.0, 41.0), (28.0, 42.0),
]

CASPIAN_SEA = [
    (50.0, 47.0), (53.0, 46.0), (54.0, 44.0), (53.0, 41.0), (51.0, 39.0),
    (49.0, 37.0), (48.0, 39.0), (47.0, 42.0), (47.0, 45.0), (49.0, 47.0),
]

GREAT_LAKES = [
    (-88.0, 48.0), (-84.0, 46.5), (-82.0, 43.0), (-79.0, 43.5),
    (-79.0, 42.0), (-83.0, 41.5), (-87.0, 42.0), (-88.0, 44.0),
]

# ------------------------------------------------------- faint country borders
# Simplified polylines, densest where the pins cluster (Europe / Middle East).
BORDERS = [
    # Iberia / western Europe
    [(-8.9, 42.0), (-7.0, 41.5), (-7.0, 39.0), (-7.2, 37.2)],
    [(-1.8, 43.4), (0.5, 42.6), (3.2, 42.4)],
    [(3.0, 50.8), (5.0, 49.9)],
    [(6.1, 49.4), (7.6, 48.6), (8.2, 47.6)],
    [(7.0, 44.1), (6.8, 45.8)],
    # Central / eastern Europe
    [(14.2, 52.0), (14.2, 53.9), (15.0, 54.2)],
    [(12.1, 50.4), (14.5, 50.8)],
    [(10.5, 46.5), (12.5, 46.5), (14.0, 46.4)],
    [(22.0, 51.0), (23.8, 51.5), (24.0, 49.5)],
    [(28.5, 48.5), (29.5, 46.0), (28.5, 45.4)],
    [(30.0, 51.0), (35.0, 50.0), (38.0, 48.0), (39.0, 47.0)],
    [(26.0, 40.0), (26.2, 38.5)],
    # Caucasus / Middle East
    [(44.5, 39.0), (44.0, 37.0)],
    [(42.5, 37.3), (44.0, 37.0)],
    [(48.0, 30.0), (47.0, 33.0), (45.5, 35.5), (44.5, 37.5)],
    [(42.5, 37.0), (41.0, 34.0), (38.8, 32.3)],
    [(35.6, 33.3), (35.6, 31.0), (35.0, 29.5)],
    [(39.0, 32.0), (37.0, 31.0), (35.0, 29.5)],
    [(43.0, 17.0), (48.0, 16.0), (52.0, 16.5)],
    [(52.0, 24.0), (55.0, 22.5), (56.5, 22.0)],
    [(25.0, 31.5), (25.0, 22.0)],
    [(32.0, 22.0), (36.0, 22.0)],
    # Asia
    [(70.0, 35.0), (72.0, 32.0), (74.5, 32.5), (75.0, 30.0), (70.0, 24.0),
     (68.0, 23.5)],
    [(80.0, 30.0), (85.0, 28.0), (88.0, 27.5), (92.0, 28.0), (97.0, 28.5)],
    [(90.0, 50.0), (100.0, 50.0), (110.0, 49.5), (118.0, 49.5)],
    [(100.0, 52.0), (110.0, 50.0), (120.0, 53.0)],
    [(98.0, 16.0), (100.0, 13.0), (101.0, 10.0)],
    # Americas
    [(-125.0, 49.0), (-110.0, 49.0), (-95.0, 49.0), (-85.0, 46.0),
     (-75.0, 45.0), (-67.0, 45.0)],
    [(-117.0, 32.5), (-110.0, 31.3), (-105.0, 30.0), (-100.0, 26.0),
     (-97.0, 26.0)],
    [(-57.0, -25.0), (-54.0, -30.0), (-58.0, -35.0)],
    [(-70.0, -4.0), (-70.0, -9.0), (-60.0, -10.0)],
]

OCEAN_LABELS = [
    ("PACIFIC OCEAN", -135.0, 2.0),
    ("ATLANTIC OCEAN", -30.0, -30.0),
    ("INDIAN OCEAN", 78.0, -32.0),
    ("SOUTHERN OCEAN", 60.0, -53.0),
    ("ARCTIC OCEAN", -120.0, 72.0),
]

# ---------------------------------------------------------------- pins
# Story pins 1-13, geographically correct, coloured by country flag.
# bands: flag colours top-to-bottom as horizontal bands on the pin disc.
# cross: Georgia — white disc with a red cross. label_dx/dy: label offset in
# px from the pin centre; side: which side the label sits on.
PINS = [
    {"n": 1, "label": "Kyiv", "lat": 50.45, "lon": 30.52,
     "bands": ["#0057B7", "#FFD700"], "side": "l", "dx": -8, "dy": -7},
    {"n": 2, "label": "Taipei", "lat": 25.03, "lon": 121.56,
     "bands": ["#FE0000", "#000095"], "side": "r", "dx": 8, "dy": -12},
    {"n": 3, "label": "Jerusalem", "lat": 31.77, "lon": 35.21,
     "bands": ["#FFFFFF", "#0038B8"], "side": "l", "dx": -8, "dy": 9},
    {"n": 4, "label": "Melbourne", "lat": -37.81, "lon": 144.96,
     "bands": ["#00247D"], "side": "l", "dx": -8, "dy": 2},
    {"n": 5, "label": "Riyadh", "lat": 24.71, "lon": 46.68,
     "bands": ["#006C35"], "side": "l", "dx": -8, "dy": 14},
    {"n": 6, "label": "Asadabad", "lat": 34.87, "lon": 71.15,
     "bands": ["#000000", "#D32011", "#007A36"], "side": "r", "dx": 8, "dy": -11},
    {"n": 7, "label": "Moe Bye", "lat": 19.77, "lon": 97.08,
     "bands": ["#FEC42D", "#34B233", "#EA2839"], "side": "r", "dx": 8, "dy": 12},
    {"n": 8, "label": "Falklands", "lat": -51.70, "lon": -57.85,
     "bands": ["#00247D", "#FFFFFF", "#CF142B"], "side": "r", "dx": 8, "dy": 7},
    {"n": 9, "label": "Montevideo", "lat": -34.90, "lon": -56.16,
     "bands": ["#FFFFFF", "#0038A8"], "side": "l", "dx": -8, "dy": -9},
    {"n": 10, "label": "Tbilisi", "lat": 41.72, "lon": 44.79,
     "bands": ["#FFFFFF"], "cross": True, "side": "r", "dx": 8, "dy": -16},
    {"n": 11, "label": "Algiers", "lat": 36.75, "lon": 3.06,
     "bands": ["#006233", "#FFFFFF"], "side": "l", "dx": -8, "dy": -2},
    {"n": 12, "label": "Los Angeles", "lat": 34.05, "lon": -118.24,
     "bands": ["#B22234", "#FFFFFF"], "side": "r", "dx": 8, "dy": 12},
    {"n": 13, "label": "Lusail", "lat": 25.42, "lon": 51.51,
     "bands": ["#8A1538", "#FFFFFF"], "side": "r", "dx": 8, "dy": -2},
]


def _flag_disc(size, bands, cross=False):
    """Small round flag disc: horizontal bands clipped to a circle."""
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    n = len(bands)
    for i, colour in enumerate(bands):
        d.rectangle([0, i * size / n, size, (i + 1) * size / n],
                    fill=colour)
    if cross:
        d.rectangle([size * 0.44, 0, size * 0.56, size], fill="#FF0000")
        d.rectangle([0, size * 0.44, size, size * 0.56], fill="#FF0000")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
    return tile, mask


def _halo_text(draw, xy, text, font, fill, halo=(255, 255, 255)):
    x, y = xy
    for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        draw.text((x + ox, y + oy), text, font=font, fill=halo)
    draw.text((x, y), text, font=font, fill=fill)


def draw_world_map(base, box, pins=None, label_font=None, pin_font=None,
                   ocean_font=None):
    """Draw the detailed world map into box (x0, y0, x1, y1) on image base."""
    if pins is None:
        pins = PINS
    label_font = label_font or _load_font(11, bold=True)
    pin_font = pin_font or _load_font(10, bold=True)
    ocean_font = ocean_font or _load_font(10, bold=True)

    ocean = _ocean_base(box)
    base.paste(ocean, (box[0], box[1]))
    draw = ImageDraw.Draw(base)

    # Light graticule, every 30 degrees, over the ocean.
    for lon in range(-150, 181, 30):
        x0, y0 = _project(lon, LAT_TOP, box)
        x1, y1 = _project(lon, LAT_BOTTOM, box)
        draw.line([(x0, y0), (x1, y1)], fill=GRATICULE_COLOUR, width=1)
    for lat in (-60, -30, 0, 30, 60):
        x0, y0 = _project(-180, lat, box)
        x1, y1 = _project(180, lat, box)
        draw.line([(x0, y0), (x1, y1)], fill=GRATICULE_COLOUR, width=1)

    # Land with recognisable coastlines.
    for poly in LAND_POLYGONS:
        pts = _poly(poly, box)
        draw.polygon(pts, fill=LAND_FILL)
        draw.line(pts + [pts[0]], fill=LAND_EDGE, width=1)

    # Inland seas read as water again.
    for sea in (BLACK_SEA, CASPIAN_SEA, GREAT_LAKES):
        pts = _poly(sea, box)
        draw.polygon(pts, fill=OCEAN_BOTTOM)
        draw.line(pts + [pts[0]], fill=LAND_EDGE, width=1)

    # Faint country borders.
    for border in BORDERS:
        pts = _poly(border, box)
        draw.line(pts, fill=BORDER_COLOUR, width=1)

    # Ocean names, small and unobtrusive.
    for name, lon, lat in OCEAN_LABELS:
        x, y = _project(lon, lat, box)
        w = draw.textlength(name, font=ocean_font)
        draw.text((x - w / 2, y - 6), name, font=ocean_font,
                  fill=OCEAN_LABEL_COLOUR)

    # Pins with flag discs, numbers and hand-placed labels.
    for pin in pins:
        cx, cy = _project(pin["lon"], pin["lat"], box)
        r = 8
        disc, mask = _flag_disc(2 * r, pin["bands"],
                                cross=pin.get("cross", False))
        base.paste(disc, (int(cx - r), int(cy - r)), mask)
        draw = ImageDraw.Draw(base)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                     outline=(20, 20, 20), width=1)
        num = str(pin["n"])
        nw = draw.textlength(num, font=pin_font)
        nh = 10
        # White halo behind the number so it reads on any flag band.
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            draw.text((cx - nw / 2 + ox, cy - nh / 2 + oy), num,
                      font=pin_font, fill=(255, 255, 255))
        draw.text((cx - nw / 2, cy - nh / 2), num, font=pin_font,
                  fill=(10, 10, 10))
        text = "%d %s" % (pin["n"], pin["label"])
        tw = draw.textlength(text, font=label_font)
        dx = pin.get("dx", 8)
        dy = pin.get("dy", 0)
        if pin.get("side", "r") == "l":
            lx = cx + dx - tw
        else:
            lx = cx + dx
        ly = cy + dy - 6
        # Thin leader when the label sits away from its pin.
        if abs(dx) > 9 or abs(dy) > 9:
            ex = cx + (r if dx > 0 else -r)
            draw.line([(ex, cy), (lx + (tw if dx < 0 else 0), ly + 6)],
                      fill=(90, 90, 90), width=1)
        _halo_text(draw, (lx, ly), text, label_font, INK)
    return base
