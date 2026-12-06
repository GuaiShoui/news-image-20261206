#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page.

Local drawing script only (not the submitted entrypoint): it uses
Pillow, which is installed on this machine but NOT in the grader's
plain python3.13 image. The submitted main.py is stdlib-only and
copies the image this script writes. No network, no clock, no
randomness: the news text is embedded below and the output is
byte-identical on every run.

Run:  python3 draw.py
Writes: output/entry.png (1024x1024 PNG)
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.png")

INK = (26, 26, 26)
PAPER = (247, 243, 234)
RED = (178, 34, 34)
MUTED = (90, 86, 78)
RULE = (26, 26, 26)
CARD = (255, 252, 245)
TAG_BG = (178, 34, 34)
TAG_FG = (255, 255, 255)
BLUE = (31, 58, 95)

BASE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped paragraph, return y after the last line."""
    lh = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def headline(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    return para(draw, x, y, text, fnt, max_w, fill=fill, leading=leading)


def tag(draw, x, y, text, fnt):
    w = int(draw.textlength(text, font=fnt)) + 18
    h = fnt.size + 12
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_BG)
    draw.text((x + 9, y + 6), text, font=fnt, fill=TAG_FG)
    return w


LEAD_HEAD = "ISRAEL SAYS IT KILLED HAMAS MILITARY CHIEF IN GAZA"
LEAD_DECK = (
    "Israel announced it has killed the military chief of Hamas in "
    "Gaza, as Russian pressure continues in Ukraine and tensions "
    "rise in Lebanon and Yemen."
)

STORIES = [
    (
        "PAKISTAN",
        "Eight hostages killed in Reko Diq mine attack",
        "Gunmen hit the copper-gold mine in Balochistan, killing "
        "eight and seizing two dozen hostages.",
    ),
    (
        "UNITED STATES",
        "Firing squad executes Fort Hood gunman",
        "Ex-Army Maj. Nidal Hasan was executed at Fort Hood, the "
        "first US military execution since 1961.",
    ),
    (
        "HORMUZ",
        "Iran says five tankers on fire in Hormuz",
        "Iran's Revolutionary Guard said five oil tankers caught "
        "fire and exploded east of the strait.",
    ),
    (
        "UKRAINE",
        "CIA: Putin unlikely to seek peace before spring",
        "CIA Director Ratcliffe said Putin is unlikely to "
        "consider diplomacy before spring 2027.",
    ),
]

BANNER_LINE = "AUSTRALIA  \u2014  Temperatures top 40\u00b0C as bushfire warnings spread"

ALSO = [
    "Zaporizhzhia plant back on the grid, IAEA says",
    "Israel seeks emergency UN meeting on Syria",
    "OpenAI, Anthropic warn of AI encryption flaws",
    "Surfer killed by shark off New South Wales",
    "Under-16 social media ban hits 1.5m accounts",
    "Brazil's Lula undergoes successful surgery",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    right = W - mx

    # ---- Masthead ----
    d.line([(mx, 30), (right, 30)], fill=RULE, width=4)
    d.text((mx, 44), "THE WORLD TODAY", font=F_SERIF(74), fill=INK)
    d.text((mx, 128), "SUNDAY, 6 DECEMBER 2026", font=F_BOLD(26), fill=RED)
    sub = "The day's world news \u2014 in one image"
    sw = d.textlength(sub, font=F_REG(24))
    d.text((right - sw, 132), sub, font=F_REG(24), fill=MUTED)
    d.line([(mx, 172), (right, 172)], fill=RULE, width=4)
    d.line([(mx, 178), (right, 178)], fill=RULE, width=1)

    # ---- Lead story ----
    y = 198
    tag(d, mx, y, "LEAD  \u00b7  GAZA", F_BOLD(20))
    y += 46
    y = headline(d, mx, y, LEAD_HEAD, F_BOLD(38), right - mx, leading=46)
    y += 6
    y = para(d, mx, y, LEAD_DECK, F_REG(22), right - mx, fill=(52, 52, 52))
    y += 12
    d.line([(mx, y), (right, y)], fill=RULE, width=2)
    y += 14

    # ---- Story grid: 2 columns x 2 rows ----
    col_w = (right - mx - 24) // 2
    row_h = 180
    for i, (region, head, deck) in enumerate(STORIES):
        cx = mx + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * row_h
        d.rounded_rectangle([cx, cy, cx + col_w, cy + row_h - 14],
                            radius=6, fill=CARD, outline=(214, 208, 194))
        tx, ty = cx + 16, cy + 12
        tag(d, tx, ty, region, F_BOLD(16))
        ty += 38
        ty = headline(d, tx, ty, head, F_BOLD(23), col_w - 32, leading=28)
        para(d, tx, ty + 4, deck, F_REG(18), col_w - 32, fill=(52, 52, 52),
             leading=22)
    y += 2 * row_h + 2

    # ---- Banner line ----
    d.text((mx, y), BANNER_LINE, font=F_BOLD(21), fill=BLUE)
    y += 34
    d.line([(mx, y), (right, y)], fill=RULE, width=2)
    y += 12

    # ---- Also today ----
    d.text((mx, y), "ALSO TODAY", font=F_BOLD(22), fill=RED)
    y += 32
    half = (right - mx - 24) // 2
    for i, item in enumerate(ALSO):
        cx = mx + (i % 2) * (half + 24)
        cy = y + (i // 2) * 28
        d.text((cx, cy), "\u2022  " + item, font=F_REG(17), fill=INK)
    y += 3 * 28 + 10

    # ---- Footer ----
    d.line([(mx, y), (right, y)], fill=RULE, width=1)
    foot = ("Headlines as reported on 6 December 2026  \u00b7  Sources: AP, Reuters, "
            "The Hindu  \u00b7  Drawn by program \u2014 no photograph")
    d.text((mx, y + 8), foot, font=F_REG(16), fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
