#!/usr/bin/env python3
"""Draw the entry poster for make.fun's news-image-20261204 bounty.

"The World Today" — a broadsheet front page summing up the world news of
Friday 4 December 2026 in one 1024x1024 image. Rendered with Pillow at
build time; the shipped entry.png is what main.py copies to /output.

Stories (all reported on 3–4 December 2026; sources in PREP-LOG.md):
  1. Russian missile hits the Oasis mall in Kyiv — 4 killed, 12 wounded,
     on the third straight day of daytime strikes (AP / Reuters).
  2. Kim Jong Un crosses back into North Korea at dawn on Friday 4 Dec,
     ending the first state visit to China by a North Korean leader
     since 1982 (Reuters, KCNA).
  3. Nvidia chief Jensen Huang grilled for three hours by the US Senate
     Banking Committee over AI chips smuggled to China; admits under oath
     that computers carrying Nvidia chips are being smuggled (Reuters,
     WSJ, TechCrunch).
  4. India's Parliament clears three bills tying a 33% women's quota to
     a fresh delimitation; Lok Sabha to grow to 850 seats (The Hindu
     BusinessLine, Informist).
  5. WMO warns the 2026-27 El Nino is the strongest since records began
     in 1950, set to peak in December or January (WMO / UN News, Le Monde).

Layout: same broadsheet grid as the 3 December edition (masthead,
dateline, full-width lead, two 2-column rows, ticker strip, footer).
Every headline line is fitted to its column width, blurbs are kept short,
and the whole page is budgeted to end above y=1000.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (248, 244, 234)
INK = (20, 18, 14)
SOFT = (74, 68, 56)
RED = (178, 32, 44)
NAVY = (16, 28, 54)
SLATE = (52, 74, 94)

F = "/usr/share/fonts/truetype/noto/"
SERIF_BLACK = F + "NotoSerifDisplay-Black.ttf"
SERIF_REG = F + "NotoSerif-Regular.ttf"
SANS_XBOLD = F + "NotoSansDisplay-ExtraBold.ttf"
SANS_BOLD = F + "NotoSansDisplay-Bold.ttf"
SANS_SEMI = F + "NotoSans-SemiBold.ttf"
COND_XBOLD = F + "NotoSansDisplay-CondensedExtraBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, max_w, start, min_size=10):
    """Largest size <= start at which text fits max_w."""
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, min_size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured width."""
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


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def icon_mall(draw, x, y):
    """Damaged shopping mall: broken roofline, smoke, cracked glass."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=NAVY)
    bx, by = x + 16, y + 26
    draw.rectangle([bx, by, bx + 100, y + h - 6], fill=(238, 242, 246))
    draw.polygon([(bx, by), (bx + 30, by - 12), (bx + 58, by),
                  (bx + 100, by - 6), (bx + 100, by), (bx, by)],
                 fill=(178, 32, 44))
    for i in range(4):
        wx = bx + 8 + i * 24
        draw.rectangle([wx, by + 10, wx + 16, by + 26], fill=(52, 74, 94))
    draw.line([bx + 34, by + 10, bx + 42, by + 26], fill=(238, 242, 246), width=2)
    draw.line([bx + 58, by + 10, bx + 50, by + 26], fill=(238, 242, 246), width=2)
    for cx, cy, r in [(x + 112, y + 10, 7), (x + 120, y + 18, 5), (x + 106, y + 18, 4)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 205, 210))


def icon_train(draw, x, y):
    """Front of a train on rails, with a small red star."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=SLATE)
    draw.rounded_rectangle([x + 34, y + 8, x + 98, y + 48], 6, fill=(238, 242, 246))
    draw.rectangle([x + 40, y + 14, x + 92, y + 28], fill=(52, 74, 94))
    draw.line([x + 66, y + 14, x + 66, y + 28], fill=(238, 242, 246), width=2)
    star(draw, x + 66, y + 40, 6, (178, 32, 44))
    draw.line([x + 10, y + 54, x + 122, y + 54], fill=(200, 205, 210), width=3)
    for tx in (44, 66, 88):
        draw.line([tx, y + 50, tx, y + 58], fill=(200, 205, 210), width=2)


def icon_chip(draw, x, y):
    """A computer chip with pins on a navy chip."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=NAVY)
    cx, cy = x + w / 2, y + h / 2
    for i in range(5):
        px = cx - 18 + i * 9
        draw.line([px, cy - 20, px, cy - 12], fill=(255, 236, 190), width=3)
        draw.line([px, cy + 12, px, cy + 20], fill=(255, 236, 190), width=3)
    for j in range(3):
        py = cy - 8 + j * 8
        draw.line([cx - 26, py, cx - 18, py], fill=(255, 236, 190), width=3)
        draw.line([cx + 18, py, cx + 26, py], fill=(255, 236, 190), width=3)
    draw.rectangle([cx - 18, cy - 12, cx + 18, cy + 12], fill=(255, 236, 190))
    draw.rectangle([cx - 11, cy - 6, cx + 11, cy + 6], fill=NAVY)
    lab = font(SANS_BOLD, 9)
    lw = draw.textlength("AI", font=lab)
    draw.text((cx - lw / 2, cy - 5), "AI", font=lab, fill=(255, 236, 190))


def icon_parliament(draw, x, y):
    """Parliament dome on columns."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=SLATE)
    cx = x + w / 2
    draw.pieslice([cx - 22, y + 6, cx + 22, y + 34], 180, 360, fill=(238, 242, 246))
    draw.rectangle([cx - 24, y + 20, cx + 24, y + 24], fill=(238, 242, 246))
    for i in range(5):
        px = cx - 26 + i * 13
        draw.rectangle([px, y + 26, px + 6, y + 48], fill=(238, 242, 246))
    draw.rectangle([cx - 32, y + 50, cx + 32, y + 55], fill=(238, 242, 246))
    draw.line([cx, y + 2, cx, y + 8], fill=(255, 236, 190), width=3)
    draw.ellipse([cx - 2, y + 1, cx + 2, y + 5], fill=(255, 236, 190))


def icon_sunwaves(draw, x, y):
    """Blazing sun over rising waves — record El Nino heat."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=(178, 32, 44))
    cx, cy = x + w / 2, y + 22
    for i in range(8):
        ang = i * math.pi / 4
        x1, y1 = cx + 15 * math.cos(ang), cy + 15 * math.sin(ang)
        x2, y2 = cx + 21 * math.cos(ang), cy + 21 * math.sin(ang)
        draw.line([x1, y1, x2, y2], fill=(255, 236, 190), width=3)
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 236, 190))
    for k, yy in enumerate((44, 52)):
        pts = []
        for i in range(41):
            px = x + 10 + i * (w - 20) / 40
            py = y + yy + 3.2 * math.sin(i / 40 * math.pi * 3 + k)
            pts.append((px, py))
        draw.line(pts, fill=(140, 200, 245), width=3)


def headlines(draw, x, y, w, lines, max_size):
    """Condensed-bold headlines, each line fitted to the column."""
    cy = y
    for line in lines:
        f = fit(draw, line, COND_XBOLD, w, max_size, min_size=20)
        draw.text((x, cy), line, font=f, fill=INK)
        cy += int(f.size * 1.05)
    return cy


def blurb(draw, x, y, w, text, size):
    f = font(SERIF_REG, size)
    cy = y
    for line in wrap(draw, text, f, w):
        draw.text((x, cy), line, font=f, fill=SOFT)
        cy += int(size * 1.32)
    return cy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 46
    CW = W - 2 * M
    colw = (CW - 36) // 2
    x2 = M + colw + 36

    # Outer frame: double rule, like a newspaper plate.
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=3)
    d.rectangle([22, 22, W - 22, H - 22], outline=INK, width=1)

    # Masthead
    mf = fit(d, "THE WORLD TODAY", SERIF_BLACK, CW, 96)
    tw = d.textlength("THE WORLD TODAY", font=mf)
    d.text(((W - tw) / 2, 24), "THE WORLD TODAY", font=mf, fill=INK)

    # Dateline bar
    y = 124
    d.line([M, y, W - M, y], fill=INK, width=5)
    date = "FRIDAY · 4 DECEMBER 2026"
    df = fit(d, date, SANS_XBOLD, CW, 42)
    tw = d.textlength(date, font=df)
    d.text(((W - tw) / 2, y + 10), date, font=df, fill=RED)
    y += 56
    d.line([M, y, W - M, y], fill=INK, width=2)

    # Lead story — Kyiv mall strike
    y += 10
    kf = font(SANS_BOLD, 26)
    chip_w = d.textlength("EUROPE · KYIV", font=kf) + 28
    d.rectangle([M, y, M + chip_w, y + 40], fill=RED)
    d.text((M + 14, y + 6), "EUROPE · KYIV", font=kf, fill=(255, 255, 255))
    tag = "THE LEAD STORY"
    tf = font(SANS_SEMI, 24)
    d.text((W - M - d.textlength(tag, font=tf), y + 8), tag, font=tf, fill=SOFT)
    y += 40
    # Fit to the LONGER lead line so neither line can run past the frame.
    hf = fit(d, "THIRD DAY OF DAYTIME STRIKES", SERIF_BLACK, CW, 56)
    for line in ["KYIV MALL HIT — 4 KILLED", "THIRD DAY OF DAYTIME STRIKES"]:
        d.text((M, y), line, font=hf, fill=INK)
        y += int(hf.size * 1.06)
    y += 2
    y = blurb(d, M, y, CW,
              "A Russian missile hits the roof of the Oasis mall in Obolon. Four killed "
              "and 12 wounded — a day after strikes killed 24 across Ukraine.", 23)
    y += 4
    d.line([M, y, W - M, y], fill=INK, width=4)
    d.line([M, y + 7, W - M, y + 7], fill=INK, width=1)
    y += 8

    # Row 2 — Kim returns home | Huang grilled (icon + kicker, 2-line headlines)
    row2_y = y
    for x, kick, icon in [(M, "ASIA · PYONGYANG", icon_train),
                          (x2, "AMERICAS · WASHINGTON", icon_chip)]:
        icon(d, x, row2_y)
        d.text((x + 148, row2_y + 8), kick, font=font(SANS_BOLD, 25), fill=RED)
    y = row2_y + 60
    end_a = headlines(d, M, y, colw, ["KIM HEADS HOME AFTER", "HISTORIC CHINA VISIT"], 36)
    end_b = headlines(d, x2, y, colw, ["HUANG GRILLED OVER", "SMUGGLED AI CHIPS"], 36)
    y = max(end_a, end_b) + 2
    end_a = blurb(d, M, y, colw,
                  "Kim Jong Un crosses back into North Korea at dawn on Friday, ending "
                  "the first state visit to China by a North Korean leader since 1982.", 21)
    end_b = blurb(d, x2, y, colw,
                  "Nvidia chief Jensen Huang faces three hours of bipartisan Senate "
                  "grilling — and admits under oath that computers carrying his chips "
                  "are being smuggled to China.", 21)
    y = max(end_a, end_b) + 4
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 6

    # Row 3 — India quota | El Nino (icon + kicker, 2-line headlines)
    row3_y = y
    for x, kick, icon in [(M, "ASIA · NEW DELHI", icon_parliament),
                          (x2, "CLIMATE · GENEVA", icon_sunwaves)]:
        icon(d, x, row3_y)
        d.text((x + 148, row3_y + 8), kick, font=font(SANS_BOLD, 25), fill=RED)
    y = row3_y + 60
    end_c = headlines(d, M, y, colw, ["INDIA PASSES WOMEN'S", "QUOTA — 850-SEAT HOUSE"], 36)
    end_e = headlines(d, x2, y, colw, ["STRONGEST EL NIÑO", "ON RECORD, WARNS UN"], 36)
    y = max(end_c, end_e) + 2
    end_c = blurb(d, M, y, colw,
                  "Parliament clears three bills tying a 33% women's quota to a fresh "
                  "delimitation: the Lok Sabha grows to 850 seats. Half the states "
                  "must still ratify it.", 21)
    end_e = blurb(d, x2, y, colw,
                  "The UN weather agency warns the 2026–27 El Niño is the strongest "
                  "since records began in 1950 and will peak in December or January.", 21)
    y = max(end_c, end_e) + 6

    # Ticker strip — stories due later on Friday 4 December
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 6
    tick = ("ALSO TODAY:  US jobs report due 8:30am ET  ·  RBI rate decision due "
            "10am IST  ·  Iran claims another tanker hit a mine in Hormuz")
    tf2 = fit(d, tick, SANS_SEMI, CW, 19)
    d.text((M, y), tick, font=tf2, fill=INK)
    y += int(tf2.size * 1.3) + 2

    # Footer
    d.line([M, y, W - M, y], fill=INK, width=2)
    foot = "FIVE STORIES · FIVE REGIONS · ONE DAY — FRIDAY 4 DECEMBER 2026"
    ff = fit(d, foot, SANS_BOLD, CW, 21)
    tw = d.textlength(foot, font=ff)
    d.text(((W - tw) / 2, y + 4), foot, font=ff, fill=INK)
    print("final cursor y =", y + 36)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
