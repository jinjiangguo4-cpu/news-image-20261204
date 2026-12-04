#!/usr/bin/env python3
"""Draw the 4 December 2026 front page: "THE WORLD TODAY".

A broadsheet-style poster, 1024x1024, built entirely with Pillow
drawing primitives. No photos, no third-party artwork: every picture
on the page is a small pictogram drawn here in code.

The five stories and the ticker items come from news reported on
3-4 December 2026 (see PREP-LOG.md for sources). Nothing on the page
is invented: items still due later in the day are labelled as due,
and the Hormuz item is labelled as a claim.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34

PAPER = (247, 242, 230)
INK = (22, 21, 19)
RED = (157, 26, 26)
MUTED = (90, 84, 74)
RULE_LIGHT = (185, 176, 160)
BLUE = (29, 58, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fname, size, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    f = font(fname, size)
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=f) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, fname, size, fill=INK, leading=None):
    """Draw wrapped lines left-aligned; returns the y below the block."""
    f = font(fname, size)
    step = leading if leading is not None else int(size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        y += step
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def pictogram(draw, kind, x, y, s):
    """Draw one small pictogram inside the s-by-s box at (x, y)."""
    if kind == "mall":
        # A damaged shopping mall: cracked roofline, broken windows, smoke.
        bx, by = x + s * 0.08, y + s * 0.42
        bw, bh = s * 0.84, s * 0.48
        draw.rectangle([bx, by, bx + bw, by + bh], outline=INK, width=3)
        roof = [(bx, by), (bx + bw * 0.25, by - s * 0.14),
                (bx + bw * 0.45, by - s * 0.04),
                (bx + bw * 0.68, by - s * 0.16), (bx + bw, by)]
        draw.line(roof, fill=INK, width=3, joint="curve")
        for i in range(3):
            wx = bx + bw * (0.14 + i * 0.3)
            draw.rectangle([wx, by + bh * 0.25, wx + bw * 0.14,
                            by + bh * 0.62], outline=INK, width=2)
        draw.line([(bx + bw * 0.52, by + bh * 0.25),
                   (bx + bw * 0.66, by + bh * 0.62)], fill=RED, width=3)
        for cx, cy, r in [(0.3, 0.16, 0.07), (0.48, 0.08, 0.09),
                          (0.66, 0.15, 0.06)]:
            draw.ellipse([x + s * (cx - r), y + s * (cy - r),
                          x + s * (cx + r), y + s * (cy + r)],
                         outline=MUTED, width=2)
    elif kind == "train":
        # Front of a train with rails.
        bx, by = x + s * 0.18, y + s * 0.14
        bw, bh = s * 0.64, s * 0.56
        draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8,
                               outline=INK, width=3)
        draw.rectangle([bx + bw * 0.14, by + bh * 0.16,
                        bx + bw * 0.86, by + bh * 0.48],
                       outline=INK, width=2)
        draw.line([(bx + bw * 0.5, by + bh * 0.16),
                   (bx + bw * 0.5, by + bh * 0.48)], fill=INK, width=2)
        for cx in (0.32, 0.68):
            draw.ellipse([bx + bw * (cx - 0.09), by + bh * 0.66,
                          bx + bw * (cx + 0.09), by + bh * 0.84],
                         outline=INK, width=2)
        for rx in (0.1, 0.9):
            draw.line([(x + s * rx, by + bh + 4),
                       (x + s * (rx + 0.06 if rx < 0.5 else rx - 0.06),
                        y + s * 0.95)], fill=INK, width=2)
    elif kind == "chip":
        # An AI chip: square die, pins on four sides.
        c = s * 0.5
        draw.rectangle([x + s * 0.28, y + s * 0.28,
                        x + s * 0.72, y + s * 0.72],
                       outline=INK, width=3)
        draw.rectangle([x + s * 0.4, y + s * 0.4,
                        x + s * 0.6, y + s * 0.6], fill=RED)
        for i in range(3):
            t = 0.32 + i * 0.18
            draw.line([(x + s * t, y + s * 0.12), (x + s * t, y + s * 0.28)],
                      fill=INK, width=2)
            draw.line([(x + s * t, y + s * 0.72), (x + s * t, y + s * 0.88)],
                      fill=INK, width=2)
            draw.line([(x + s * 0.12, y + s * t), (x + s * 0.28, y + s * t)],
                      fill=INK, width=2)
            draw.line([(x + s * 0.72, y + s * t), (x + s * 0.88, y + s * t)],
                      fill=INK, width=2)
        draw.ellipse([x + c - 3, y + c - 3, x + c + 3, y + c + 3],
                     fill=PAPER)
    elif kind == "dome":
        # A parliament dome on columns.
        cx = x + s * 0.5
        draw.pieslice([x + s * 0.22, y + s * 0.08, x + s * 0.78,
                       y + s * 0.64], start=180, end=360,
                      outline=INK, width=3)
        draw.line([(cx, y + s * 0.02), (cx, y + s * 0.08)], fill=INK,
                  width=3)
        draw.ellipse([cx - 4, y + s * 0.0, cx + 4, y + s * 0.06],
                     fill=RED)
        for i in range(4):
            px = x + s * (0.2 + i * 0.2)
            draw.line([(px, y + s * 0.62), (px, y + s * 0.86)],
                      fill=INK, width=3)
        draw.line([(x + s * 0.12, y + s * 0.88),
                   (x + s * 0.88, y + s * 0.88)], fill=INK, width=3)
    elif kind == "sun":
        # Sun over waves: the El Nino story.
        cx, cy, r = x + s * 0.5, y + s * 0.32, s * 0.17
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
        for k in range(8):
            ang = math.pi * k / 4.0
            x0 = cx + math.cos(ang) * (r + 4)
            y0 = cy + math.sin(ang) * (r + 4)
            x1 = cx + math.cos(ang) * (r + s * 0.12)
            y1 = cy + math.sin(ang) * (r + s * 0.12)
            draw.line([(x0, y0), (x1, y1)], fill=RED, width=3)
        for row, yy in enumerate((0.66, 0.78, 0.9)):
            pts = []
            for step in range(9):
                px = x + s * 0.08 + step * s * 0.105
                py = y + s * yy + (6 if step % 2 else -6)
                pts.append((px, py))
            draw.line(pts, fill=BLUE, width=3, joint="curve")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    inner_l, inner_r = MARGIN, W - MARGIN

    # Outer frame.
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=3)

    # Masthead.
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 80)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 34), title, font=tf, fill=INK)
    rule(d, inner_l, inner_r, 132, width=2)
    rule(d, inner_l, inner_r, 139, width=5)

    # Dateline strip: the date, named in large type.
    d.rectangle([inner_l, 148, inner_r, 196], fill=RED)
    date = "FRIDAY, 4 DECEMBER 2026"
    df = font(SANS_B, 33)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 152), date, font=df, fill=(255, 255, 255))
    tag = "FIVE STORIES FROM FIVE CORNERS OF THE WORLD"
    tagf = font(SANS_B, 17)
    tagw = d.textlength(tag, font=tagf)
    d.text(((W - tagw) / 2, 206), tag, font=tagf, fill=MUTED)

    y = 232
    # ---- Lead story: Kyiv mall strike. ----
    d.text((inner_l, y), "KYIV  ·  UKRAINE", font=font(SANS_B, 21),
           fill=RED)
    y += 30
    lead_head = wrap(d, "KYIV MALL HIT \u2014 FOUR KILLED",
                     SERIF_B, 44, 668)
    y = draw_lines(d, lead_head, inner_l, y, SERIF_B, 44, leading=52)
    y += 6
    sub = "Third straight day of daytime strikes on the capital"
    d.text((inner_l, y), sub, font=font(SANS, 20), fill=MUTED)
    y += 32
    lead_blurb = wrap(
        d,
        "A Russian missile struck the roof of the Oasis mall in "
        "Obolon. Four people were killed and 12 wounded; 24 had "
        "been killed the day before.",
        SANS, 20, 668)
    y = draw_lines(d, lead_blurb, inner_l, y, SANS, 20, leading=25)
    # Lead pictogram, framed, to the right of the lead text.
    px0, py0, px1, py1 = 726, 232, inner_r, 452
    d.rectangle([px0, py0, px1, py1], outline=INK, width=2)
    # Draw the pictogram in the upper part only, so the caption
    # below it has its own clear strip.
    pictogram(d, "mall", px0 + 34, py0 + 8, 180)
    cap = "THE OASIS MALL, OBOLON"
    capf = font(SANS_B, 14)
    capw = d.textlength(cap, font=capf)
    d.text((px0 + (px1 - px0 - capw) / 2, py1 - 24), cap,
           font=capf, fill=MUTED)
    y = max(y, py1) + 10
    rule(d, inner_l, inner_r, y, width=2)
    y += 16
    return img, d, y


STORIES = [
    ("PYONGYANG  ·  BEIJING", "train",
     "KIM HEADS HOME AFTER HISTORIC CHINA VISIT",
     "Kim Jong Un crossed back into North Korea at dawn, ending "
     "the first state visit to China by a North Korean leader "
     "since 1982."),
    ("WASHINGTON  ·  TECH", "chip",
     "HUANG GRILLED OVER SMUGGLED AI CHIPS",
     "Nvidia chief Jensen Huang admitted under oath that "
     "computers carrying Nvidia chips are being smuggled to "
     "China, after three hours of Senate questioning."),
    ("NEW DELHI  ·  INDIA", "dome",
     "INDIA PASSES WOMEN'S-QUOTA BILLS",
     "Parliament cleared three bills tying a 33% women's quota "
     "to a fresh delimitation; the Lok Sabha grows to 850 seats."),
    ("GENEVA  ·  CLIMATE", "sun",
     "STRONGEST EL NI\u00d1O ON RECORD, WARNS UN",
     "The UN weather agency warns the 2026\u201327 El Ni\u00f1o is "
     "the strongest since records began in 1950 and will peak "
     "in December or January."),
]

TICKER = (
    "ALSO TODAY:  U.S. jobs report due 8:30am ET (about 92,000 "
    "hires expected)  \u00b7  RBI rate decision due 10am IST  "
    "\u00b7  Iran claims another tanker hit a mine in the Strait "
    "of Hormuz \u2014 claim uncorroborated"
)


def draw_story(d, x, y, width, kicker, pic, headline, blurb):
    """One grid cell: kicker, headline, blurb with a pictogram."""
    d.text((x, y), kicker, font=font(SANS_B, 17), fill=RED)
    y += 26
    head = wrap(d, headline, SERIF_B, 24, width)
    y = draw_lines(d, head, x, y, SERIF_B, 24, leading=30)
    y += 6
    pic_size = 84
    blurb_w = width - pic_size - 12
    lines = wrap(d, blurb, SANS, 16, blurb_w)
    by = draw_lines(d, lines, x, y, SANS, 16, leading=21)
    d.rectangle([x + width - pic_size, y, x + width, y + pic_size],
                outline=INK, width=2)
    pictogram(d, pic, x + width - pic_size + 4, y + 4, pic_size - 8)
    return max(by, y + pic_size)


def finish(img, d, y):
    inner_l, inner_r = MARGIN, W - MARGIN
    col_w = (inner_r - inner_l - 24) // 2
    row_y = y
    for i, (kicker, pic, headline, blurb) in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = inner_l + col * (col_w + 24)
        cy = row_y + row * 176
        draw_story(d, x, cy, col_w, kicker, pic, headline, blurb)
    y = row_y + 2 * 176 - 8

    # Ticker strip: the day's unfinished business, labelled as due.
    d.rectangle([inner_l, y, inner_r, y + 74], fill=INK)
    tick = wrap(d, TICKER, SANS_B, 18, inner_r - inner_l - 36)
    ty = y + 10
    for line in tick:
        d.text((inner_l + 18, ty), line, font=font(SANS_B, 18),
               fill=(255, 255, 255))
        ty += 24
    y += 74 + 14

    # Footer: the date named a second time, in large type.
    foot = "FRIDAY 4 DECEMBER 2026  \u00b7  THE WORLD TODAY"
    ff = font(SERIF_B, 26)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, y), foot, font=ff, fill=INK)
    y += 40
    print("poster bottom edge y =", y)
    return y


if __name__ == "__main__":
    image, draw, start_y = build()
    finish(image, draw, start_y)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    image.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")
