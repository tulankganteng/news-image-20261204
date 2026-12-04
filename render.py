#!/usr/bin/env python3
"""THE FRIDAY GLOBE - front page for Friday 4 December 2026.

Draws a dense one-day newspaper front page (1024x1024 PNG) from the
stories researched for the news-image-20261204 bounty. Written fresh
for this bounty; run `python3 render.py` to write entry.png next to it.
Requires Pillow and the DejaVu fonts. The graded entrypoint (main.py)
only copies the pre-rendered entry.png, stdlib only.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (18, 18, 18)
NAVY = (13, 32, 61)
RED = (178, 24, 24)
GOLD = (232, 178, 8)
CREAM = (252, 248, 238)
GREY = (90, 90, 90)
RULE = (150, 140, 120)
MAP_BG = (206, 228, 238)
LAND = (198, 206, 158)
SEA_LINE = (140, 180, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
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


def story_block(draw, x, y, w, head, body):
    """One compact story: 1-line bold headline + up to 2-line body."""
    hb = font(SANS_B, 11)
    pb = font(SANS, 10)
    hl = wrap(draw, head, hb, w)
    if len(hl) > 1:
        print("WARN headline wraps: %r" % head)
    bl = wrap(draw, body, pb, w)[:2]
    if len(wrap(draw, body, pb, w)) > 2:
        print("WARN body overflows: %r" % body)
    y = draw_lines(draw, hl[:1], x, y, hb, INK, 12)
    y = draw_lines(draw, bl, x, y + 1, pb, (60, 60, 60), 11)
    return y


def region_box(draw, x, y, w, h, title, accent, stories):
    draw.rectangle([x, y, x + w, y + h], fill=CREAM, outline=RULE, width=1)
    draw.rectangle([x, y, x + w, y + 21], fill=accent)
    draw.text((x + 6, y + 4), title, font=font(SANS_B, 12), fill=(255, 255, 255))
    cy = y + 27
    for i, (head, body) in enumerate(stories):
        if i:
            draw.line([x + 6, cy - 3, x + w - 6, cy - 3], fill=(210, 200, 180))
        cy = story_block(draw, x + 6, cy, w - 12, head, body)
        cy += 4
    if cy > y + h:
        print("WARN region box %s overflows by %d px" % (title, cy - (y + h)))
    return y + h


# ------------------------------------------------------------------ data

LEAD_HEAD = "KYIV MOURNS AS MALL IS HIT ON DAY THREE OF BOMBING"
LEAD_BODY = (
    "Russia bombs Kyiv for a third straight day, striking the Oasis shopping "
    "centre in Obolon before 9am with no air-raid warning - 4 killed in the "
    "mall, 5 across the city, 26 hurt. A day of mourning is declared as 19 "
    "are now dead in three days of daytime attacks. Zelenskyy says Moscow is "
    "\"trying to disrupt life in cities\"; Germany rushes IRIS-T interceptors "
    "and summons Russia's envoy. (Guardian - Kyiv Independent - Ukrinform)"
)

HALF_A_HEAD = "TANKER 'ABLAZE' AFTER MINE CLAIM IN HORMUZ"
HALF_A_BODY = (
    "Iran's Revolutionary Guards say a tanker caught fire after hitting a "
    "naval mine on a \"covert exit\" through the strait, and claim more "
    "tankers have been hit. Independent monitors have not verified it. A "
    "fifth of the world's seaborne oil passes through Hormuz; Brent steadies "
    "near $93. (Al Jazeera - CBS)"
)

HALF_B_HEAD = "KIM RETURNS HOME AFTER FIRST CHINA STATE VISIT"
HALF_B_BODY = (
    "North Korea's KCNA says Kim Jong Un crossed home by armoured train at "
    "dawn after talks with Xi Jinping in Beijing and a tour of Tianjin port "
    "- his first state visit to China. Trump and Xi are set to meet at the "
    "G20 in Miami on 14-15 Dec. (KCNA - AP)"
)

MARKETS = (
    "MARKETS  |  Dow 51,157 -0.20%  |  Brent $93.13  |  Gold $3,733 +1.98%  |  "
    "Bitcoin $52,358 -9%  |  Dollar 105.11  |  10-yr 5.10%  |  Nikkei +0.7%  |  Kospi +2.7%"
)

REGIONS = [
    ("EUROPE", RED, [
        ("Germany rushes IRIS-T to Kyiv",
         "Extra interceptors from Bundeswehr stocks after the embassy was damaged in Kyiv."),
        ("Italy stops for a day",
         "General strike halts rail, flights, schools; unions want +20% pay, \u20ac12 wage."),
        ("Moscow summons UK, France envoys",
         "Russia pushes a 'transcript' of a Macron-Burnham call both capitals call fake."),
        ("Ukraine hits Taneco refinery",
         "Strike on one of Russia's biggest oil plants in Tatarstan as Kyiv answers the bombing."),
        ("Russia claims 918 drones downed",
         "Moscow says it downed 918 Ukrainian drones overnight across 20+ regions and Crimea."),
    ]),
    ("MIDDLE EAST", (150, 90, 20), [
        ("Tanker 'ablaze' after mine hit",
         "IRGC says a tanker struck a sea mine on a 'covert exit' in Hormuz; unverified."),
        ("Houthi debris wounds 4 in Riyadh",
         "Wreckage of an intercepted cruise missile hits an office tower; coalition hits back."),
        ("151 Hormuz incidents in 2 months",
         "IMO counts 151 vessel incidents near the strait as the US blockade on Iranian oil holds."),
        ("Saudi jets fly 124 strikes in a day",
         "Coalition says it hit Houthi targets across Yemen in 24 hours of bombing."),
        ("Le Pen: scrap Palestine recognition",
         "French far-right leader vows to revoke recognition of a Palestinian state if elected."),
    ]),
    ("ASIA-PACIFIC", (20, 90, 140), [
        ("Kim home after China state visit",
         "Armoured train crosses at dawn after Xi talks in Beijing and a Tianjin port tour. (KCNA)"),
        ("Nvidia chief grilled in Senate",
         "Huang admits chips are being smuggled to China; Nvidia -0.8%, rival AMD +7%."),
        ("India's rate call lands today",
         "RBI decides as the rupee sits near 92.74 to the dollar; markets eye a hike."),
        ("Macau bets on AI expo",
         "Gambling capital hosts a robotics show pitched as Asia's answer to Las Vegas CES."),
        ("Vanuatu: study deep-sea mining",
         "Pacific nation seeks a science review of mining risks to tuna after a UN setback."),
    ]),
    ("AFRICA", (30, 120, 60), [
        ("Hakimi is Africa's best again",
         "Morocco star crowned African Player of the Year for a second straight year in Lagos."),
        ("UAE quits Sudan Quad",
         "Emirates withdraws from the four-nation Sudan group with immediate effect."),
        ("UN condemns Sudan guesthouse hit",
         "Drone strike on a humanitarian guesthouse in Sudan draws UN condemnation."),
        ("Ebola in DRC passes 12,457 cases",
         "Outbreak toll tops 5,900 dead; first vaccine-trial doses have been given."),
        ("Ghana banks hit by cyberattacks",
         "Coordinated attacks disrupted apps and mobile money; deposits are safe, bank says."),
    ]),
    ("AMERICAS", (110, 40, 120), [
        ("US jobs due at 8:30 ET",
         "Consensus +86-92k payrolls, jobless 4.1% - last big read before the Fed's 9 Dec call."),
        ("Democrats flip Minnesota seat",
         "Jake Johnson wins MN-1 after a days-long recount, a major upset for the party."),
        ("Fort Hood gunman asks top court",
         "Nidal Hasan files an emergency plea to halt his execution; an appeals court cleared it."),
        ("MLB lockout freezes baseball",
         "Free agency halted as the CBA lapses; Winter Meetings and the Rule 5 draft in doubt."),
        ("Mexico talks to Russia on recruits",
         "Mexico City in discussions with Moscow over nationals drafted into the Ukraine war."),
    ]),
    ("TECH & MARKETS", (20, 100, 100), [
        ("Bitcoin sinks to $52,358",
         "Down 9% overnight to a 2-year low as an NSA post-quantum call rattles crypto."),
        ("Asia shares ride a tech rally",
         "Nikkei +0.7%, Kospi +2.7%, MSCI Asia-Pacific +1.1% to a 3-week high."),
        ("Gold holds near $3,733",
         "Bullion +1.98% as haven demand rises; Brent $93.13, Dow 51,157 -0.20%."),
        ("Dollar hits 105.11",
         "Strongest since March 2025; 10-year yield 5.10% as a Dec Fed hike is priced ~92%."),
        ("Cyber stocks jump on quantum push",
         "CrowdStrike and Palo Alto rally as US guidance speeds the post-quantum switch."),
    ]),
    ("SCIENCE & HEALTH", (0, 110, 130), [
        ("ISS starts new medicine tests",
         "Muscle cells, cancer samples and drug crystals arrive on Cygnus XL."),
        ("Webb finds farthest 'red dot'",
         "CW-LRD-z10 at redshift 10.36 - a black-hole seed 400-500m years after the Big Bang."),
        ("Bennu holds a bond of life",
         "Asteroid samples carry phosphoesters, a chemical link biology uses, Nature reports."),
        ("Strongest El Ni\u00f1o on record",
         "UN warns of uncharted heat as COP31 climate talks reach their final day in Antalya."),
        ("Namibia beats trachoma",
         "WHO validates the elimination of the blinding disease as a public health problem."),
    ]),
    ("SPORT & CULTURE", (160, 60, 20), [
        ("Italy lift the Davis Cup",
         "Italy beat Spain in the final; Alcaraz ends his season on a 16-match win streak."),
        ("IShowSpeed dreams of BTS",
         "Streamer names BTS his dream collab; fans dub it 'SPEEDTAN'. Nothing confirmed."),
        ("Guardians trial jury stuck",
         "Jury in the betting trial of pitchers Clase and Ortiz tells the judge it is at an impasse."),
        ("Sei whale steps back from brink",
         "IUCN moves the sei whale from Endangered to Vulnerable as numbers triple to ~45,000."),
        ("China culls 500k microdramas",
         "Regulator removes ~500,000 short dramas, 280,000 of them called formulaic."),
    ]),
]

NUMBERS = [
    ("918", "drones Moscow claims it downed overnight"),
    ("19", "killed in Kyiv in 3 days of daytime strikes"),
    ("$52,358", "Bitcoin - a 2-year low after a 9% plunge"),
    ("4.1%", "US jobless rate expected in today's report"),
    ("12,457", "confirmed Ebola cases in DR Congo"),
    ("13,919", "members of Venezuela's record marching band"),
    ("$93.13", "Brent crude, steady after a 2.5% slide"),
    ("105.11", "dollar index, highest since March 2025"),
]

FUNNY = [
    ("Drunk elf: 'just elf'",
     "Maureen Wiggin, 64, in an elf suit, nearly hits revellers at a Cape Cod "
     "Christmas stroll, then leads police on a 2-mile chase at 5-30 mph. In court Thursday. (NY Post)"),
    ("Banknote misspells its own hero",
     "Ghana's new GH\u00a25 note prints Kwegyir Aggrey as 'Kwekyir'. The printer apologises and pays for the fix. (3News)"),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 62),
     (-60, 55), (-55, 47), (-70, 44), (-75, 35), (-80, 26), (-85, 15), (-90, 14),
     (-97, 16), (-105, 20), (-110, 23), (-117, 33), (-125, 40), (-125, 49),
     (-135, 58), (-155, 58), (-165, 60)],
    [(-80, 9), (-72, 12), (-60, 9), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -54),
     (-70, -45), (-72, -30), (-77, -15), (-80, -5), (-81, 2)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 60), (30, 60), (30, 70), (40, 68), (44, 68),
     (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (19, 42), (12, 44),
     (8, 44), (3, 43), (-2, 37)],
    [(-17, 15), (-10, 5), (-8, 4), (0, 6), (6, 4), (9, -1), (12, -6), (13, -12),
     (12, -18), (16, -28), (20, -35), (28, -33), (33, -26), (35, -20), (40, -15),
     (42, -10), (46, -1), (51, 2), (51, 11), (44, 11), (40, 15), (38, 18),
     (35, 22), (32, 31), (30, 32), (22, 33), (19, 32), (11, 34), (10, 37),
     (0, 36), (-6, 35), (-10, 31)],
    [(30, 70), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 54),
     (140, 46), (135, 43), (130, 42), (127, 40), (122, 38), (120, 32), (110, 20),
     (108, 12), (105, 9), (100, 7), (97, 10), (92, 16), (88, 22), (80, 15),
     (77, 8), (73, 16), (66, 25), (60, 25), (57, 26), (52, 28), (50, 30),
     (48, 30), (44, 29), (42, 20), (39, 21), (35, 28), (36, 36), (30, 36),
     (27, 41), (28, 45), (30, 50), (35, 55), (40, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (140, -17), (136, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
]

PINS = [
    ("Kyiv", 30.5, 50.4), ("London", -0.1, 51.5), ("Rome", 12.5, 41.9),
    ("Hormuz", 56.5, 26.5), ("Riyadh", 46.7, 24.6), ("Delhi", 77.2, 28.6),
    ("Beijing", 116.4, 39.9), ("Seoul", 127.0, 37.5), ("Lagos", 3.4, 6.5),
    ("Kinshasa", 15.3, -4.3), ("Washington", -77.0, 38.9),
    ("Mexico City", -99.1, 19.4), ("Sydney", 151.2, -33.9),
]


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=MAP_BG, outline=RULE, width=1)
    draw.text((x + 6, y + 4), "WHERE IT HAPPENED", font=font(SANS_B, 11),
              fill=NAVY)
    mx, my, mw, mh = x + 4, y + 20, w - 8, h - 40
    lon0, lon1, lat0, lat1 = -170.0, 190.0, 78.0, -58.0

    def proj(lon, lat):
        px = mx + (lon - lon0) / (lon1 - lon0) * mw
        py = my + (lat0 - lat) / (lat0 - lat1) * mh
        return (px, py)

    for poly in CONTINENTS:
        draw.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
                     outline=SEA_LINE)
    for name, lon, lat in PINS:
        px, py = proj(lon, lat)
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED,
                     outline=(255, 255, 255))
    cap = "Pins: Kyiv - Rome - Hormuz - Beijing - Seoul - Lagos - Washington - Sydney"
    cf = font(SANS, 8)
    draw.text((x + 6, y + h - 24), cap, font=cf, fill=GREY)
    draw.text((x + 6, y + h - 13), "13 places where the day's news happened",
              font=cf, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    CW = W - 2 * M

    # ---- masthead
    d.text((M, 8), "EST. 2026", font=font(SANS, 10), fill=GREY)
    title = "THE FRIDAY GLOBE"
    tf = font(SERIF_B, 54)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 6), title, font=tf, fill=NAVY)
    d.text((W - M - 78, 12), "PRICE: FREE", font=font(SANS_B, 10), fill=GREY)
    d.line([M, 74, W - M, 74], fill=INK, width=2)
    d.line([M, 78, W - M, 78], fill=INK, width=1)
    dateline = ("FRIDAY 4 DECEMBER 2026   -   THE WORLD IN ONE PAGE   -   "
                "45 STORIES   -   8 REGIONS")
    df = font(SANS_B, 12)
    d.text(((W - d.textlength(dateline, font=df)) / 2, 84), dateline,
           font=df, fill=INK)

    # ---- lead
    ly = 106
    d.rectangle([M, ly, W - M, ly + 124], fill=(255, 255, 255), outline=RULE, width=1)
    d.rectangle([M, ly, W - M, ly + 24], fill=RED)
    d.text((M + 8, ly + 5), "KYIV MOURNS  -  LEAD STORY", font=font(SANS_B, 12),
           fill=(255, 255, 255))
    hf = font(SERIF_B, 26)
    y = draw_lines(d, wrap(d, LEAD_HEAD, hf, CW - 16), M + 8, ly + 30, hf,
                   INK, 30)
    y = draw_lines(d, wrap(d, LEAD_BODY, font(SANS, 12), CW - 16), M + 8, y + 4,
                   font(SANS, 12), (50, 50, 50), 15)

    # ---- two half leads
    hy = 238
    hw = (CW - 8) // 2
    for i, (head, body, accent) in enumerate([
            (HALF_A_HEAD, HALF_A_BODY, (150, 90, 20)),
            (HALF_B_HEAD, HALF_B_BODY, (20, 90, 140))]):
        x = M + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + 100], fill=CREAM, outline=RULE, width=1)
        d.rectangle([x, hy, x + hw, hy + 20], fill=accent)
        d.text((x + 6, hy + 4), "MIDDLE EAST" if i == 0 else "ASIA-PACIFIC",
               font=font(SANS_B, 11), fill=(255, 255, 255))
        y2 = draw_lines(d, wrap(d, head, font(SERIF_B, 16), hw - 12), x + 6,
                        hy + 25, font(SERIF_B, 16), INK, 19)
        draw_lines(d, wrap(d, body, font(SANS, 10), hw - 12), x + 6, y2 + 2,
                   font(SANS, 10), (60, 60, 60), 12)

    # ---- markets strip (auto-fit so it never clips)
    my = 346
    d.rectangle([M, my, W - M, my + 26], fill=NAVY)
    msize = 11
    mf = font(SANS_B, msize)
    while d.textlength(MARKETS, font=mf) > CW - 8 and msize > 8:
        msize -= 1
        mf = font(SANS_B, msize)
    d.text(((W - d.textlength(MARKETS, font=mf)) / 2, my + 7), MARKETS,
           font=mf, fill=(255, 255, 255))

    # ---- region grid: 4 cols x 2 rows
    gy = 380
    bw = (CW - 3 * 8) // 4
    bh = 222
    for idx, (title, accent, stories) in enumerate(REGIONS):
        row, col = divmod(idx, 4)
        x = M + col * (bw + 8)
        y = gy + row * (bh + 8)
        region_box(d, x, y, bw, bh, title, accent, stories)

    # ---- bottom row: map / numbers / funny
    by = 840
    bh2 = 140
    bw2 = (CW - 2 * 9) // 3
    draw_map(d, M, by, bw2, bh2)

    nx = M + bw2 + 9
    d.rectangle([nx, by, nx + bw2, by + bh2], fill=(255, 255, 255),
                outline=RULE, width=1)
    d.text((nx + 6, by + 5), "BY THE NUMBERS", font=font(SANS_B, 12), fill=NAVY)
    ny = by + 25
    for num, label in NUMBERS:
        d.text((nx + 6, ny), num, font=font(SANS_B, 11), fill=RED)
        d.text((nx + 86, ny + 1), label, font=font(SANS, 10), fill=(60, 60, 60))
        ny += 14

    fx = M + 2 * (bw2 + 9)
    d.rectangle([fx, by, fx + bw2, by + bh2], fill=(255, 244, 200),
                outline=RULE, width=1)
    d.text((fx + 6, by + 5), "FUNNY BUT TRUE", font=font(SANS_B, 12), fill=NAVY)
    fy = by + 25
    for head, body in FUNNY:
        fy = draw_lines(d, wrap(d, head, font(SANS_B, 11), bw2 - 12), fx + 6,
                        fy, font(SANS_B, 11), INK, 13)
        fy = draw_lines(d, wrap(d, body, font(SANS, 10), bw2 - 12), fx + 6,
                        fy + 1, font(SANS, 10), (60, 60, 60), 12)
        fy += 6

    # ---- footer
    foot = ("Sources: Reuters - AP - BBC - Guardian - Al Jazeera - KCNA - Kyiv Independent - "
            "NASA - Nature - IOM - WHO - NY Post - 3News. All events first reported 4 December 2026.")
    ff = font(SANS, 9)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 988), foot, font=ff, fill=GREY)
    d.text(((W - d.textlength("THE FRIDAY GLOBE - 4 DECEMBER 2026", font=ff)) / 2, 1002),
           "THE FRIDAY GLOBE - 4 DECEMBER 2026", font=ff, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s (%d bytes, %s)" % (OUT, size, img.size))
    if size > 1048576:
        print("WARNING: over the 1 MiB limit")


if __name__ == "__main__":
    main()
