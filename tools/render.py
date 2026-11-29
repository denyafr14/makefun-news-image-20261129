#!/usr/bin/env python3
"""Draw the 29 November 2026 front page: THE WORLD TODAY, 1024x1024.

Runs with the standard library plus Pillow, no network, no randomness:
the same input always writes the same bytes.
Usage: python3 tools/render.py [output-path]   (default: entry.png)
"""
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
RIGHT = W - MARGIN

PAPER = (246, 241, 231)
INK = (25, 25, 25)
RED = (179, 32, 44)
NAVY = (31, 58, 95)
GOLD = (212, 160, 23)
SLATE = (90, 107, 124)
SKY = (207, 224, 234)
GREY = (110, 108, 100)
DUSK = (168, 178, 190)
PALE_YELLOW = (238, 226, 190)

FONT_DIR = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_BLACK = lambda s: font("NotoSerif-Black.ttf", s)
SERIF_BOLD = lambda s: font("NotoSerif-Bold.ttf", s)
SERIF = lambda s: font("NotoSerif-Regular.ttf", s)
SANS_BOLD = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit `width` pixels, word by word."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, lh, fill=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def hrule(draw, y, weight=2, fill=INK, x0=MARGIN, x1=RIGHT):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=fill)


def kicker(draw, x, y, text, size=21):
    draw.text((x, y), text, font=SANS_BOLD(size), fill=RED)
    return y + size + 6


# ---------------------------------------------------------------- illustrations
def spain_panel(draw, x0, y0, x1, y1):
    """Ballot box under a Spanish-flag band, ballot slip coming out."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # flag band: red - gold - red
    band_h = (y1 - y0) // 5
    draw.rectangle([x0, y0, x1, y0 + band_h // 2], fill=RED)
    draw.rectangle([x0, y0 + band_h // 2, x1, y0 + band_h], fill=GOLD)
    draw.rectangle([x0, y0 + band_h, x1, y0 + band_h + band_h // 2], fill=RED)
    # ground
    gy = y1 - 26
    draw.rectangle([x0, gy, x1, y1], fill=(198, 184, 158))
    # ballot box
    bx0, bx1 = x0 + 78, x1 - 78
    by0, by1 = gy - 108, gy
    draw.rectangle([bx0, by0, bx1, by1], fill=NAVY)
    draw.rectangle([bx0 - 8, by0 - 14, bx1 + 8, by0], fill=(24, 44, 74))
    draw.rectangle([bx0 + 52, by0 - 12, bx1 - 52, by0 - 6], fill=(10, 10, 10))
    # ballot slip with a check
    sx0, sy0 = bx0 + 62, by0 - 62
    draw.polygon([(sx0, sy0), (sx0 + 66, sy0 - 10), (sx0 + 76, sy0 + 44),
                  (sx0 + 10, sy0 + 54)], fill=(255, 255, 255),
                 outline=INK)
    draw.line([(sx0 + 18, sy0 + 26), (sx0 + 30, sy0 + 38),
               (sx0 + 58, sy0 + 6)], fill=RED, width=6)


def taiwan_strip(draw, x0, y0, x1, y1):
    """Navy strip: ballot box left, atom badge right, gold sun disc."""
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    draw.ellipse([x0 + 14, y0 + 4, x0 + 92, y0 + 56], fill=GOLD)
    # small ballot box
    draw.rectangle([x0 + 26, y1 - 34, x0 + 86, y1 - 6], fill=(250, 250, 250))
    draw.rectangle([x0 + 20, y1 - 42, x0 + 92, y1 - 34], fill=(230, 230, 230))
    draw.line([(x0 + 46, y1 - 24), (x0 + 54, y1 - 16), (x0 + 70, y1 - 30)],
              fill=RED, width=4)
    # atom: nucleus + two orbits (one flat, one tall)
    cx, cy = x1 - 52, y0 + (y1 - y0) // 2
    draw.ellipse([cx - 34, cy - 13, cx + 34, cy + 13], outline=GOLD, width=3)
    draw.ellipse([cx - 13, cy - 34, cx + 13, cy + 34], outline=GOLD, width=3)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)
    draw.text((x0 + 104, y0 + 14), "11 – 10", font=SANS_BOLD(26),
              fill=(255, 255, 255))


def myanmar_strip(draw, x0, y0, x1, y1):
    """Dusk scene: rooftops and a smoke column, kept abstract and sombre."""
    draw.rectangle([x0, y0, x1, y1], fill=(196, 198, 205))
    gy = y1 - 14
    draw.rectangle([x0, gy, x1, y1], fill=(120, 118, 110))
    # rooftops
    for hx, hw in ((x0 + 8, 120), (x0 + 150, 150), (x0 + 320, 120)):
        draw.polygon([(hx, gy), (hx + hw // 2, gy - 34), (hx + hw, gy)],
                     fill=(74, 74, 84))
    # smoke column, drifting left as it rises
    sx = x0 + 250
    for i, r in enumerate((8, 11, 14)):
        cx = sx - i * 6
        cy = y0 + 44 - i * 16
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 140, 148))


def derrick(draw, x0, y0, x1, y1):
    """Small oil derrick silhouette with two barrels."""
    draw.rectangle([x0, y0, x1, y1], fill=PALE_YELLOW)
    # derrick frame (all strokes kept inside the panel)
    draw.polygon([(x0 + 18, y1 - 8), (x0 + 34, y0 + 10), (x0 + 52, y0 + 10),
                  (x0 + 66, y1 - 8)], outline=INK, width=3)
    draw.line([(x0 + 26, y1 - 30), (x0 + 58, y1 - 30)], fill=INK, width=3)
    draw.line([(x0 + 30, y1 - 52), (x0 + 54, y1 - 52)], fill=INK, width=3)
    draw.line([(x0 + 34, y0 + 10), (x0 + 52, y0 + 26)], fill=INK, width=3)
    draw.line([(x0 + 52, y0 + 10), (x0 + 52, y0 + 26)], fill=INK, width=3)
    # barrels
    for bx in (x1 - 62, x1 - 34):
        draw.rectangle([bx, y1 - 34, bx + 24, y1 - 8], fill=NAVY)
        draw.rectangle([bx, y1 - 26, bx + 24, y1 - 23], fill=GOLD)
        draw.rectangle([bx, y1 - 15, bx + 24, y1 - 12], fill=GOLD)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    hrule(d, 14, 3)
    hrule(d, 20, 1)
    title = "THE WORLD TODAY"
    size = 96
    while d.textlength(title, font=SERIF_BLACK(size)) > RIGHT - MARGIN:
        size -= 2
    tw = d.textlength(title, font=SERIF_BLACK(size))
    d.text(((W - tw) / 2, 26), title, font=SERIF_BLACK(size), fill=INK)
    hrule(d, 128, 2)
    date = "SUNDAY, 29 NOVEMBER 2026"
    dw = d.textlength(date, font=SANS_BOLD(28))
    d.text(((W - dw) / 2, 138), date, font=SANS_BOLD(28), fill=INK)
    hrule(d, 172, 3, fill=RED)

    # ---- lead: Spain votes today
    y = kicker(d, MARGIN, 188, "ELECTION  ·  SPAIN")
    head = "Spain votes today in a snap election"
    y = para(d, MARGIN, y, head, SERIF_BLACK(58), 600, 64)
    deck = ("Polls open 09:00–20:00 as voters choose all 350 Congress seats. "
            "The last polls put the PP ahead of Sánchez's Socialists.")
    y = para(d, MARGIN, y + 6, deck, SERIF(25), 600, 32)
    spain_panel(d, 668, 188, RIGHT, 442)
    nums = "38.7M VOTERS  ·  350 SEATS  ·  176 FOR A MAJORITY  ·  POLLS 09:00–20:00 CET"
    d.text((MARGIN, 456), nums, font=SANS_BOLD(19), fill=RED)
    hrule(d, 492, 2)

    # ---- row 2: Taiwan | Myanmar
    col_w = 464
    x_b = MARGIN + col_w + 24
    y = kicker(d, MARGIN, 506, "ELECTION  ·  TAIWAN")
    y = para(d, MARGIN, y, "KMT takes 11 of 22 as nuclear vote passes",
             SERIF_BOLD(33), col_w, 38)
    y = para(d, MARGIN, y + 4,
             "Confirmed overnight: the opposition keeps Taipei and New Taipei, "
             "the DPP flips Taichung, and nuclear power wins 7.43m to 4.56m.",
             SERIF(21), col_w, 26)
    taiwan_strip(d, MARGIN, 700, MARGIN + col_w, 758)

    y = kicker(d, x_b, 506, "CONFLICT  ·  MYANMAR")
    y = para(d, x_b, y, "Three days of strikes leave 60+ dead",
             SERIF_BOLD(33), col_w, 38)
    y = para(d, x_b, y + 4,
             "A wedding in Moe Bye is hit, 21 killed including five children; "
             "a school and a market are struck too, rescuers say.",
             SERIF(21), col_w, 26)
    myanmar_strip(d, x_b, 700, x_b + col_w, 758)
    hrule(d, 772, 2)

    # ---- row 3: OPEC+ | the day in brief
    y = kicker(d, MARGIN, 786, "ENERGY  ·  OPEC+")
    y = para(d, MARGIN, y, "OPEC+ meets today to set output",
             SERIF_BOLD(28), 380, 30)
    para(d, MARGIN, y + 4,
         "Ministers meet as Brent holds near $95 after its first weekly "
         "gain of the month.",
         SERIF(20), 380, 25)
    derrick(d, 428, 786, 500, 900)

    bx0, bx1 = 524, RIGHT
    d.rectangle([bx0, 786, bx1, 934], outline=INK, width=2)
    d.text((bx0 + 14, 796), "THE DAY IN BRIEF", font=SANS_BOLD(18), fill=RED)
    brief = [
        ("Davis Cup: ", "Spain beat Britain 2-0 in Bologna and reach the final."),
        ("Taiwan: ", "Yunlin is decided by 173 votes."),
        ("Macy's: ", "the 100th parade steps off after a storm delay."),
    ]
    by = 822
    for lead, rest in brief:
        d.rectangle([bx0 + 14, by + 5, bx0 + 22, by + 13], fill=RED)
        lines = wrap(d, lead + rest, SANS(16), bx1 - bx0 - 46)
        para(d, bx0 + 32, by, lead + rest, SANS(16), bx1 - bx0 - 46, 19)
        by += len(lines) * 19 + 8
    hrule(d, 946, 2)

    # ---- markets + footer
    markets = ("MARKETS:  S&P 500 +1.6%  ·  Nasdaq +2.3%  ·  FTSE +0.8%  ·  "
               "Shanghai +3.7%  ·  Brent $95 a barrel")
    d.text((MARGIN, 956), markets, font=SANS_BOLD(19), fill=INK)
    footer = ("Compiled from Reuters, AP, AFP, the CEC and other reporting, "
              "29 November 2026.")
    d.text((MARGIN, 986), footer, font=SANS(14), fill=GREY)

    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, "PNG")
    print(out, img.size, "bytes:", len(open(out, "rb").read()))


if __name__ == "__main__":
    main()
