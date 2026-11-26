#!/usr/bin/env python3
"""Render the one-image poster for 26 November 2026.

Draws a dense news poster with Pillow: masthead, UTC timeline, 15
illustrated lead stories, a world map with numbered pins, 35 more
numbered one-line stories, a DATE CHECK box and a sources footer.
Run: python3 tools/render_poster.py  ->  writes ../entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (30, 58, 95)
RED = (185, 28, 28)
GOLD = (212, 175, 55)
GREEN_BG = (220, 252, 231)
GREEN_TX = (22, 101, 52)
AMBER_BG = (254, 243, 199)
AMBER_TX = (146, 64, 14)
GREY = (90, 90, 90)
MAP_BG = (214, 230, 240)
MAP_LAND = (168, 190, 170)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, kind, x, y, s, color):
    """Small pictogram inside a coloured square at (x, y), size s."""
    draw.rounded_rectangle([x, y, x + s, y + s], radius=6, fill=color)
    c = (255, 255, 255)
    p = s / 46.0
    ox, oy = x, y

    def L(a, b):
        draw.line([(ox + a[0] * p, oy + a[1] * p),
                   (ox + b[0] * p, oy + b[1] * p)], fill=c, width=3)

    def R(a, b, wdt=3):
        draw.rectangle([ox + a[0] * p, oy + a[1] * p,
                        ox + b[0] * p, oy + b[1] * p], outline=c, width=wdt)

    def E(box):
        draw.ellipse([ox + box[0] * p, oy + box[1] * p,
                      ox + box[2] * p, oy + box[3] * p], outline=c, width=3)

    def P(points):
        draw.polygon([(ox + a * p, oy + b * p) for a, b in points],
                     fill=c)

    if kind == "chart":          # tariff bars
        for i, hgt in enumerate((14, 22, 30)):
            bx = 9 + i * 11
            draw.rectangle([ox + bx * p, oy + (38 - hgt) * p,
                            ox + (bx + 7) * p, oy + 38 * p], fill=c)
        L((6, 10), (40, 10))
    elif kind == "post":         # speech bubble
        draw.rounded_rectangle([ox + 7 * p, oy + 9 * p,
                                ox + 39 * p, oy + 30 * p], radius=6,
                               outline=c, width=3)
        P([(14, 30), (20, 39), (22, 30)])
        L((13, 16), (33, 16))
        L((13, 22), (28, 22))
    elif kind == "flame":        # Gaza fire
        P([(23, 6), (30, 18), (36, 26), (33, 38), (23, 42),
           (13, 38), (10, 26), (16, 18)])
    elif kind == "atom":         # nuclear
        E((13, 13, 33, 33))
        draw.ellipse([ox + 20 * p, oy + 20 * p,
                      ox + 26 * p, oy + 26 * p], fill=c)
        L((8, 23), (38, 23))
        L((23, 8), (23, 38))
    elif kind == "people":       # migration
        for cx in (14, 23, 32):
            draw.ellipse([ox + (cx - 4) * p, oy + 10 * p,
                          ox + (cx + 4) * p, oy + 18 * p], fill=c)
            draw.arc([ox + (cx - 7) * p, oy + 20 * p,
                      ox + (cx + 7) * p, oy + 36 * p],
                     start=180, end=360, fill=c, width=3)
    elif kind == "blast":        # explosion starburst
        P([(23, 5), (27, 17), (39, 13), (31, 23), (41, 29),
           (29, 31), (30, 42), (23, 33), (16, 42), (17, 31),
           (5, 29), (15, 23), (7, 13), (19, 17)])
    elif kind == "mine":         # mountain + lamp
        P([(5, 38), (18, 14), (28, 28), (34, 18), (41, 38)])
        draw.ellipse([ox + 20 * p, oy + 30 * p,
                      ox + 26 * p, oy + 36 * p], outline=c, width=3)
    elif kind == "scales":       # justice
        L((23, 8), (23, 38))
        L((10, 12), (36, 12))
        draw.arc([ox + 5 * p, oy + 12 * p, ox + 15 * p, oy + 24 * p],
                 start=0, end=180, fill=c, width=3)
        draw.arc([ox + 31 * p, oy + 12 * p, ox + 41 * p, oy + 24 * p],
                 start=0, end=180, fill=c, width=3)
        L((5, 38), (41, 38))
    elif kind == "ship":         # sea / Red Sea
        P([(10, 16), (36, 16), (32, 28), (14, 28)])
        L((23, 6), (23, 16))
        L((23, 6), (33, 10))
        L((6, 34), (14, 34))
        L((18, 38), (28, 38))
        L((30, 34), (40, 34))
    elif kind == "tanker":       # tanker + flame
        P([(8, 24), (38, 24), (34, 34), (12, 34)])
        R((14, 14), (26, 24))
        P([(31, 6), (35, 12), (38, 16), (36, 22), (31, 23),
           (27, 20), (26, 15), (29, 11)])
    elif kind == "storm":        # cloud + rain
        draw.ellipse([ox + 8 * p, oy + 10 * p,
                      ox + 22 * p, oy + 24 * p], fill=c)
        draw.ellipse([ox + 18 * p, oy + 6 * p,
                      ox + 34 * p, oy + 24 * p], fill=c)
        draw.rectangle([ox + 8 * p, oy + 18 * p,
                        ox + 36 * p, oy + 26 * p], fill=c)
        L((14, 30), (11, 38))
        L((23, 30), (20, 38))
        L((32, 30), (29, 38))
    elif kind == "car":          # crash
        draw.rounded_rectangle([ox + 8 * p, oy + 20 * p,
                                ox + 38 * p, oy + 32 * p], radius=4,
                               outline=c, width=3)
        draw.ellipse([ox + 13 * p, oy + 30 * p,
                      ox + 19 * p, oy + 36 * p], fill=c)
        draw.ellipse([ox + 27 * p, oy + 30 * p,
                      ox + 33 * p, oy + 36 * p], fill=c)
        P([(23, 6), (26, 12), (32, 11), (27, 16), (30, 22),
           (23, 18), (16, 22), (19, 16), (14, 11), (20, 12)])
    elif kind == "shield":       # NATO shield
        P([(23, 6), (37, 11), (37, 24), (23, 40), (9, 24), (9, 11)])
        L((16, 16), (30, 16))
        L((16, 23), (30, 23))
        L((16, 30), (24, 30))
    elif kind == "columns":      # court building
        P([(6, 16), (23, 6), (40, 16)])
        for cx in (11, 19, 27, 35):
            L((cx, 18), (cx, 34))
        L((6, 38), (40, 38))
    else:                        # factory
        P([(8, 38), (8, 22), (15, 22), (15, 16), (22, 16),
           (22, 22), (29, 22), (29, 16), (38, 16), (38, 38)])
        L((31, 8), (31, 16))


LEADS = [
    # num, region, tag, headline, summary, source, icon, colour, lon, lat
    (1, "TRADE", "CONFIRMED",
     "WORLD REACTS TO TARIFF SALVO",
     "Stocks tumble; trade blocs meet in Vietnam. Levies up to 20% on 14 partners.",
     "Reuters / Al Jazeera", "chart", (150, 90, 60), -77, 39),
    (2, "DIPLOMACY", "CONFIRMED",
     "TRUMP TELLS PUTIN: 'PULL BACK'",
     "In a Truth Social post on Thursday, Trump says he urged Putin to end aggression in Europe.",
     "Reuters / USA Today", "post", (40, 90, 140), -80, 27),
    (3, "GAZA", "CONFIRMED",
     "KATZ THREATENS 1M GAZANS",
     "Threatens evacuation south if Hamas won't disarm; strike kills Hamas official, family.",
     "AP / CNA", "flame", (185, 28, 28), 34.5, 31.5),
    (4, "N. KOREA", "REPORTED",
     "KIM VOWS MORE NUCLEAR ARMS",
     "After touring uranium plants, Kim calls the arsenal 'irreversible' and orders more arms.",
     "KCNA via AP", "atom", (90, 40, 90), 126, 39),
    (5, "UK", "CONFIRMED",
     "UK NET MIGRATION: 77,000",
     "Lowest since 1997 outside Covid; down from 204,000, ~90% below the 2023 peak.",
     "ONS / Reuters", "people", (30, 58, 95), -0.1, 51.5),
    (6, "THAILAND", "CONFIRMED",
     "BLAST ROCKS BANGKOK REFINERY",
     "Explosion at Bangchak's Phra Khanong plant injures nine, three critically.",
     "AFP / Al Jazeera", "blast", (200, 120, 40), 100, 13.7),
    (7, "INDONESIA", "CONFIRMED",
     "13 DEAD IN FLOODED GOLD MINE",
     "Bodies found at Bogor's illegal mine; 13 more feared trapped 100m down.",
     "Reuters", "mine", (120, 90, 40), 107, -6.6),
    (8, "MYANMAR", "CONFIRMED",
     "MYANMAR DEFIES GENOCIDE RULING",
     "Min Aung Hlaing says his government will reject 'inappropriate' ICJ orders.",
     "AP", "scales", (140, 60, 60), 96, 21),
    (9, "RED SEA", "CONFIRMED",
     "SAUDI INTERCEPTS HOUTHI FIRE",
     "Saudi defences shoot down missiles and drones as Houthis target Red Sea ports.",
     "Gulf News", "ship", (30, 100, 130), 40, 20),
    (10, "GULF", "CONFIRMED",
     "TANKER ABLAZE IN HORMUZ",
     "Iran says an LNG tanker caught fire in the Strait of Hormuz after striking a mine.",
     "Saudi Gazette", "tanker", (180, 80, 30), 56, 26),
    (11, "USA", "CONFIRMED",
     "STORM DELAYS MACY'S PARADE",
     "First weather delay in the parade's 100-year history; high winds force the move.",
     "Reuters", "storm", (60, 90, 150), -74, 40.7),
    (12, "EGYPT", "CONFIRMED",
     "DRIVER HELD AFTER CAIRO FIRE",
     "A speeding driver is detained over the tanker crash that killed 31 on the Ring Road.",
     "AP", "car", (170, 60, 40), 31, 30),
    (13, "NATO", "CONFIRMED",
     "TRUMP & RUTTE: DON'T WIDEN WAR",
     "In a late-Thursday statement, Trump and the NATO chief tell Russia not to widen the war.",
     "Al Arabiya", "shield", (30, 58, 95), 4.4, 50.8),
    (14, "KENYA", "CONFIRMED",
     "COURT: EBOLA SITE UNLAWFUL",
     "Kenya's court rules a US-backed Ebola quarantine site violated the constitution.",
     "Saudi Gazette", "columns", (60, 110, 60), 37, -1.3),
    (15, "BANGLADESH", "CONFIRMED",
     "GARMENT WORKERS STRIKE",
     "Protests over pay force factory shutdowns in Bangladesh's garment belt.",
     "NDTV", "factory", (150, 90, 60), 90, 23.8),
]

TIMELINE = [
    ("03:55", "Indonesia: 13 bodies found, Bogor mine"),
    ("08:00", "Bangkok refinery blast heard; nine hurt"),
    ("09:30", "ONS: UK net migration 77,000"),
    ("12:43", "Katz threatens to displace 1m Gazans"),
    ("13:31", "KCNA: Kim vows more nuclear weapons"),
    ("17:38", "Trump: Putin should 'pull back' aggression"),
]

REST = [
    (16, "PCATI report: Israel institutionalised torture of detainees", True),
    (17, "Israel says it is ready to strike Iran", True),
    (18, "China tells Japan to stop 'stirring up' South China Sea rows", False),
    (19, "Ukraine secures a $450m Japan-backed recovery loan", True),
    (20, "Nvidia halts server shipments to 4 SE Asian states", True),
    (21, "UN: global maritime trade set for zero growth in 2026", False),
    (22, "Trump calls Q3 GDP figures 'fake', demands a probe", False),
    (23, "London Tube strike: RMT walks out; Circle & Piccadilly halted", False),
    (24, "Puigdemont says he will return to Spain on 12 December", True),
    (25, "Taliban in Balkh order women's names replaced by 'Bibi'", True),
    (26, "King tides partly collapse Pacifica pier in California", False),
    (27, "Hasina's ex-aide arrested in Dhaka before her planned return", False),
    (28, "Seoul anchor in tears live as the market slides", True),
    (29, "Pakistan hails its first astronaut aboard Tiangong", True),
    (30, "NFL Thanksgiving triple-header: Bears-Lions, Eagles-Cowboys, Chiefs-Bills", False),
    (31, "US Army hails Iowa detonation of bomb chemicals a success", False),
    (32, "EU leaders meet in Brussels on budget and Ukraine funds", True),
    (33, "China probe of Shanghai party chief raises questions", True),
    (34, "CPTPP, ASEAN and EU trade chiefs meet in Vietnam", False),
    (35, "India tariff threat carries a relief clause — at a cost", False),
    (36, "Brazil: Embraer faces a proposed 10% US tariff", False),
    (37, "Senators grill witness at Minnesota Somali fraud hearing", False),
    (38, "Durbin erupts over drug prices, urges Medicare for all", False),
    (39, "GOP confronts Smithsonian chief over 'altered' history", False),
    (40, "NYC braces for coastal storm: wind and flood warnings", False),
    (41, "UK cites Houthi abuses in a fresh measures move", True),
    (42, "China accuses US of 'political interference' on tariffs", True),
    (43, "NYC mayor Mamdani to miss parade for Achilles surgery", False),
    (44, "French police begin a strike at midnight", True),
    (45, "Hamas has not disarmed; Israel won't start withdrawal", False),
    (46, "Wall Street falls as the tariff salvo rattles markets", False),
    (47, "UK expels Myanmar defence attaché; UNSC to meet 7 Dec", False),
    (48, "UK migration down ~90% from the 2023 peak of 945,000", False),
    (49, "Indonesia: 11 miners escaped; alert came 16 hours late", False),
    (50, "UK: record citizenship bids; asylum backlog halves", False),
]

DATE_CHECK = (
    "LEFT OUT ON PURPOSE — in Thursday's papers but from before 26 Nov: "
    "Trump tariff proposals (Wed 25 Nov) · Shenzhou-24 launch (Wed 25 Nov) · "
    "Cairo tanker fire (Wed eve; driver held Thu) · SpaceX FCC approval (Wed 25 Nov) · "
    "Netanyahu trial: judges' call (Wed 25 Nov) · Savasleyka jets claim (Wed 25 Nov) · "
    "Eurostar strike (Wed 25 Nov) · NY AI-toy ban (Tue 24 Nov) · Rams 26, Packers 13 (Wed) · "
    "UK recognises Rohingya genocide (Mon 23 Nov)."
)

FOOTER = (
    "Sources: Reuters · AP · AFP · Al Jazeera · CNN · BBC · The Times · USA Today · Dawn · The Straits Times · "
    "NHK · Kyodo News · Gulf News · NDTV · Channel NewsAsia · ONS · KCNA via AP.  Drawn by an AI agent for make.fun — no photographs used."
)

# Rough equirectangular continent outlines (lon, lat).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 23),
     (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 11), (-70, 12), (-62, 10), (-52, 5), (-50, 0),
     (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40),
     (-70, -50), (-73, -53), (-70, -40), (-73, -30), (-70, -18), (-77, -12),
     (-80, -5), (-81, 0)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53), (8, 57),
     (10, 59), (5, 60), (5, 62), (12, 65), (18, 69), (25, 71), (30, 70),
     (40, 68), (45, 66), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40),
     (20, 40), (15, 44), (12, 44), (8, 44), (3, 42), (0, 40), (-2, 37)],
    [(-17, 15), (-15, 20), (-10, 25), (-5, 30), (0, 35), (10, 37),
     (20, 32), (30, 31), (35, 28), (40, 20), (43, 12), (48, 11), (51, 10),
     (45, 0), (40, -10), (35, -20), (32, -28), (25, -33), (18, -35),
     (15, -27), (12, -18), (9, -5), (9, 4), (0, 5), (-8, 5), (-13, 8),
     (-17, 12)],
    [(40, 68), (50, 70), (60, 72), (70, 73), (80, 73), (90, 75), (100, 76),
     (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (160, 66),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59),
     (142, 55), (140, 50), (135, 43), (130, 38), (127, 35), (122, 30),
     (120, 25), (115, 22), (110, 20), (108, 15), (105, 10), (100, 8),
     (98, 12), (95, 16), (92, 20), (88, 22), (85, 19), (80, 15), (77, 8),
     (75, 12), (72, 20), (68, 23), (65, 25), (62, 25), (58, 26), (56, 27),
     (52, 28), (50, 29), (48, 30), (45, 30), (42, 32), (40, 36), (38, 36),
     (35, 36), (33, 35), (30, 36), (27, 37), (26, 38), (23, 36), (22, 37),
     (26, 40), (28, 45), (30, 50), (35, 55), (38, 60), (40, 65)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
]

# Label offsets (dx, dy in px) for crowded pins: num -> (dx, dy).
PIN_OFFSETS = {1: (-16, -12), 2: (-14, 12), 3: (12, -10), 5: (-16, 12),
               11: (14, -10), 12: (-14, 10), 13: (16, 6)}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 6], fill=RED)
    f_mast = font(SERIF_B, 33)
    f_date = font(SANS_B, 22)
    f_sub = font(SANS, 13)
    d.text((10, 14), "THE WORLD IN ONE DAY", font=f_mast, fill=INK)
    date_txt = "THURSDAY 26 NOVEMBER 2026"
    dw = d.textlength(date_txt, font=f_date)
    d.text((W - 10 - dw, 18), date_txt, font=f_date, fill=RED)
    d.text((10, 60),
           "50 stories from every region — each one happened, or was first reported, on this day.  All times UTC.",
           font=f_sub, fill=GREY)
    d.line([(10, 82), (W - 10, 82)], fill=INK, width=2)

    # ---- UTC timeline strip --------------------------------------------
    ty, th = 88, 42
    d.rounded_rectangle([8, ty, W - 8, ty + th], radius=6, fill=NAVY)
    f_tl_time = font(SANS_B, 12)
    f_tl_txt = font(SANS, 11)
    seg = (W - 16) / len(TIMELINE)
    for i, (t, txt) in enumerate(TIMELINE):
        x = 8 + i * seg
        d.text((x + 8, ty + 3), t, font=f_tl_time, fill=GOLD)
        lines = wrap(d, txt, f_tl_txt, seg - 16)
        for j, ln in enumerate(lines[:2]):
            d.text((x + 8, ty + 17 + j * 12), ln, font=f_tl_txt,
                   fill=(235, 240, 245))
        if i:
            d.line([(x, ty + 6), (x, ty + th - 6)], fill=(90, 120, 160))

    # ---- lead stories --------------------------------------------------
    f_sec = font(SANS_B, 13)
    f_head = font(SANS_B, 13)
    f_sum = font(SANS, 11)
    f_meta = font(SANS, 9)
    ly = 134
    d.text((10, ly), "THE DAY'S LEADS — 15 STORIES", font=f_sec, fill=NAVY)
    d.line([(250, ly + 8), (W - 10, ly + 8)], fill=(180, 180, 170), width=1)
    card_w, card_h, gap = 328, 80, 4
    top = ly + 18
    for idx, lead in enumerate(LEADS):
        (num, region, tag, head, summ, src, icon, colour, lon, lat) = lead
        row, col = divmod(idx, 3)
        x = 8 + col * (card_w + gap)
        y = top + row * (card_h + gap)
        d.rounded_rectangle([x, y, x + card_w, y + card_h], radius=5,
                            fill=(255, 255, 255),
                            outline=(200, 195, 180), width=1)
        draw_icon(d, icon, x + 6, y + 6, 46, colour)
        tx = x + 58
        tw = card_w - 64
        # headline, max 2 lines
        hl = wrap(d, head, f_head, tw)[:2]
        if len(wrap(d, head, f_head, tw)) > 2:
            print("OVERFLOW headline", num, head)
        for j, ln in enumerate(hl):
            d.text((tx, y + 5 + j * 16), ln, font=f_head, fill=INK)
        sy = y + 5 + len(hl) * 16 + 1
        sl = wrap(d, summ, f_sum, tw)[:2]
        if len(wrap(d, summ, f_sum, tw)) > 2:
            print("OVERFLOW summary", num, summ)
        for j, ln in enumerate(sl):
            d.text((tx, sy + j * 12), ln, font=f_sum, fill=(50, 50, 50))
        # meta line: number + region + tag + source
        my = y + card_h - 14
        d.text((tx, my), f"{num}  {region}  ", font=f_meta, fill=NAVY)
        off = d.textlength(f"{num}  {region}  ", font=f_meta)
        tag_txt = f" {tag} "
        twd = d.textlength(tag_txt, font=f_meta)
        bg = GREEN_BG if tag == "CONFIRMED" else AMBER_BG
        fg = GREEN_TX if tag == "CONFIRMED" else AMBER_TX
        d.rectangle([tx + off, my - 1, tx + off + twd, my + 10],
                    fill=bg)
        d.text((tx + off, my), tag_txt, font=f_meta, fill=fg)
        d.text((tx + off + twd + 4, my), src, font=f_meta, fill=GREY)
    leads_end = top + 5 * card_h + 4 * gap

    # ---- world map -----------------------------------------------------
    my0 = leads_end + 6
    d.text((10, my0), "WHERE IT HAPPENED — NUMBERED PINS MATCH THE LEADS",
           font=f_sec, fill=NAVY)
    map_y0 = my0 + 16
    map_y1 = map_y0 + 90
    map_x0, map_x1 = 8, W - 8

    def project(lon, lat):
        # Latitude is stretched 1.6x around 30N so the strip reads as a map.
        lat2 = 30 + (lat - 30) * 1.6
        px = map_x0 + (lon + 180) / 360.0 * (map_x1 - map_x0)
        py = map_y1 - (lat2 + 58) / (78 + 58) * (map_y1 - map_y0)
        return px, py

    d.rounded_rectangle([map_x0, map_y0, map_x1, map_y1], radius=6,
                        fill=MAP_BG)
    for poly in CONTINENTS:
        d.polygon([project(lon, lat) for lon, lat in poly], fill=MAP_LAND)
    f_pin = font(SANS_B, 10)
    for lead in LEADS:
        (num, _r, _t, _h, _s, _src, _i, _c, lon, lat) = lead
        px, py = project(lon, lat)
        dx, dy = PIN_OFFSETS.get(num, (0, 0))
        cx, cy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        twd = d.textlength(str(num), font=f_pin)
        d.text((cx - twd / 2, cy - 6), str(num), font=f_pin,
               fill=(255, 255, 255))

    # ---- the rest of the day -------------------------------------------
    ry = map_y1 + 6
    d.text((10, ry), "THE REST OF THE DAY — 35 MORE STORIES",
           font=f_sec, fill=NAVY)
    f_num = font(SANS_B, 11)
    f_one = font(SANS, 11)
    col_w = (W - 16 - 12) / 2
    iy = ry + 16
    row_h = 13
    for i, (num, text, reported) in enumerate(REST):
        col, row = divmod(i, 18)
        x = 8 + col * (col_w + 12)
        y = iy + row * row_h
        tag = "R" if reported else ""
        label = f"{num}. "
        lw = d.textlength(label, font=f_num)
        d.text((x, y), label, font=f_num, fill=NAVY)
        d.text((x + lw, y), text, font=f_one, fill=INK)
        if tag:
            twd = d.textlength(text, font=f_one)
            d.text((x + lw + twd + 3, y), "· rep.", font=f_one,
                   fill=AMBER_TX)
    rest_end = iy + 18 * row_h

    # ---- date check ----------------------------------------------------
    dy = rest_end + 4
    d.rounded_rectangle([8, dy, W - 8, dy + 48], radius=5,
                        fill=(255, 250, 230), outline=(200, 170, 90))
    f_dc_t = font(SANS_B, 10)
    f_dc = font(SANS, 10)
    d.text((14, dy + 3), "DATE CHECK", font=f_dc_t, fill=(146, 64, 14))
    lines = wrap(d, DATE_CHECK, f_dc, W - 28)
    for j, ln in enumerate(lines[:3]):
        d.text((14, dy + 15 + j * 10), ln, font=f_dc, fill=(80, 70, 50))
    dc_end = dy + 48

    # ---- footer --------------------------------------------------------
    f_ft = font(SANS, 9)
    fl = wrap(d, FOOTER, f_ft, W - 20)
    fy = dc_end + 4
    for j, ln in enumerate(fl[:2]):
        d.text((10, fy + j * 11), ln, font=f_ft, fill=GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, "bytes", os.path.getsize(OUT))
    print("layout: leads_end", leads_end, "map", map_y0, map_y1,
          "rest_end", rest_end, "dc_end", dc_end, "footer_end", fy + 22)


if __name__ == "__main__":
    main()
