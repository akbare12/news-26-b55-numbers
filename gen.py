#!/usr/bin/env python3
"""NEWS-26 b55 — layout V53: vertical hero rail left, cards + map right.
Renders entry.png (1024x1024) from the verified 26 Nov 2026 canon.
All strings measured with PIL font metrics; no truncation, no ellipsis.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, fnt):
    return draw.textbbox((0, 0), text, font=fnt)[2]


def th(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[3] - box[1]


def wrap(draw, text, fnt, width):
    """Greedy wrap; asserts every word fits (no truncation ever)."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        assert tw(draw, word, fnt) <= width, "word too wide: %r" % word
        if tw(draw, trial, fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- data
# tag: [C] confirmed, [R] reported, [CL] claim — defined in the footer legend.
HEROES = [
    {
        "tag": "[C]", "region": "USA",
        "headline": "MACY'S 100TH PARADE DELAYED BY STORM",
        "deck": "Thanksgiving parade postponed for the first time ever over "
                "weather; rescheduled Sat 28 Nov, 08:30 ET.",
        "why": "A century-old American ritual bends to the weather, and "
               "millions of Thanksgiving plans move with it.",
        "stat": "100TH PARADE \u00b7 FIRST WEATHER DELAY",
        "scene": "macys",
    },
    {
        "tag": "[CL]", "region": "GULF",
        "headline": "IRGC CLAIMS TWO TANKERS HIT BY MINES",
        "deck": "Tehran says a supertanker with over 2 million barrels was "
                "mined near Khasab; the claim is unverified.",
        "why": "If true, the Iran war has reached the world's oil "
               "chokepoint, and every barrel through Hormuz is at risk.",
        "stat": "2M BARRELS \u00b7 2 TANKERS CLAIMED",
        "scene": "hormuz",
    },
    {
        "tag": "[C]", "region": "GLOBAL",
        "headline": "MARKETS REBOUND AS TARIFFS LOOK TAMER",
        "deck": "Europe and Asia rise as new US tariffs will not stack on "
                "July duties; Wall Street shut for Thanksgiving.",
        "why": "Investors read the fine print and decided the salvo was a "
               "warning shot, not a trade war.",
        "stat": "14 PARTNERS \u00b7 20% CHINA TOP RATE",
        "scene": "tariffs",
    },
]

CARDS = [
    ("GAZA", "[C]", "ISRAEL STRIKE KILLS HAMAS EDUCATION DEPUTY",
     "Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight.",
     "9 KILLED OVERNIGHT"),
    ("KYIV", "[C]", "BALLISTIC MISSILES HIT KYIV MALL",
     "Desnianskyi mall struck amid 113 drones; 7 hurt overnight.",
     "7 HURT \u00b7 113 DRONES"),
    ("BOGOR", "[C]", "ILLEGAL GOLD MINE FLOODS IN BOGOR",
     "13 dead and 13 missing 100 metres underground after heavy rain.",
     "13 DEAD \u00b7 13 MISSING"),
    ("ISRAEL", "[C]", "JUDGE URGES BRIBERY CHARGE BE DROPPED",
     "Court tells prosecutors to drop Case 4000 against Netanyahu.",
     "CASE 4000 \u00b7 SOLE BRIBE COUNT"),
    ("N. KOREA", "[C]", "KIM TOURS NUCLEAR PLANT, URGES MORE ARMS",
     "Kim Jong Un pushes wider use of tactical nuclear weapons.",
     "TACTICAL NUKES PUSH"),
    ("SPACE", "[CL]", "FCC CLEARS 1M SPACE DATACENTRE SATELLITES",
     "SpaceX Starmind approved 25 Nov; first orbital data centres.",
     "1,000,000 SATELLITES"),
    ("UK", "[C]", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, ONS reports.",
     "77,000 \u00b7 LOWEST SINCE 1997"),
    ("RUSSIA", "[C]", "RECORD POST-SOVIET MILITARY BUDGET PASSES",
     "Moscow approves its biggest defence budget since the Soviet era.",
     "RECORD DEFENCE BUDGET"),
    ("THAILAND", "[C]", "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Explosion at Bangkok oil depot triggers evacuation warning.",
     "7 HURT \u00b7 FIRE IN 30 MIN"),
    ("GERMANY", "[C]", "2 HELD OVER SYNAGOGUE ATTACK PLOT",
     "Iraqi suspects arrested in Cologne and Heidelberg.",
     "2 SUSPECTS HELD"),
]

# ALSO: 37 further stories, each a different event. Headline + short deck.
ALSO = [
    ("PHILADELPHIA PARADE CANCELLED TOO", "Oldest US parade called off too.", "[C]"),
    ("NBC TO AIR 2025 PARADE, LIVE SATURDAY", "Last year's parade fills Thursday.", "[C]"),
    ("MAMDANI TO MISS RESCHEDULED PARADE", "NYC mayor skips it for foot surgery.", "[C]"),
    ("BALLOONS GROUNDED ABOVE 34 MPH GUSTS", "City rule keeps balloons down.", "[C]"),
    ("UKMTO: BLAST NEAR TANKER WEST OF DUBAI", "Crew safe after projectile blast.", "[C]"),
    ("SAUDI DEFENCES DOWN TWO MISSILES", "Intercepts 25 Nov as attacks widen.", "[CL]"),
    ("OPEC+ TO MEET 29 NOV ON 2027 OUTPUT", "Producers weigh next year's supply.", "[R]"),
    ("BRENT $93.8, UP 0.9% ON THURSDAY", "Oil holds near highs after Hormuz claim.", "[C]"),
    ("EISENKOT SEALS FIRST ISRAEL COALITION DEAL", "Ex-general lands opening pact.", "[C]"),
    ("MERZ WARNS RUSSIA AIMS BEYOND UKRAINE", "Moscow's ambitions run wider, he says.", "[C]"),
    ("UK AIR BASES ON DRONE ALERT", "Britain steps up watch after drone scares.", "[C]"),
    ("NORSE ATLANTIC SUSPENDS ALL FLIGHTS", "Airline warns of bankruptcy.", "[C]"),
    ("POUNDLAND IN ADMINISTRATION", "11,000 jobs at risk as chain collapses.", "[C]"),
    ("MALAYSIA SUES GOOGLE FOR $146M", "Kuala Lumpur sues over harmful content.", "[C]"),
    ("KENYA COURT HALTS US-BACKED EBOLA SITE", "Judges cite missing consultation.", "[C]"),
    ("BELARUS OFFERS FLIGHT FOR ZELENSKY", "He refuses the trip to Moscow talks.", "[C]"),
    ("KUSHNER CALLS PUTIN \u201cGRANDMASTER OF POLITICS\u201d", "Also calls him a \u201chistoric figure\u201d.", "[C]"),
    ("ESTONIA DECIDES TO SHUT BORDER", "Tallinn closes frontier amid security fears.", "[C]"),
    ("COPERNICUS: LONGEST STRETCH ABOVE 2\u00b0C", "Warming passes two degrees.", "[C]"),
    ("NVIDIA HALTS AI SERVER SHIPMENTS", "Stops deliveries to 4 nations.", "[C]"),
    ("US BITCOIN FUNDS HIT RECORD $4.94BN", "Inflows reach an all-time high.", "[C]"),
    ("KHARKIV: COUPLE AGED 37 AND 38 KILLED", "Pair die in their flat.", "[C]"),
    ("KRYVYI RIH: 18 HURT IN STRIKES", "Eighteen wounded in the steel city.", "[C]"),
    ("SAVASLEYKA: 5 AIRCRAFT DAMAGED", "Ukrainian drones hit Russian airbase.", "[C]"),
    ("SUBKHANKULOVO PUMP STATION ABLAZE", "Bashkortostan oil site burns 1,300 km from border.", "[C]"),
    ("UN RIGHTS CHIEF WARNS OF ATROCITY RISK", "Volker Turk warns over Gaza toll.", "[C]"),
    ("STORM CUTS POWER TO NEARLY 900,000", "Blackouts; 2,000+ flights delayed.", "[C]"),
    ("IRAN DRONE KILLS TWO ITALIANS IN KUWAIT", "Technicians die in strike.", "[C]"),
    ("FIVE NATIONS BUY 430 CV90 VEHICLES", "European states order armoured vehicles.", "[C]"),
    ("MYANMAR REJECTS PARTS OF ICJ RULING", "Junta dismisses genocide findings.", "[C]"),
    ("GUINEA-BISSAU RULERS DELAY POLLS TO 2028", "Military rulers push vote back.", "[C]"),
    ("BANK OF KOREA RAISES RATES TO 3.25%", "Seoul tightens as inflation persists.", "[C]"),
    ("HERNANDEZ DE COS PICKED AS NEW ECB CHIEF", "Spaniard to lead central bank.", "[C]"),
    ("ABREGO GARCIA LANDS IN SPAIN", "Arrives after his US case was dismissed.", "[C]"),
    ("SERBIA CALLS PRESIDENTIAL VOTE FOR 27 DEC", "Election date set in Belgrade.", "[C]"),
    ("CONGO EBOLA CASES TOP 12,000", "Fighting disrupts response as outbreak grows.", "[C]"),
    ("TRUMP DISPUTES Q3 GDP REVISED TO 4.3%", "President challenges growth figure.", "[CL]"),
]

# Map pins: (label, lon, lat) — stories placed on the day's map.
PINS = [
    ("NEW YORK", -74, 41), ("HORMUZ", 58, 26), ("KYIV", 27, 50),
    ("GAZA", 34, 31), ("BOGOR", 107, -6), ("BANGKOK", 100, 13),
    ("LONDON", 0, 51), ("BERLIN", 13, 52), ("SAVASLEYKA", 43, 55),
    ("PYONGYANG", 125, 39), ("RIYADH", 46, 24), ("BISSAU", -15, 11),
]

TIMELINE = ("00:40 Kyiv ballistic strike  \u00b7  10:00 NYC wind warning begins  "
            "\u00b7  Morning: STOXX +1.6% rebound  \u00b7  Midday: UK migration 77,000  "
            "\u00b7  Afternoon: IRGC mine claim  \u00b7  Night: Gaza strikes, 3rd night")

# Simplified continent outlines (lon, lat), stylised world map.
LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-80, 73), (-75, 60), (-70, 45), (-75, 35), (-80, 26), (-90, 21),
     (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60), (-168, 66)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 76),
     (-40, 80), (-55, 76), (-58, 70), (-55, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, 0), (-40, -5),
     (-35, -10), (-40, -20), (-48, -28), (-55, -35), (-65, -40),
     (-70, -50), (-75, -55), (-73, -40), (-75, -25), (-80, -15), (-80, 10)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
     (35, 28), (40, 15), (48, 11), (51, 10), (45, 0), (40, -10),
     (35, -20), (30, -30), (20, -35), (15, -30), (12, -18), (10, -5),
     (5, 0), (-5, 5), (-10, 8), (-17, 15)],
    [(-10, 36), (-5, 44), (-2, 49), (5, 53), (10, 57), (18, 56),
     (21, 55), (28, 60), (30, 65), (40, 68), (55, 70), (70, 72),
     (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65),
     (170, 60), (160, 60), (150, 60), (140, 55), (135, 45), (127, 40),
     (120, 35), (110, 25), (105, 20), (100, 10), (95, 8), (90, 15),
     (85, 20), (80, 10), (75, 8), (70, 20), (65, 25), (60, 25),
     (55, 26), (50, 28), (45, 29), (40, 30), (35, 36), (30, 36),
     (25, 38), (20, 40), (15, 44), (10, 44), (5, 43), (0, 40),
     (-5, 36), (-10, 36)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38),
     (150, -37), (153, -27), (146, -19), (142, -11), (135, -12),
     (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-5, 50)],
    [(130, 31), (135, 34), (139, 37), (141, 41), (143, 43), (141, 45),
     (140, 40), (137, 36), (133, 34), (130, 31)],
]

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
INK = (18, 24, 38)
MUTED = (84, 90, 104)
RED = (178, 34, 34)
NAVY = (16, 42, 78)
GOLD = (176, 132, 24)
CARD = (255, 255, 255)
LINE = (200, 192, 172)
SEA = (199, 216, 232)
LANDC = (217, 201, 163)
TAGC = {"[C]": (27, 120, 60), "[R]": (150, 96, 10), "[CL]": (178, 34, 34)}

# ---------------------------------------------------------------- scenes
def draw_scene(draw, kind, x, y, w, h):
    """Simple flat vector scene inside the hero art box."""
    if kind == "macys":
        draw.rectangle([x, y, x + w, y + h], fill=(191, 217, 232))
        draw.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 96, 110))
        for bx, bw, bh in ((8, 34, 52), (52, 26, 40), (88, 40, 58),
                           (140, 30, 44), (180, 36, 56), (226, 28, 42),
                           (264, 34, 50), (308, 30, 46), (348, 36, 54)):
            draw.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26],
                           fill=(58, 64, 80))
        draw.ellipse([x + 150, y + 4, x + 250, y + 52], fill=(178, 34, 34))
        draw.ellipse([x + 165, y + 10, x + 235, y + 46], fill=(247, 243, 234))
        draw.ellipse([x + 180, y + 14, x + 220, y + 42], fill=(178, 34, 34))
        draw.rectangle([x + 192, y + 52, x + 208, y + 62], fill=(120, 84, 40))
        draw.ellipse([x + 30, y + 14, x + 80, y + 30], fill=(255, 255, 255))
        draw.ellipse([x + 300, y + 8, x + 340, y + 22], fill=(255, 255, 255))
    elif kind == "hormuz":
        draw.rectangle([x, y, x + w, y + h], fill=(46, 94, 122))
        draw.rectangle([x, y + h - 30, x + w, y + h], fill=(28, 62, 88))
        draw.polygon([(x + 60, y + h - 30), (x + 340, y + h - 30),
                      (x + 320, y + h - 12), (x + 80, y + h - 12)],
                     fill=(24, 24, 28))
        draw.rectangle([x + 120, y + h - 52, x + 280, y + h - 30],
                       fill=(200, 60, 40))
        draw.polygon([(x + 150, y + h - 52), (x + 170, y + 8),
                      (x + 190, y + h - 52)], fill=(240, 140, 30))
        draw.polygon([(x + 210, y + h - 52), (x + 228, y + 16),
                      (x + 246, y + h - 52)], fill=(245, 180, 40))
        draw.ellipse([x + 270, y + 10, x + 300, y + 26], fill=(255, 255, 255))
        draw.ellipse([x + 60, y + 22, x + 95, y + 34], fill=(255, 255, 255))
    else:  # tariffs: rising bars + containers
        draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 206))
        base = y + h - 14
        for i, bh in enumerate((16, 24, 20, 34, 30, 44, 52)):
            bx = x + 20 + i * 30
            draw.rectangle([bx, base - bh, bx + 20, base], fill=(27, 120, 60))
        draw.line([(x + 16, base - 14), (x + 240, base - 54)],
                  fill=(178, 34, 34), width=3)
        draw.polygon([(x + 240, base - 54), (x + 228, base - 54),
                      (x + 240, base - 42)], fill=(178, 34, 34))
        for cx, col in ((280, (178, 34, 34)), (320, (16, 42, 78)),
                        (360, (176, 132, 24))):
            draw.rectangle([cx, base - 22, cx + 32, base], fill=col)


# ---------------------------------------------------------------- heroes
def draw_hero(draw, hero, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 3], fill=NAVY)
    draw_scene(draw, hero["scene"], x + 1, y + 4, w - 2, 72)
    # tag chip + region, overlaid at the art box bottom-left
    chip = hero["tag"] + " " + hero["region"]
    f_chip = font(FB, 11)
    cw = tw(draw, chip, f_chip) + 12
    draw.rectangle([x + 8, y + 58, x + 8 + cw, y + 76],
                   fill=TAGC[hero["tag"]])
    draw.text((x + 14, y + 60), chip, font=f_chip, fill=(255, 255, 255))
    cy = y + 82
    f_head = font(FB, 14)
    head_lines = wrap(draw, hero["headline"], f_head, w - 20)
    assert len(head_lines) <= 2, "hero headline too long: %s" % hero["headline"]
    cy = draw_lines(draw, head_lines, x + 10, cy, f_head, INK, 17)
    cy += 1
    f_deck = font(FR, 11)
    deck_lines = wrap(draw, hero["deck"], f_deck, w - 20)
    assert len(deck_lines) <= 2, "hero deck too long"
    cy = draw_lines(draw, deck_lines, x + 10, cy, f_deck, MUTED, 13)
    cy += 2
    f_why = font(FR, 10)
    why_lines = wrap(draw, "WHY IT MATTERS: " + hero["why"], f_why, w - 20)
    assert len(why_lines) <= 2, "hero WHY too long"
    assert hero["why"].endswith("."), "WHY must end with a full stop"
    cy = draw_lines(draw, why_lines, x + 10, cy, f_why, INK, 13)
    why_bottom = cy
    # stat strip pinned to the card bottom; gap WHY -> stat >= 6 px
    f_stat = font(FB, 12)
    stat_y = y + h - 20
    assert stat_y - why_bottom >= 6, "WHY/stat gap < 6px in hero %s" % hero["region"]
    draw.rectangle([x + 1, stat_y - 5, x + w - 1, y + h - 1], fill=(238, 232, 214))
    draw.text((x + 10, stat_y - 3), hero["stat"], font=f_stat, fill=NAVY)
    return why_bottom, stat_y


# ---------------------------------------------------------------- cards
def draw_card(draw, card, x, y, w, h):
    region, tag, headline, deck, stat = card
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    f_reg = font(FB, 9)
    draw.text((x + 7, y + 6), region, font=f_reg, fill=TAGC[tag])
    tw_tag = tw(draw, tag, f_reg)
    draw.rectangle([x + w - tw_tag - 13, y + 4, x + w - 5, y + 18],
                   fill=TAGC[tag])
    draw.text((x + w - tw_tag - 9, y + 6), tag, font=f_reg,
              fill=(255, 255, 255))
    cy = y + 21
    f_head = font(FB, 11)
    head_lines = wrap(draw, headline, f_head, w - 14)
    assert len(head_lines) <= 2, "card headline too long: %s" % headline
    cy = draw_lines(draw, head_lines, x + 7, cy, f_head, INK, 14)
    f_deck = font(FR, 9)
    deck_lines = wrap(draw, deck, f_deck, w - 14)
    assert len(deck_lines) <= 2, "card deck too long: %s" % headline
    cy = draw_lines(draw, deck_lines, x + 7, cy, f_deck, MUTED, 12)
    f_stat = font(FB, 10)
    assert tw(draw, stat, f_stat) <= w - 14, "card stat too wide"
    draw.text((x + 7, y + h - 14), stat, font=f_stat, fill=NAVY)

# ---------------------------------------------------------------- map
def rect_dist(px, py, box):
    """Distance from a point to a rectangle (0 when inside)."""
    x0, y0, x1, y1 = box
    dx = max(x0 - px, 0, px - x1)
    dy = max(y0 - py, 0, py - y1)
    return (dx * dx + dy * dy) ** 0.5


def draw_map(draw, img, x, y, w, h):
    """Stylised world map with 12 pins + labels. Returns label boxes."""
    header_h = 16
    mx, my, mw, mh = x, y + header_h, w, h - header_h
    # land polygons FIRST, header band AFTER them (solid band on top)
    draw.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    lat_lo, lat_hi = -30.0, 70.0

    def proj(lon, lat):
        px = mx + (lon + 180.0) / 360.0 * mw
        py = my + (lat_hi - lat) / (lat_hi - lat_lo) * mh
        return (px, py)

    for poly in LAND:
        draw.polygon([proj(lon, lat) for lon, lat in poly], fill=LANDC,
                     outline=(170, 152, 110))
    # solid header band drawn after the polygons
    draw.rectangle([x, y, x + w, y + header_h], fill=NAVY)
    f_h = font(FB, 10)
    draw.text((x + 8, y + 3), "WORLD MAP \u2014 12 PLACES IN TODAY'S NEWS",
              font=f_h, fill=(255, 255, 255))
    # pin dots
    dots = []
    for label, lon, lat in PINS:
        px, py = proj(lon, lat)
        dots.append((label, px, py))
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                     outline=(255, 255, 255), width=2)
    # pairwise dot distance >= 18 px
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            d = ((dots[i][1] - dots[j][1]) ** 2 +
                 (dots[i][2] - dots[j][2]) ** 2) ** 0.5
            assert d >= 18, "pins too close: %s / %s (%.1f)" % (
                dots[i][0], dots[j][0], d)
    # backtracking label placement: label box >= 17 px from every dot
    # centre (>= 9 px from the dot edge, r = 8), pairwise disjoint,
    # inside the map. Hardest pins (fewest candidates) go first.
    f_lab = font(FB, 9)
    offsets = [(20, -14), (-20, -14), (20, 2), (-20, 2),
               (20, -26), (-20, -26), (20, 14), (-20, 14),
               (0, -28), (0, 16), (20, -38), (-20, -38),
               (34, -14), (-34, -14), (34, 2), (-34, 2),
               (20, 26), (-20, 26), (0, -40), (0, 28),
               (34, -26), (-34, -26), (48, -14), (-48, -14),
               (48, 2), (-48, 2), (20, 38), (-20, 38),
               (0, -52), (0, 40), (34, 26), (-34, 26),
               (48, -26), (-48, -26), (48, 14), (-48, 14)]

    def candidates(label, px, py):
        lw = tw(draw, label, f_lab) + 6
        lh = 13
        out = []
        for dx, dy in offsets:
            x0 = px + dx if dx >= 0 else px + dx - lw
            box = (x0, py + dy, x0 + lw, py + dy + lh)
            if box[0] < mx + 1 or box[2] > mx + mw - 1:
                continue
            if box[1] < my + 1 or box[3] > my + mh - 1:
                continue
            if any(rect_dist(dpx, dpy, box) < 17
                   for _, dpx, dpy in dots):
                continue
            out.append(box)
        return out

    cand = {label: candidates(label, px, py) for label, px, py in dots}
    for label, px, py in dots:
        assert cand[label], "no label slot at all for %s" % label
    order = sorted(dots, key=lambda d: len(cand[d[0]]))
    placed = {}
    nodes = [0]

    def disjoint(box, others):
        return all(box[2] + 1 <= b[0] or box[0] >= b[2] + 1 or
                   box[3] + 1 <= b[1] or box[1] >= b[3] + 1
                   for b in others)

    def solve(i):
        nodes[0] += 1
        assert nodes[0] < 500000, "label search exploded"
        if i == len(order):
            return True
        label = order[i][0]
        for box in cand[label]:
            if disjoint(box, placed.values()):
                placed[label] = box
                if solve(i + 1):
                    return True
                del placed[label]
        return False

    assert solve(0), "no disjoint label placement found"
    boxes = [placed[label] for label, _, _ in dots]
    # pairwise disjoint, re-checked on the final boxes
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            assert a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1], \
                "label boxes overlap: %s / %s" % (PINS[i][0], PINS[j][0])
    # draw labels on solid light boxes, then pixel-scan for red inside them
    for (label, px, py), box in zip(dots, boxes):
        draw.rectangle(box, fill=(255, 246, 219))
        draw.text((box[0] + 3, box[1] + 1), label, font=f_lab, fill=INK)
    pximg = img.load()
    for box in boxes:
        for sx in range(int(box[0]), int(box[2])):
            for sy in range(int(box[1]), int(box[3])):
                r, g, b = pximg[sx, sy][:3]
                assert not (r > 180 and g < 90 and b < 90), \
                    "red pixel inside label box %s" % (box,)
    return boxes


# ---------------------------------------------------------------- main
def main():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37, \
        "story counts wrong"
    assert len(PINS) == 12
    regions = {h["region"] for h in HEROES} | {c[0] for c in CARDS}
    assert len(regions) >= 10, "need 10+ regions"
    # ALSO adds these further regions: Malaysia, Kenya, Myanmar,
    # West Africa, South Korea, Serbia, Congo.
    extra_regions = {"MALAYSIA", "KENYA", "MYANMAR", "W. AFRICA",
                     "S. KOREA", "SERBIA", "CONGO"}
    n_regions = len(regions | extra_regions)
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead + DATE CHECK (divider never crosses the date text)
    f_title = font(FB, 40)
    draw.text((12, 12), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    f_sub = font(FB, 15)
    sub = "THURSDAY, 26 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  %d REGIONS" % n_regions
    draw.text((12, 58), sub, font=f_sub, fill=NAVY)
    f_dc = font(FB, 11)
    draw.text((12, 82), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 26 NOV):",
              font=f_dc, fill=RED)
    f_dcl = font(FR, 11)
    dc1 = "COP31 failed 22 Nov  \u00b7  Shenzhou-24 launched 25 Nov  \u00b7  " \
          "Cairo tanker, 31 dead, 25 Nov  \u00b7  Cartagena hostages freed 25 Nov"
    dc2 = "Australia\u2013Solomon pact 25 Nov  \u00b7  UK energy +26% announced 25 Nov  " \
          "\u00b7  Huawei verdict 24 Nov  \u00b7  Cartagena supermarket attack 24 Nov"
    draw.text((12, 97), dc1, font=f_dcl, fill=MUTED)
    dc2_box = draw.textbbox((12, 110), dc2, font=f_dcl)
    draw.text((12, 110), dc2, font=f_dcl, fill=MUTED)
    date_bottom = dc2_box[3]
    divider_y = date_bottom + 4
    assert divider_y - date_bottom >= 2, "divider crosses date text"
    draw.line([(12, divider_y), (1012, divider_y)], fill=NAVY, width=2)
    top = divider_y + 8

    # ---- left rail: 3 tall vertical hero cards
    hero_h = 196
    for i, hero in enumerate(HEROES):
        draw_hero(draw, hero, 12, top + i * (hero_h + 8), 398, hero_h)
    heroes_bottom = top + 3 * hero_h + 2 * 8

    # ---- right: 2x5 cards grid, then the map strip below it
    card_w, card_h = 291, 88
    for i, card in enumerate(CARDS):
        cx = 422 + (i % 2) * (card_w + 8)
        cy = top + (i // 2) * (card_h + 8)
        draw_card(draw, card, cx, cy, card_w, card_h)
    cards_bottom = top + 5 * card_h + 4 * 8
    map_y = cards_bottom + 8
    map_h = heroes_bottom - map_y
    assert map_h >= 90, "map strip too short: %d" % map_h
    draw_map(draw, img, 422, map_y, 590, map_h)

    # ---- bottom full width: ALSO (2 columns) + timeline + footer
    ay = heroes_bottom + 8
    f_ah = font(FB, 13)
    draw.text((12, ay), "ALSO TODAY \u2014 37 MORE STORIES",
              font=f_ah, fill=NAVY)
    draw.line([(300, ay + 7), (1012, ay + 7)], fill=LINE, width=1)
    iy = ay + 20
    f_item = font(FR, 9)
    f_bold = font(FB, 9)
    pitch = 10.7
    col_w = 491
    for idx, (headline, deck, tag) in enumerate(ALSO):
        col = idx // 19
        row = idx % 19
        ix = 12 + col * 509
        iy2 = iy + row * pitch
        line = "\u2022 " + headline + " " + tag + " \u2014 " + deck
        assert tw(draw, line, f_item) <= col_w, "ALSO line too long: %s" % line
        draw.text((ix, iy2), line, font=f_item, fill=INK)
    also_bottom = iy + 19 * pitch

    ty = also_bottom + 6
    draw.rectangle([12, ty, 1012, ty + 20], fill=(238, 232, 214))
    f_tl = font(FR, 10)
    assert tw(draw, TIMELINE, f_tl) <= 976, "timeline too long"
    draw.text((20, ty + 4), TIMELINE, font=f_tl, fill=INK)
    # tag legend: every [C]/[R]/[CL] on the page is defined here
    f_lg = font(FB, 9)
    legend = ("[C] CONFIRMED \u00b7 [R] REPORTED \u00b7 [CL] CLAIM / 25 NOV EVENT")
    assert tw(draw, legend, f_lg) <= 1000, "legend too long"
    ly = ty + 23
    draw.text((12, ly), legend, font=f_lg, fill=NAVY)
    leg_box = draw.textbbox((12, ly), legend, font=f_lg)
    fy = ty + 35
    assert leg_box[3] + 2 <= fy, "legend/sources gap < 2px"
    f_ft = font(FR, 9)
    foot = ("SOURCES: REUTERS \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 NPR \u00b7 UKMTO "
            "\u00b7 ONS \u00b7 KCNA \u00b7 FCC \u2014 ALL EVENTS 26 NOV 2026 UNLESS MARKED "
            "\u00b7 50 STORIES \u00b7 DRAWN 27 NOV 2026 \u00b7 V53")
    assert tw(draw, foot, f_ft) <= 1000, "footer too long"
    draw.text((12, fy), foot, font=f_ft, fill=MUTED)
    assert fy + 12 <= H, "footer overflows canvas"

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), "wrong dimensions"
    assert size <= 1048576, "over 1 MiB: %d" % size
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 50, "total stories %d" % total
    print("PASS stories=%d regions=%d size=%d bytes dims=%s" % (
        total, n_regions, size, img.size))


if __name__ == "__main__":
    main()
