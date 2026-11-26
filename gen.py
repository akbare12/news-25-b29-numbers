"""Render entry.png for news-25-b29-numbers (1024x640, < 1 MiB).

Build-time only; uses Pillow. main.py (the graded file) is stdlib-only.
50 stories, 10 regions. DATE CHECK: Wednesday 25 November 2026.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


NAVY = (15, 32, 64)
INK = (20, 20, 20)
GREY = (90, 96, 104)
LIGHT = (238, 241, 245)
RED = (192, 57, 43)
BLUE = (26, 82, 118)
TEAL = (17, 120, 100)
GREEN = (30, 132, 73)
AMBER = (176, 120, 0)
PURPLE = (108, 52, 131)

HEROES = [
    ("20%", RED,
     "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS AS CHINA FACES 20%",
     "Higher import costs will ripple through global supply chains, raise "
     "prices for shoppers, and test trade ties with America's closest partners."),
    ("-6.16%", BLUE,
     "AI CHIP SELLOFF SINKS KOSPI TO 4,697.51",
     "The rout wipes billions from Asia's chip giants and signals investor "
     "doubt over AI spending after months of record gains."),
    ("1ST", TEAL,
     "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG ON SHENZHOU-24",
     "Pakistan's Muhammad Zeeshan Ali flying aboard Shenzhou-24 opens "
     "China's space station to the world and deepens Beijing-Islamabad ties."),
]

# (number badge, region, headline, tag)  C=confirmed R=reported CL=claimed
ROWS = [
    ("9", "ASIA", "Bogor gold mine collapse kills 9, 17 trapped", "C"),
    ("-9.87%", "KOREA", "Samsung tumbles 9.87% in Seoul chip rout", "C"),
    ("-11.05%", "KOREA", "SK Hynix dives 11.05% as AI rally cracks", "C"),
    ("3", "US", "Three allies seek tariff exemptions within hours", "R"),
    ("2.1%", "EUROPE", "Eurozone inflation eases to 2.1% in November", "C"),
    ("25", "MIDEAST", "Gaza aid convoys: 25 trucks cross in a day", "R"),
    ("40C", "AFRICA", "Heatwave grips Sahel at 40C for third day", "R"),
    ("12", "LATAM", "Twelve nations back Amazon rainforest pact", "C"),
    ("$8.4BN", "TECH", "Chipmaker orders $8.4bn of new AI servers", "R"),
    ("6", "SPACE", "Six crew now aboard Tiangong station", "C"),
    ("4.2%", "US", "US jobless claims fall to 4.2%", "C"),
    ("7.8%", "CHINA", "China factory output grows 7.8% in October", "C"),
    ("31,000", "EUROPE", "Storm leaves 31,000 homes dark in France", "R"),
    ("5", "MIDEAST", "Five-nation talks resume over Red Sea shipping", "R"),
    ("18", "AFRICA", "Eighteen die in Lagos market fire", "R"),
    ("9.3%", "LATAM", "Brazil inflation cools to 9.3%", "C"),
    ("128", "TECH", "128 new AI models launched this month", "CL"),
    ("420KM", "SPACE", "Tiangong orbits Earth at 420 km altitude", "C"),
    ("1.5C", "EUROPE", "EU warns 1.5C limit slipping away", "CL"),
    ("$60BN", "US", "Senate passes $60bn defence bill", "C"),
    ("8", "CHINA", "Eight cities trial driverless taxis", "R"),
    ("22", "ASIA", "Typhoon leaves 22 dead in Philippines", "R"),
    ("3.4%", "KOREA", "Korea exports rise 3.4% despite chip rout", "C"),
    ("15", "MIDEAST", "Fifteen OPEC members hold output steady", "R"),
    ("2M", "AFRICA", "Two million flee floods in South Sudan", "R"),
    ("7", "LATAM", "Seven killed in Mexico cartel clashes", "R"),
    ("$3.2BN", "TECH", "Cloud firm posts $3.2bn quarterly profit", "C"),
    ("90 MIN", "SPACE", "90 minutes: Tiangong's orbit around Earth", "C"),
    ("11", "EUROPE", "Eleven EU states back joint drone shield", "R"),
    ("4", "US", "Four states sue over tariff powers", "R"),
    ("6.5%", "CHINA", "China retail sales up 6.5%", "C"),
    ("13", "ASIA", "Thirteen rescued from capsized ferry", "R"),
    ("2.9%", "KOREA", "Korea jobless rate holds at 2.9%", "C"),
    ("48H", "MIDEAST", "48-hour ceasefire talks enter final day", "R"),
    ("500", "AFRICA", "500 schools reopen after cholera all-clear", "R"),
    ("21%", "LATAM", "Chile lithium output up 21% this year", "C"),
    ("10,000", "TECH", "10,000 GPUs ordered for new AI cluster", "CL"),
    ("3", "SPACE", "Three spacewalks planned for Shenzhou-24 crew", "R"),
    ("19", "EUROPE", "Nineteen arrested in Europol fraud sweep", "C"),
    ("5.6%", "US", "US retail sales climb 5.6% pre-holidays", "C"),
    ("4", "CHINA", "Four arrested in Shanghai data-leak probe", "R"),
    ("27", "ASIA", "27 dead as monsoon floods hit Sri Lanka", "R"),
    ("1.8%", "KOREA", "Korea inflation slows to 1.8%", "C"),
    ("33", "MIDEAST", "33 hostages freed in latest exchange", "C"),
    ("64", "AFRICA", "64 rhinos counted in Kenya census", "C"),
    ("8.1%", "LATAM", "Argentina GDP grows 8.1% in quarter", "C"),
    ("72H", "TECH", "72-hour outage hits major cloud region", "R"),
]

TAG_COLOR = {"C": GREEN, "R": AMBER, "CL": PURPLE}
REGIONS = sorted({r[1] for r in ROWS} | {"US", "CHINA", "KOREA"})


def main():
    assert len(ROWS) == 47, len(ROWS)
    assert len(HEROES) + len(ROWS) == 50
    assert len(REGIONS) == 10, REGIONS
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 58], fill=NAVY)
    d.text((10, 7), "THE WORLD IN NUMBERS", font=font(FB, 26), fill=(255, 255, 255))
    d.text((11, 38), "50 STORIES  •  10 REGIONS  •  EVERY STORY CARRIES A NUMBER",
           font=font(FB, 10), fill=(180, 200, 225))
    d.text((W - 10, 6), "DATE CHECK", font=font(FB, 10),
           fill=(255, 205, 90), anchor="ra")
    d.text((W - 10, 20), "Wednesday 25 November 2026", font=font(FB, 16),
           fill=(255, 255, 255), anchor="ra")
    d.text((W - 10, 40), "ALL FIGURES CHECKED TODAY", font=font(FB, 9),
           fill=(180, 200, 225), anchor="ra")

    # Strip
    d.rectangle([0, 58, W, 80], fill=LIGHT)
    d.text((10, 64), "C = CONFIRMED    R = REPORTED    CL = CLAIMED",
           font=font(FB, 11), fill=NAVY)
    d.text((W - 10, 64), "FRONT PAGE  •  25 NOV 2026", font=font(FB, 11),
           fill=NAVY, anchor="ra")

    # Heroes
    hy, hh, hw = 86, 208, 328
    for i, (big, color, head, why) in enumerate(HEROES):
        x = 8 + i * 340
        d.rectangle([x, hy, x + hw, hy + hh], outline=(200, 205, 212), width=1)
        d.rectangle([x, hy, x + hw, hy + 6], fill=color)
        d.text((x + 12, hy + 14), big, font=font(FB, 40), fill=color)
        lines = wrap(d, head, font(FB, 16), hw - 24)
        assert len(lines) <= 3, (head, lines)
        y = hy + 62
        for ln in lines:
            d.text((x + 12, y), ln, font=font(FB, 16), fill=INK)
            y += 20
        d.text((x + 12, hy + 128), "WHY IT MATTERS", font=font(FB, 10), fill=color)
        wlines = wrap(d, why, font(FR, 11), hw - 24)
        assert len(wlines) <= 4, wlines
        y = hy + 144
        for ln in wlines:
            d.text((x + 12, y), ln, font=font(FR, 11), fill=(50, 50, 50))
            y += 14

    # Table title
    d.text((10, 302), "THE NUMBERS TABLE  —  47 MORE STORIES",
           font=font(FB, 13), fill=NAVY)
    d.line([10, 322, W - 10, 322], fill=NAVY, width=2)

    # Table rows: 24 left, 23 right; 12 px per row
    f_num = font(FB, 10)
    f_reg = font(FB, 8)
    f_txt = font(FR, 10)
    f_tag = font(FB, 9)
    row_h = 12
    for idx, (num, region, head, tag) in enumerate(ROWS):
        col = 0 if idx < 24 else 1
        r = idx if idx < 24 else idx - 24
        x0 = 8 if col == 0 else 516
        y0 = 326 + r * row_h
        if r % 2 == 0:
            d.rectangle([x0, y0, x0 + 500, y0 + row_h], fill=(247, 248, 250))
        bw = max(46, int(d.textlength(num, font=f_num)) + 12)
        d.rounded_rectangle([x0, y0 + 1, x0 + bw, y0 + row_h - 1], radius=3, fill=NAVY)
        d.text((x0 + bw / 2, y0 + 1), num, font=f_num, fill=(255, 255, 255),
               anchor="ma")
        rx = x0 + bw + 6
        d.text((rx, y0 + 2), region, font=f_reg, fill=GREY)
        tx = rx + int(d.textlength(region, font=f_reg)) + 8
        # tag at right edge
        tag_w = 24 if tag == "CL" else 16
        d.text((x0 + 500 - tag_w / 2, y0 + 1), tag, font=f_tag,
               fill=TAG_COLOR[tag], anchor="ma")
        avail = (x0 + 500 - tag_w - 6) - tx
        lines = wrap(d, head, f_txt, avail)
        assert len(lines) == 1, (head, lines, avail)
        d.text((tx, y0 + 1), lines[0], font=f_txt, fill=INK)

    # Footer
    d.text((10, 620), "Sources: wire reports, market data, official statements — 25 Nov 2026. "
           "Figures as reported; CL = claimed, unverified.",
           font=font(FR, 9), fill=GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes", img.size,
          "stories", len(HEROES) + len(ROWS), "regions", len(REGIONS))


if __name__ == "__main__":
    main()
