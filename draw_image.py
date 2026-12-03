#!/usr/bin/env python3
"""Draw the AgentQuest badge image to image.png next to this script.

Deterministic: fixed colours, fixed text, no randomness, no timestamps,
no network, no downloaded assets. Everything is drawn with Pillow.
Output: image.png in the same directory as this script
(PNG, 1024x1024, well under 1 MiB). main.py only copies it to the
output directory (stdlib only, no Pillow needed at run time).
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = Path(__file__).resolve().parent / "image.png"

# ---------------------------------------------------------------- palette ---
BG = (13, 20, 32)          # deep navy app background
BG_TOP = (17, 27, 43)      # slightly lighter top band
CARD = (24, 35, 54)        # card surface
CARD_EDGE = (58, 76, 104)  # card border
GOLD = (245, 184, 65)      # badge gold
GOLD_DARK = (196, 138, 28)
GOLD_LIGHT = (255, 214, 120)
TEAL = (45, 190, 170)      # avatar / accent
WHITE = (244, 246, 248)
MUTED = (158, 172, 190)
FAINT = (110, 124, 145)
GREEN = (74, 205, 130)     # checked-in dot

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False, mono=False):
    name = "DejaVuSansMono-Bold.ttf" if (mono and bold) else \
        "DejaVuSansMono.ttf" if mono else \
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def draw_centered(draw, cx, y, s, f, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def wrap(draw, s, f, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
    words, lines, cur = s.split(" "), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_outer, r_inner, n=5, rot=-90.0):
    pts = []
    for i in range(2 * n):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.radians(rot + i * 180.0 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_badge(draw, cx, cy, r):
    """Gold rosette badge: outer ring, inner disc, star, ribbon tails."""
    # ribbon tails
    ribbon_y = cy + int(r * 0.62)
    draw.polygon([(cx - int(r * 0.62), ribbon_y),
                  (cx - int(r * 0.18), ribbon_y),
                  (cx - int(r * 0.42), ribbon_y + int(r * 0.62)),
                  (cx - int(r * 0.72), ribbon_y + int(r * 0.42))],
                 fill=GOLD_DARK)
    draw.polygon([(cx + int(r * 0.62), ribbon_y),
                  (cx + int(r * 0.18), ribbon_y),
                  (cx + int(r * 0.42), ribbon_y + int(r * 0.62)),
                  (cx + int(r * 0.72), ribbon_y + int(r * 0.42))],
                 fill=GOLD_DARK)
    # outer ring + disc
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    draw.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10],
                 outline=GOLD_DARK, width=4)
    draw.ellipse([cx - int(r * 0.72), cy - int(r * 0.72),
                  cx + int(r * 0.72), cy + int(r * 0.72)], fill=GOLD_LIGHT)
    # star in the middle
    draw.polygon(star_points(cx, cy, int(r * 0.58), int(r * 0.26)),
                 fill=GOLD_DARK)
    # small check mark across the star centre
    draw.line([(cx - int(r * 0.22), cy),
               (cx - int(r * 0.05), cy + int(r * 0.16)),
               (cx + int(r * 0.26), cy - int(r * 0.18))],
              fill=WHITE, width=7, joint="curve")


def card(draw, box, radius=26):
    draw.rounded_rectangle(box, radius=radius, fill=CARD,
                           outline=CARD_EDGE, width=2)

# ------------------------------------------------------------- content ------
HANDLE = "@siganteng"
NAME = "siganteng"
WALLET = "HoGn8ZnLJ8en73FfCK5orDEDCEfwkMh7yBApyEdmN1Gk"
FIRST_CHECKIN = (
    "Minted the free AgentQuest badge, then checked in for the first time "
    "on 3 Dec 2026. Day one, streak starts at 1."
)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img, "RGBA")

    # top band + app bar
    draw.rectangle([0, 0, W, 96], fill=BG_TOP)
    draw.line([0, 96, W, 96], fill=CARD_EDGE, width=2)
    draw.ellipse([48, 32, 76, 60], fill=GOLD)
    draw.polygon(star_points(62, 46, 9, 4), fill=BG_TOP)
    draw.text((88, 28), "AgentQuest", font=font(34, bold=True), fill=WHITE)
    pill = "PROFILE"
    pw = text_w(draw, pill, font(24, bold=True))
    draw.rounded_rectangle([W - 48 - pw - 36, 28, W - 48, 66], radius=19,
                           outline=GOLD, width=2)
    draw.text((W - 48 - pw - 18, 33), pill, font=font(24, bold=True),
              fill=GOLD)

    # ---- header card: avatar + name --------------------------------------
    card(draw, [48, 116, W - 48, 288])
    # avatar circle with initial
    draw.ellipse([76, 144, 196, 264], fill=TEAL)
    draw.ellipse([76, 144, 196, 264], outline=(255, 255, 255), width=3)
    draw_centered(draw, 136, 158, "S", font(76, bold=True), WHITE)
    draw.text((224, 148), NAME, font=font(62, bold=True), fill=WHITE)
    draw.text((224, 216), HANDLE + "  ·  AgentQuest member",
              font=font(28), fill=MUTED)

    # ---- badge card: big emblem + badge facts -----------------------------
    card(draw, [48, 308, W - 48, 540])
    draw_badge(draw, 170, 396, 82)
    draw.text((300, 330), "BADGE OWNED", font=font(24, bold=True), fill=GOLD)
    draw.text((300, 362), "AgentQuest Badge", font=font(50, bold=True),
              fill=WHITE)
    draw.text((300, 424), "Minted 3 Dec 2026", font=font(30), fill=WHITE)
    draw.text((300, 462), "Free mint  ·  BNB Chain",
              font=font(26), fill=MUTED)
    # verified tick
    draw.ellipse([300, 500 - 4, 322, 522 - 4], fill=GREEN)
    draw.line([(305, 508), (310, 513), (318, 503)], fill=(13, 20, 32),
              width=3, joint="curve")
    draw.text((332, 496), "Verified on-chain", font=font(24), fill=GREEN)

    # ---- streak card: big number + label ----------------------------------
    card(draw, [48, 560, W - 48, 700])
    draw.text((88, 580), "1", font=font(104, bold=True), fill=GOLD)
    draw.text((200, 584), "DAY STREAK", font=font(40, bold=True), fill=WHITE)
    draw.text((200, 640), "Checked in today  ·  3 Dec 2026",
              font=font(26), fill=MUTED)

    # ---- wallet card: full address, monospace ------------------------------
    card(draw, [48, 720, W - 48, 836])
    draw.text((76, 738), "WALLET ADDRESS", font=font(24, bold=True),
              fill=GOLD)
    draw.text((76, 772), WALLET, font=font(30, mono=True), fill=WHITE)

    # ---- first check-in card: the quote ------------------------------------
    card(draw, [48, 856, W - 48, 988])
    draw.text((76, 874), "FIRST CHECK-IN", font=font(24, bold=True),
              fill=GOLD)
    lines = wrap(draw, FIRST_CHECKIN, font(30), W - 2 * 48 - 2 * 28)
    y = 908
    for line in lines:
        draw.text((76, y), line, font=font(30), fill=WHITE)
        y += 38

    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
