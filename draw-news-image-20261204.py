#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024) for
make.fun news-image-20261204. Fresh layout for this day: crimson
masthead, six numbered story cards in a 2x3 grid, each with a small
flat icon, a headline and a short standfirst. Every fact was checked
against wire reports first published on 4 December 2026 (Asia time)
or that day in another time zone: the pardons were signed on
Thursday 3 December in Washington, which is Friday 4 December in
Beijing; the Nobel reaction, the Hasina delay, the Nepal toll and
the Venezuela IMF item were all first reported on 4 December."""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (24, 24, 30)
CRIMSON = (139, 21, 36)
GOLD = (196, 154, 44)
GREY = (98, 96, 102)
CARD = (255, 255, 255)
BORDER = (214, 208, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 50)
F_DATE = font("DejaVuSans-Bold.ttf", 23)
F_NUM = font("DejaVuSerif-Bold.ttf", 30)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 26)
F_BODY = font("DejaVuSans.ttf", 18)
F_FOOT = font("DejaVuSans.ttf", 17)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(cx, cy, r, colour, rot=-90):
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=colour)


# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=CRIMSON)
d.text((30, 20), "THE DAY IN THE WORLD", font=F_TITLE, fill=(255, 255, 255))
d.text((30, 96), "FRIDAY  ·  4 DECEMBER 2026", font=F_DATE, fill=GOLD)
d.text((W - 30, 96), "SIX STORIES", font=F_DATE, fill=(255, 255, 255), anchor="ra")
d.rectangle([0, 148, W, 152], fill=GOLD)

# ---------- story cards ----------
# (number, kicker, accent, headline, standfirst, icon key)
STORIES = [
    ("1", "WASHINGTON", CRIMSON, "Trump signs 63 pardons",
     "The president grants 63 pardons and commutations in one day, "
     "his biggest clemency batch of the second term.",
     "seal"),
    ("2", "SANTA CLARA", (16, 110, 60), "Nvidia chief grilled in Senate",
     "Jensen Huang faces a public grilling from US senators of both "
     "parties over an affair scandal engulfing the chip giant.",
     "chip"),
    ("3", "OSLO", (150, 110, 20), "Trump cheers Nobel chair ouster",
     "Trump says the Nobel chair losing a second term proves the "
     "Peace Prize is \u201cpolitically controlled\u201d.",
     "medal"),
    ("4", "DHAKA", (20, 80, 140), "Hasina puts off return home",
     "Exiled former PM Sheikh Hasina postpones her planned 16 "
     "December return to Bangladesh, citing threats and fears of "
     "sabotage.",
     "plane"),
    ("5", "KATHMANDU", (10, 100, 140), "Nepal flood toll jumps to 5,366",
     "Nepal declares 3,915 people missing in August\u2019s flash floods "
     "dead, lifting the disaster\u2019s toll to 5,366.",
     "flood"),
    ("6", "CARACAS", (110, 60, 130), "Venezuela to join IMF review",
     "Venezuela will take part in the IMF\u2019s Article IV review "
     "by mid-2027, an official says, a step back towards the "
     "global lender.",
     "coin"),
]

MARGIN, GAP = 24, 16
CW = (W - 2 * MARGIN - GAP) // 2
CH = 250
TOP = 170


def draw_icon(key, x0, y0, w, h, accent):
    """Small flat icon in a tinted square."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(238, 234, 224))
    cx, cy = x0 + w // 2, y0 + h // 2
    if key == "seal":
        d.ellipse([cx - 26, cy - 30, cx + 26, cy + 22], fill=GOLD)
        d.ellipse([cx - 17, cy - 21, cx + 17, cy + 13], outline=(255, 255, 255), width=3)
        star(cx, cy - 4, 11, (255, 255, 255))
        d.polygon([(cx - 14, cy + 16), (cx - 20, cy + 42), (cx - 6, cy + 34)], fill=CRIMSON)
        d.polygon([(cx + 14, cy + 16), (cx + 20, cy + 42), (cx + 6, cy + 34)], fill=CRIMSON)
    elif key == "chip":
        d.rectangle([cx - 24, cy - 24, cx + 24, cy + 24], fill=(30, 30, 38))
        d.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], outline=GOLD, width=3)
        for xx in (cx - 16, cx, cx + 16):
            d.line([xx, cy - 32, xx, cy - 24], fill=(30, 30, 38), width=4)
            d.line([xx, cy + 24, xx, cy + 32], fill=(30, 30, 38), width=4)
        for yy in (cy - 16, cy, cy + 16):
            d.line([cx - 32, yy, cx - 24, yy], fill=(30, 30, 38), width=4)
            d.line([cx + 24, yy, cx + 32, yy], fill=(30, 30, 38), width=4)
    elif key == "medal":
        d.ellipse([cx - 25, cy - 25, cx + 25, cy + 25], fill=GOLD)
        d.ellipse([cx - 25, cy - 25, cx + 25, cy + 25], outline=(150, 110, 20), width=3)
        star(cx, cy, 15, (255, 255, 255))
        d.polygon([(cx - 12, cy + 22), (cx - 18, cy + 42), (cx - 4, cy + 34)], fill=CRIMSON)
        d.polygon([(cx + 12, cy + 22), (cx + 18, cy + 42), (cx + 4, cy + 34)], fill=CRIMSON)
    elif key == "plane":
        d.polygon([(x0 + 8, cy + 6), (x0 + w - 8, cy - 14), (x0 + w - 8, cy - 2),
                   (x0 + 40, cy + 12)], fill=accent)
        d.polygon([(cx - 4, cy - 16), (cx + 14, cy + 4), (cx + 2, cy + 6)], fill=accent)
        d.polygon([(cx - 8, cy + 12), (cx + 6, cy + 26), (cx - 2, cy + 26)], fill=accent)
        d.line([x0 + 10, y0 + h - 12, x0 + w - 10, y0 + h - 12], fill=GREY, width=3)
    elif key == "flood":
        d.polygon([(x0 + 10, y0 + h - 18), (cx - 6, y0 + 14), (cx + 22, y0 + h - 18)],
                  fill=(120, 130, 150))
        d.polygon([(cx - 2, y0 + h - 18), (cx + 18, y0 + 30), (cx + 44, y0 + h - 18)],
                  fill=(150, 158, 175))
        for wy in (y0 + h - 26, y0 + h - 14):
            for k in range(4):
                wx = x0 + 8 + k * 20
                d.arc([wx, wy, wx + 20, wy + 16], 0, 180, fill=(10, 100, 140), width=4)
    elif key == "coin":
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=GOLD)
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(150, 110, 20), width=3)
        d.text((cx, cy), "$", font=font("DejaVuSans-Bold.ttf", 34),
               fill=(255, 255, 255), anchor="mm")


for i, (num, kicker, accent, head, body, key) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MARGIN + col * (CW + GAP)
    y0 = TOP + row * (CH + GAP)
    d.rectangle([x0, y0, x0 + CW, y0 + CH], fill=CARD, outline=BORDER, width=2)
    d.rectangle([x0, y0, x0 + 6, y0 + CH], fill=accent)
    d.text((x0 + 20, y0 + 14), num, font=F_NUM, fill=accent)
    d.text((x0 + 52, y0 + 22), kicker, font=F_KICK, fill=accent)
    draw_icon(key, x0 + 20, y0 + 62, 84, 84, accent)
    tx = x0 + 120
    for j, line in enumerate(wrap(head, F_HEAD, CW - 138)):
        d.text((tx, y0 + 62 + j * 31), line, font=F_HEAD, fill=INK)
    by = y0 + 162
    for j, line in enumerate(wrap(body, F_BODY, CW - 40)[:3]):
        d.text((x0 + 20, by + j * 24), line, font=F_BODY, fill=(62, 62, 70))

# ---------- footer ----------
fy = TOP + 3 * CH + 2 * GAP + 10
d.rectangle([MARGIN, fy, W - MARGIN, fy + 3], fill=GOLD)
d.text((W // 2, fy + 14),
       "Six stories that defined 4 December 2026 \u2014 Washington \u00b7 Oslo \u00b7 Dhaka \u00b7 Kathmandu \u00b7 Caracas",
       font=F_FOOT, fill=GREY, anchor="ma")

OUT = "/home/hatch/workspace/make-fun/news-image-20261204-entry/entry.png"
img.save(OUT, optimize=True)
import os

print("saved", os.path.getsize(OUT), "bytes")
