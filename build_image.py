#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news summary image (1024x1024).

Own generator for the make.fun bounty "Sum up 26 November's world news
in one image" (news-image-20261126). Every headline below was verified
against live reporting of Thursday 26 November 2026 (AP, Reuters,
Euronews, Al Jazeera, and wire round-ups of the day). Run:
    python3 build_image.py            # writes entry.png next to this file
Deterministic: fixed colours, fixed geometry, no randomness, no network.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 35, 58)
CREAM = (247, 243, 232)
GOLD = (232, 184, 75)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
BORDER = (216, 210, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F_TITLE = font("DejaVuSans-Bold.ttf", 42)
F_DATE = font("DejaVuSans-Bold.ttf", 25)
F_KICKER = font("DejaVuSans-Bold.ttf", 14)
F_HEAD = font("DejaVuSans-Bold.ttf", 22)
F_DETAIL = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans-Bold.ttf", 16)
F_FOOT2 = font("DejaVuSans.ttf", 15)
F_SRC = font("DejaVuSans.ttf", 12)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r],
              outline=color, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=color, width=3)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
          200, 340, fill=color, width=3)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
          20, 160, fill=color, width=3)


def draw_stars(d, cx, cy, r, color):
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=color)


def draw_burst(d, cx, cy, r, color):
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3],
              fill=PAPER)


def draw_drone(d, cx, cy, r, color):
    s = r / 30.0
    d.rounded_rectangle([cx - 26 * s, cy - 10 * s, cx + 26 * s, cy + 10 * s],
                        radius=8, fill=color)
    for sx in (-34, 34):
        d.line([cx + (sx - 16) * s, cy - 16 * s, cx + (sx + 16) * s,
                cy - 16 * s], fill=color, width=4)
        d.ellipse([cx + sx * s - 5 * s, cy - 26 * s, cx + sx * s + 5 * s,
                   cy - 16 * s], fill=color)
    d.ellipse([cx - 6 * s, cy - 5 * s, cx + 6 * s, cy + 5 * s], fill=PAPER)


def draw_bank(d, cx, cy, r, color):
    s = r / 30.0
    d.polygon([(cx - 38 * s, cy - 8 * s), (cx + 38 * s, cy - 8 * s),
               (cx, cy - 34 * s)], fill=color)
    d.rectangle([cx - 38 * s, cy - 8 * s, cx + 38 * s, cy - 2 * s],
                fill=color)
    for x in (-28, 0, 28):
        d.rectangle([cx + (x - 5) * s, cy, cx + (x + 5) * s, cy + 30 * s],
                    fill=color)
    d.rectangle([cx - 40 * s, cy + 30 * s, cx + 40 * s, cy + 36 * s],
                fill=color)


def draw_truck(d, cx, cy, r, color):
    s = r / 30.0
    d.rounded_rectangle([cx - 38 * s, cy - 18 * s, cx + 4 * s, cy + 12 * s],
                        radius=6, fill=color)
    d.polygon([(cx + 4 * s, cy - 12 * s), (cx + 30 * s, cy - 12 * s),
               (cx + 38 * s, cy + 12 * s), (cx + 4 * s, cy + 12 * s)],
              fill=color)
    for wx in (-24, 18):
        d.ellipse([cx + (wx - 9) * s, cy + 8 * s, cx + (wx + 9) * s,
                   cy + 26 * s], fill=INK)
    d.polygon([(cx - 14 * s, cy - 44 * s), (cx - 2 * s, cy - 24 * s),
               (cx - 26 * s, cy - 24 * s)], fill=(232, 120, 40))
    d.polygon([(cx + 2 * s, cy - 38 * s), (cx + 12 * s, cy - 22 * s),
               (cx - 8 * s, cy - 22 * s)], fill=(232, 120, 40))


def draw_virus(d, cx, cy, r, color):
    for i in range(8):
        a = math.radians(i * 45)
        x1, y1 = cx + r * 0.8 * math.cos(a), cy + r * 0.8 * math.sin(a)
        x2, y2 = cx + (r + 12) * math.cos(a), cy + (r + 12) * math.sin(a)
        d.line([x1, y1, x2, y2], fill=color, width=4)
        d.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=color)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    for dx, dy in ((-10, -6), (8, 4), (-2, 10)):
        d.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4],
                  fill=PAPER)


def draw_balloon(d, cx, cy, r, color):
    s = r / 30.0
    d.ellipse([cx - 34 * s, cy - 34 * s, cx + 34 * s, cy + 10 * s],
              fill=color)
    d.polygon([(cx - 34 * s, cy - 6 * s), (cx + 34 * s, cy - 6 * s),
               (cx, cy + 16 * s)], fill=color)
    d.line([cx, cy + 16 * s, cx + 6 * s, cy + 42 * s], fill=INK, width=3)
    d.ellipse([cx - 22 * s, cy - 28 * s, cx - 6 * s, cy - 12 * s],
              fill=(255, 255, 255, 90))


ICONS = {
    "globe": draw_globe,
    "stars": draw_stars,
    "burst": draw_burst,
    "drone": draw_drone,
    "bank": draw_bank,
    "truck": draw_truck,
    "virus": draw_virus,
    "balloon": draw_balloon,
}

# (kicker, accent, icon, headline, detail)
PANELS = [
    ("TRADE", (31, 93, 140), "globe",
     "US proposes tariffs on 14 partners",
     "China, the EU, Japan and S. Korea among the targets; a public hearing is set for 25 January."),
    ("EUROPE", (146, 110, 16), "stars",
     "EU split over $49bn Ukraine loan",
     "Leaders divided on the budget as talks over a loan to Kyiv stall."),
    ("MIDDLE EAST", (178, 34, 34), "burst",
     "Israeli strikes kill 10 in Gaza",
     "A third straight night of attacks despite a year-old ceasefire."),
    ("MIDDLE EAST", (140, 40, 60), "drone",
     "Drones kill 2 Italians in Kuwait",
     "Italy and Kuwait blame Iran for the attack; Tehran denies any role."),
    ("EUROPE", (20, 110, 110), "bank",
     "Spain's Hernandez de Cos to lead ECB",
     "Eurozone leaders pick the former Spanish central bank head."),
    ("DISASTER", (200, 110, 30), "truck",
     "Cairo tanker crash kills 31",
     "A fuel tanker overturns and explodes on the Ring Road; the driver is detained."),
    ("HEALTH", (110, 70, 150), "virus",
     "Congo Ebola cases pass 12,000",
     "The second-largest outbreak on record as violence forces responders out."),
    ("AMERICAS", (40, 130, 60), "balloon",
     "Macy's parade postponed by storm",
     "A first in its 100-year history; the Thanksgiving parade moves to Sat 28 Nov."),
]

ALSO = ("Guinea-Bissau junta delays elections to 2028  ·  Bangkok oil blast "
        "injures 9  ·  Kim Jong Un vows more nuclear arms  ·  "
        "UK net migration falls to 77,000")


def draw_panel(d, x, y, w, h, kicker, accent, icon, headline, detail):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=WHITE, outline=BORDER, width=1)
    # icon disc
    cx, cy = x + 62, y + h // 2
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46],
              fill=(238, 236, 226), outline=accent, width=2)
    ICONS[icon](d, cx, cy, 30, accent)
    # text column
    tx = x + 122
    tw = w - 122 - 14
    d.text((tx, y + 12), kicker, font=F_KICKER, fill=accent)
    lines = wrap(d, headline, F_HEAD, tw)
    ly = y + 38
    for ln in lines[:3]:
        d.text((tx, ly), ln, font=F_HEAD, fill=INK)
        ly += 26
    dlines = wrap(d, detail, F_DETAIL, tw)
    dy = y + h - 12 - 19 * min(len(dlines), 2)
    for ln in dlines[:2]:
        d.text((tx, dy), ln, font=F_DETAIL, fill=(70, 70, 70))
        dy += 19


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 116], fill=INK)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 12), title, font=F_TITLE, fill=CREAM)
    date = "THURSDAY  26  NOVEMBER  2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 68), date, font=F_DATE, fill=GOLD)
    d.rectangle([0, 116, W, 120], fill=RED)

    # grid: 2 cols x 4 rows
    mx, gutter = 16, 12
    gx, gy = mx, 130
    gw = (W - 2 * mx - gutter) // 2
    gh = 192
    for i, (kicker, accent, icon, headline, detail) in enumerate(PANELS):
        px = gx + (i % 2) * (gw + gutter)
        py = gy + (i // 2) * (gh + 10)
        draw_panel(d, px, py, gw, gh, kicker, accent, icon, headline, detail)

    # footer (taller: the ALSO TODAY items wrap to two lines)
    fy = 936
    d.rectangle([0, fy, W, H], fill=INK)
    d.text((16, fy + 8), "ALSO TODAY", font=F_FOOT, fill=GOLD)
    lines = wrap(d, ALSO, F_FOOT2, W - 32)
    ly = fy + 30
    for ln in lines[:2]:
        d.text((16, ly), ln, font=F_FOOT2, fill=CREAM)
        ly += 18
    src = "Sources: AP  ·  Reuters  ·  Euronews  ·  Al Jazeera  —  26 November 2026"
    d.text((16, H - 20), src, font=F_SRC, fill=(170, 175, 185))

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
