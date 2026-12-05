#!/usr/bin/env python3
"""World News front page — Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page summarising four world news
stories from 5 December 2026 in a 2x2 grid under a masthead header.

Deterministic: no network, no clock, no randomness. Running the script
twice produces byte-identical PNG output. Works on Python 3.12 and 3.13
with Pillow installed; uses only the standard library plus Pillow.

Usage:
    python3 main.py

Writes /output/entry.png (creates /output if needed) with mode 0644.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT_PATH = "/output/entry.png"

PAPER = (247, 243, 234)      # warm newsprint
INK = (24, 24, 24)           # near-black ink
RULE = (24, 24, 24)
MUTED = (90, 86, 78)
ACCENT_RED = (178, 34, 34)
ACCENT_BLUE = (31, 78, 121)
ACCENT_GREEN = (34, 120, 74)
ACCENT_GOLD = (176, 132, 26)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines fitting max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_width, text, fnt, fill, leading):
    lines = wrap(draw, text, fnt, max_width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def burst(draw, cx, cy, r_outer, r_inner, points, fill):
    """Starburst polygon centred at (cx, cy)."""
    import math
    pts = []
    for i in range(points * 2):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def panel_lebanon(draw, box):
    x0, y0, x1, y1 = box
    # sky band + ground
    draw.rectangle([x0, y0, x1, y0 + 118], fill=(232, 222, 205))
    draw.rectangle([x0, y0 + 118, x1, y1], fill=(214, 200, 174))
    # explosion burst
    burst(draw, x0 + 110, y0 + 58, 52, 25, 12, ACCENT_RED)
    burst(draw, x0 + 110, y0 + 58, 33, 17, 10, (232, 150, 40))
    draw.ellipse([x0 + 94, y0 + 42, x0 + 126, y0 + 74], fill=(247, 243, 234))
    # shield (soldier protection)
    draw.polygon([(x0 + 250, y0 + 18), (x0 + 318, y0 + 18),
                  (x0 + 318, y0 + 78), (x0 + 284, y0 + 112),
                  (x0 + 250, y0 + 78)], fill=ACCENT_BLUE)
    draw.polygon([(x0 + 261, y0 + 30), (x0 + 307, y0 + 30),
                  (x0 + 307, y0 + 72), (x0 + 284, y0 + 94),
                  (x0 + 261, y0 + 72)], outline=(247, 243, 234), width=3)
    # barricade stripes
    for i in range(5):
        bx = x0 + 30 + i * 62
        draw.polygon([(bx, y0 + 128), (bx + 30, y0 + 128),
                      (bx + 62, y0 + 154), (bx + 32, y0 + 154)],
                     fill=(24, 24, 24) if i % 2 == 0 else (232, 150, 40))
    draw.rectangle([x0 + 30, y0 + 128, x0 + 330, y0 + 134], outline=INK, width=2)
    draw.rectangle([x0 + 30, y0 + 150, x0 + 330, y0 + 156], outline=INK, width=2)


def panel_markets(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=(235, 240, 244))
    # falling chart
    pts = [(x0 + 25, y0 + 42), (x0 + 95, y0 + 58), (x0 + 150, y0 + 50),
           (x0 + 215, y0 + 85), (x0 + 280, y0 + 105), (x0 + 335, y0 + 140)]
    draw.line(pts, fill=ACCENT_RED, width=6, joint="curve")
    # arrow head at the end
    draw.polygon([(x0 + 335, y0 + 140), (x0 + 315, y0 + 133),
                  (x0 + 330, y0 + 120)], fill=ACCENT_RED)
    # grid lines
    for gy in (y0 + 42, y0 + 85, y0 + 128):
        draw.line([(x0 + 20, gy), (x1 - 20, gy)], fill=(200, 208, 214), width=1)
    # bitcoin coin
    cx, cy, r = x0 + 285, y0 + 48, 38
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 178, 43),
                 outline=(176, 132, 26), width=4)
    b = font(FONT_BOLD, 46)
    draw.text((cx, cy), "B", font=b, fill=(255, 255, 255), anchor="mm")
    # "$50,000" support line, dashed red to show it was broken
    for dx in range(0, 300, 24):
        draw.line([(x0 + 25 + dx, y0 + 158), (x0 + 37 + dx, y0 + 158)],
                  fill=ACCENT_RED, width=3)


def panel_asia(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=(238, 232, 222))
    # Chinese flag (red field, yellow stars)
    draw.rectangle([x0 + 30, y0 + 22, x0 + 190, y0 + 108], fill=(222, 41, 16))
    burst(draw, x0 + 62, y0 + 48, 15, 7, 5, (255, 222, 0))
    for sx, sy in [(x0 + 105, y0 + 38), (x0 + 126, y0 + 54),
                   (x0 + 126, y0 + 76), (x0 + 105, y0 + 90)]:
        burst(draw, sx, sy, 7, 3, 5, (255, 222, 0))
    # DPRK-style flag band (blue/white/red/white/blue)
    fy = y0 + 22
    draw.rectangle([x0 + 210, fy, x0 + 330, fy + 86],
                   fill=(36, 64, 142))
    draw.rectangle([x0 + 210, fy + 14, x0 + 330, fy + 72], fill=(247, 243, 234))
    draw.rectangle([x0 + 210, fy + 21, x0 + 330, fy + 65], fill=(222, 41, 16))
    draw.ellipse([x0 + 250, fy + 28, x0 + 290, fy + 58], fill=(247, 243, 234))
    # meeting table + handshake arc
    draw.rectangle([x0 + 60, y0 + 140, x0 + 300, y0 + 152], fill=(120, 84, 50))
    draw.arc([x0 + 130, y0 + 100, x0 + 230, y0 + 158], 180, 360,
             fill=ACCENT_BLUE, width=5)
    draw.ellipse([x0 + 148, y0 + 124, x0 + 168, y0 + 144], fill=ACCENT_BLUE)
    draw.ellipse([x0 + 192, y0 + 124, x0 + 212, y0 + 144], fill=ACCENT_RED)


def panel_gaza(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=(226, 236, 242))
    # rain drops
    for rx, ry, s in [(x0 + 50, y0 + 14, 9), (x0 + 110, y0 + 34, 7),
                      (x0 + 170, y0 + 12, 9), (x0 + 235, y0 + 32, 7),
                      (x0 + 300, y0 + 14, 9), (x0 + 80, y0 + 58, 6),
                      (x0 + 200, y0 + 56, 6), (x0 + 265, y0 + 60, 6)]:
        draw.ellipse([rx - s // 2, ry, rx + s // 2, ry + s * 2],
                     fill=ACCENT_BLUE)
        draw.polygon([(rx - s // 2, ry + s), (rx + s // 2, ry + s),
                      (rx, ry - s)], fill=ACCENT_BLUE)
    # tents
    for tx in (x0 + 45, x0 + 155, x0 + 255):
        draw.polygon([(tx, y0 + 148), (tx + 55, y0 + 100),
                      (tx + 110, y0 + 148)], fill=(210, 196, 160),
                     outline=INK)
        draw.line([(tx + 55, y0 + 100), (tx + 55, y0 + 148)], fill=INK, width=2)
    # flood water
    for wy in (y0 + 156, y0 + 164):
        draw.arc([x0 + 20, wy - 10, x0 + 340, wy + 10], 0, 180,
                 fill=ACCENT_BLUE, width=4)
    draw.rectangle([x0, y0 + 162, x1, y1], fill=(150, 190, 215))


PANELS = [
    ("LEBANON", "Grenade attack injures Lebanese soldiers amid Hezbollah protests",
     "A grenade blast wounded Lebanese soldiers as Hezbollah supporters "
     "protested in the streets.",
     panel_lebanon, ACCENT_RED),
    ("MARKETS", "Bitcoin falls below $50,000",
     "Bitcoin slid below $50,000 as encryption-security fears shook "
     "crypto markets worldwide.",
     panel_markets, ACCENT_GOLD),
    ("ASIA", "Kim Jong Un concludes China state visit",
     "North Korea's leader ended a China state visit after talks with "
     "President Xi Jinping in Beijing.",
     panel_asia, ACCENT_BLUE),
    ("GAZA", "Winter rains flood Gaza displacement camps",
     "Heavy winter rain flooded Gaza displacement camps, deepening the "
     "crisis for families sheltering in tents.",
     panel_gaza, ACCENT_BLUE),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead ---
    draw.rectangle([0, 0, W, 10], fill=INK)
    title_font = font(FONT_SERIF_BOLD, 54)
    draw.text((W // 2, 58), "WORLD NEWS", font=title_font, fill=INK, anchor="mm")
    sub_font = font(FONT_BOLD, 26)
    draw.text((W // 2, 108), "SATURDAY 5 DECEMBER 2026",
              font=sub_font, fill=ACCENT_RED, anchor="mm")
    draw.line([(28, 140), (W - 28, 140)], fill=RULE, width=4)
    draw.line([(28, 148), (W - 28, 148)], fill=RULE, width=1)

    # --- 2x2 grid ---
    margin, gap = 28, 20
    top = 164
    cell_w = (W - 2 * margin - gap) // 2
    cell_h = 372
    label_font = font(FONT_BOLD, 22)
    headline_font = font(FONT_BOLD, 23)
    body_font = font(FONT_REG, 18)

    for i, (kicker, headline, summary, art, accent) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = margin + col * (cell_w + gap)
        y0 = top + row * (cell_h + gap)
        x1, y1 = x0 + cell_w, y0 + cell_h
        draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)
        # kicker strip
        draw.rectangle([x0, y0, x1, y0 + 40], fill=accent)
        draw.text((x0 + 14, y0 + 20), kicker, font=label_font,
                  fill=(255, 255, 255), anchor="lm")
        # illustration area
        art_box = (x0 + 14, y0 + 52, x1 - 14, y0 + 52 + 168)
        art(draw, art_box)
        draw.rectangle([x0 + 14, y0 + 52, x1 - 14, y0 + 52 + 168],
                       outline=INK, width=1)
        # headline + summary
        ty = y0 + 232
        ty = draw_text_block(draw, x0 + 14, ty, cell_w - 28,
                             headline, headline_font, INK, 27)
        draw_text_block(draw, x0 + 14, ty + 6, cell_w - 28,
                        summary, body_font, MUTED, 23)

    # --- footer ---
    fy = top + 2 * cell_h + gap + 14
    draw.line([(28, fy), (W - 28, fy)], fill=RULE, width=2)
    foot_font = font(FONT_REG, 18)
    draw.text((W // 2, fy + 16), "5 December 2026  ·  World news in one image",
              font=foot_font, fill=MUTED, anchor="ma")

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    os.chmod(os.path.dirname(OUT_PATH), 0o755)
    img.save(OUT_PATH, format="PNG", optimize=True)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
