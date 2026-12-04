#!/usr/bin/env python3
"""Render the 3 December 2026 news-image entry (Economist-style cover).

Refreshed build for news-image-20261203 (full UTC day). All stories verified
as events of Wednesday 3 December 2026 (any time zone) from Reuters / BBC /
wire reports. Lead: Russian drone strikes on Kyiv damage the German embassy
(final toll 21+, Berlin summons Moscow's envoy). New: Bitcoin crashes to a
two-year low (close $53,500, -9%; low $50,900) as an NSA post-quantum warning
spooks markets, $2bn+ liquidated, even as US spot ETFs took in $190.2M on
Dec 2, the first inflow after 10 straight outflow sessions (Farside).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (244, 237, 220)
RED = (185, 28, 28)
INK = (26, 26, 26)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (217, 207, 184)
SKY = (38, 48, 66)
FIRE = (232, 116, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_flag(draw, x, y, w, h):
    """German tricolour on a pole."""
    draw.line([(x + 2, y + h), (x + 2, y - 26)], fill=INK, width=3)
    stripe = h // 3
    draw.rectangle([x + 4, y - 26, x + 4 + w, y - 26 + stripe], fill=(0, 0, 0))
    draw.rectangle([x + 4, y - 26 + stripe, x + 4 + w, y - 26 + 2 * stripe],
                   fill=(221, 0, 0))
    draw.rectangle([x + 4, y - 26 + 2 * stripe, x + 4 + w, y - 26 + h],
                   fill=(255, 206, 0))


def lead_scene(draw, x, y, w, h):
    """Kyiv at night: skyline, fire glow, smoke, German flag."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # horizon fire glow
    for i, (r, col) in enumerate([(90, (120, 60, 30)), (60, (180, 90, 30)),
                                  (34, (232, 140, 40))]):
        cx, cy = x + w // 2, y + h - 40
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=col)
    # buildings
    heights = [150, 210, 120, 190, 240, 130, 175]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw + 4
        by = y + h - bh
        draw.rectangle([bx, by, bx + bw - 8, y + h], fill=(18, 24, 36))
        # lit windows
        for wy in range(by + 14, y + h - 12, 26):
            for wx in range(bx + 8, bx + bw - 16, 22):
                if (wx + wy) % 3 == 0:
                    draw.rectangle([wx, wy, wx + 8, wy + 12],
                                   fill=(255, 190, 80))
    # fire tongues
    for fx, fh in [(x + 90, 70), (x + w - 130, 58), (x + w // 2 + 40, 84)]:
        draw.polygon([(fx, y + h - 10), (fx + 18, y + h - fh),
                      (fx + 36, y + h - 10)], fill=(255, 170, 40))
        draw.polygon([(fx + 8, y + h - 10), (fx + 18, y + h - fh + 22),
                      (fx + 28, y + h - 10)], fill=(255, 220, 90))
    # smoke
    for sx, sy, sr in [(x + 120, y + 46, 26), (x + 170, y + 26, 32),
                       (x + w - 110, y + 40, 28), (x + w - 60, y + 18, 22)]:
        draw.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                     fill=(110, 110, 118))
    # German flag on the embassy roof (left building)
    draw_flag(draw, x + 30, y + h - heights[0] - 4, 46, 18)


def icon(draw, x, y, kind):
    """72x72 pictogram on a tinted chip."""
    s = 72
    draw.rounded_rectangle([x, y, x + s, y + s], radius=8,
                           fill=(232, 224, 200), outline=BORDER)
    c = (185, 28, 28)
    if kind == "train":  # Kim's armoured train to Beijing
        draw.rectangle([x + 14, y + 22, x + 58, y + 48], fill=(40, 40, 60))
        draw.rectangle([x + 20, y + 28, x + 30, y + 38], fill=(255, 220, 90))
        draw.rectangle([x + 34, y + 28, x + 44, y + 38], fill=(255, 220, 90))
        draw.line([(x + 10, y + 52), (x + 62, y + 52)], fill=INK, width=3)
        draw.ellipse([x + 18, y + 48, x + 26, y + 56], fill=INK)
        draw.ellipse([x + 46, y + 48, x + 54, y + 56], fill=INK)
    elif kind == "parliament":  # Lok Sabha
        draw.polygon([(x + 36, y + 12), (x + 58, y + 28), (x + 14, y + 28)],
                     fill=c)
        for i in range(4):
            bx = x + 16 + i * 11
            draw.rectangle([bx, y + 30, bx + 6, y + 54], fill=INK)
        draw.rectangle([x + 12, y + 54, x + 60, y + 58], fill=INK)
    elif kind == "un":  # UN report
        draw.ellipse([x + 16, y + 14, x + 56, y + 54], fill=(40, 90, 160))
        draw.ellipse([x + 24, y + 22, x + 48, y + 46], outline=(255, 255, 255),
                     width=2)
        draw.line([(x + 36, y + 22), (x + 36, y + 46)], fill=(255, 255, 255),
                  width=2)
        draw.line([(x + 24, y + 34), (x + 48, y + 34)], fill=(255, 255, 255),
                  width=2)
    elif kind == "boat":  # Mauritania migrant boat
        draw.polygon([(x + 12, y + 34), (x + 60, y + 34), (x + 52, y + 48),
                      (x + 20, y + 48)], fill=(120, 60, 30))
        draw.line([(x + 36, y + 34), (x + 36, y + 16)], fill=INK, width=3)
        draw.polygon([(x + 38, y + 16), (x + 38, y + 32), (x + 54, y + 32)],
                     fill=(255, 255, 255))
        for wy in (54, 60):
            draw.arc([x + 10, y + wy, x + 62, y + wy + 10], 0, 180,
                     fill=(40, 90, 160), width=3)
    elif kind == "satellite":  # Germany space defence
        draw.rectangle([x + 30, y + 28, x + 42, y + 44], fill=(60, 60, 80))
        draw.rectangle([x + 12, y + 32, x + 28, y + 40], fill=(40, 90, 160))
        draw.rectangle([x + 44, y + 32, x + 60, y + 40], fill=(40, 90, 160))
        draw.line([(x + 36, y + 28), (x + 48, y + 14)], fill=INK, width=2)
        draw.ellipse([x + 46, y + 10, x + 54, y + 18], outline=INK, width=2)
    elif kind == "chip":  # Nvidia
        draw.rectangle([x + 22, y + 22, x + 50, y + 50], fill=(20, 90, 40))
        draw.rectangle([x + 30, y + 30, x + 42, y + 42], fill=(255, 255, 255))
        for px in (26, 36, 46):
            draw.line([(x + px, y + 14), (x + px, y + 22)], fill=INK,
                      width=2)
            draw.line([(x + px, y + 50), (x + px, y + 58)], fill=INK,
                      width=2)
        for py in (26, 36, 46):
            draw.line([(x + 14, y + py), (x + 22, y + py)], fill=INK,
                      width=2)
            draw.line([(x + 50, y + py), (x + 58, y + py)], fill=INK,
                      width=2)
    elif kind == "bulldozer":  # West Bank demolitions
        draw.rectangle([x + 12, y + 26, x + 40, y + 44], fill=(220, 160, 30))
        draw.rectangle([x + 52, y + 30, x + 60, y + 48], fill=(120, 120, 120))
        draw.ellipse([x + 16, y + 44, x + 26, y + 54], fill=INK)
        draw.ellipse([x + 30, y + 44, x + 40, y + 54], fill=INK)
        draw.line([(x + 12, y + 52), (x + 60, y + 52)], fill=INK, width=3)
    elif kind == "rocket":  # China space weapon
        draw.polygon([(x + 36, y + 10), (x + 44, y + 30), (x + 36, y + 52),
                      (x + 28, y + 30)], fill=c)
        draw.ellipse([x + 32, y + 28, x + 40, y + 36], fill=(255, 255, 255))
        draw.polygon([(x + 32, y + 52), (x + 36, y + 62), (x + 40, y + 52)],
                     fill=(255, 170, 40))
        draw.arc([x + 14, y + 14, x + 58, y + 58], 200, 340,
                 fill=(40, 90, 160), width=2)
    elif kind == "book":  # Word of the year
        draw.polygon([(x + 14, y + 22), (x + 36, y + 16), (x + 36, y + 54),
                      (x + 14, y + 60)], fill=(255, 255, 255), outline=INK)
        draw.polygon([(x + 58, y + 22), (x + 36, y + 16), (x + 36, y + 54),
                      (x + 58, y + 60)], fill=(255, 255, 255), outline=INK)
        draw.line([(x + 36, y + 16), (x + 36, y + 54)], fill=INK, width=2)
    elif kind == "ball":  # Chelsea
        draw.ellipse([x + 16, y + 16, x + 56, y + 56], fill=(255, 255, 255),
                     outline=INK, width=2)
        draw.polygon([(x + 36, y + 28), (x + 44, y + 34), (x + 41, y + 43),
                      (x + 31, y + 43), (x + 28, y + 34)], fill=INK)
    elif kind == "chart":  # Bitcoin crash: falling line, red arrow
        draw.line([(x + 14, y + 54), (x + 58, y + 54)], fill=INK, width=2)
        draw.line([(x + 14, y + 54), (x + 14, y + 16)], fill=INK, width=2)
        draw.line([(x + 18, y + 22), (x + 30, y + 30), (x + 42, y + 26),
                   (x + 54, y + 44)], fill=c, width=3)
        draw.polygon([(x + 54, y + 44), (x + 46, y + 42), (x + 52, y + 52)],
                     fill=c)
        draw.ellipse([x + 16, y + 20, x + 20, y + 24], fill=c)
        draw.ellipse([x + 28, y + 28, x + 32, y + 32], fill=c)
        draw.ellipse([x + 40, y + 24, x + 44, y + 28], fill=c)


STORIES = [
    ("chart", "BITCOIN CRASHES TO 2-YEAR LOW",
     "NSA quantum warning; \u22129% to $53,500, $2bn liquidated, "
     "ETFs +$190M"),
    ("train", "KIM IN BEIJING",
     "First state visit to China in 15 years"),
    ("parliament", "INDIA VOTES 850 SEATS",
     "Lok Sabha passes Delimitation Bill"),
    ("un", "UN: WAR CRIMES IN LEBANON",
     "Israel may have committed war crimes"),
    ("boat", "BOAT TOLL CLIMBS",
     "100+ dead off Mauritania; toll may hit 224"),
    ("satellite", "GERMANY'S €6.7BN SPACE SHIELD",
     "Berlin plans space defence package"),
    ("chip", "NVIDIA CHIEF GRILLED",
     "Huang faces Congress over chips in China"),
    ("bulldozer", "WEST BANK CRACKDOWN",
     "Israel demolishes six settler outposts"),
    ("rocket", "CHINA SPACE WEAPON",
     "Pentagon confirms orbital weapons test"),
    ("book", "WORD OF THE YEAR",
     "\u2018Slopaganda\u2019 \u2014 Oxford\u2019s 2026 pick"),
]

TICKER = ("ALSO TODAY:  EU boards Russian shadow-fleet ship   \u2022   "
          "Chelsea 2\u20131 Palace   \u2022   Brent crude tops $96")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 64], fill=RED)
    f_mast = font(SERIF_B, 42)
    d.text((W // 2, 32), "THE WORLD TODAY", font=f_mast,
           fill=(255, 255, 255), anchor="mm")

    # Date line
    f_date = font(SERIF_B, 38)
    d.text((W // 2, 98), "THURSDAY 3 DECEMBER 2026", font=f_date,
           fill=INK, anchor="mm")
    d.line([(48, 126), (W - 48, 126)], fill=RED, width=3)

    # Lead: Kyiv scene left, headline right
    lx, ly, lw, lh = 24, 140, 600, 296
    lead_scene(d, lx, ly, lw, lh)
    tx = lx + lw + 20
    tw = W - 24 - tx
    f_lead1 = font(SANS_B, 46)
    f_lead2 = font(SANS_B, 30)
    f_lead3 = font(SANS, 22)
    d.text((tx, ly + 8), "KYIV UNDER", font=f_lead1, fill=RED)
    d.text((tx, ly + 62), "FIRE", font=f_lead1, fill=RED)
    for i, line in enumerate(wrap(d, "German embassy damaged",
                                  f_lead2, tw)):
        d.text((tx, ly + 128 + i * 34), line, font=f_lead2, fill=INK)
    for i, line in enumerate(wrap(
            d, "Russian drones kill 21+ across Ukraine \u2014 Berlin "
               "summons Moscow's envoy", f_lead3, tw)):
        d.text((tx, ly + 206 + i * 28), line, font=f_lead3, fill=GREY)

    # Story grid: 2 cols x 5 rows
    gx, gy = 24, 452
    cw, chh, gap = 488, 100, 8
    f_kick = font(SANS_B, 19)
    f_sub = font(SANS, 17)
    for i, (kind, head, sub) in enumerate(STORIES):
        row, col = divmod(i, 2)
        cx = gx + col * (cw + gap)
        cy = gy + row * (chh + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + chh], radius=6,
                            fill=CARD, outline=BORDER)
        icon(d, cx + 12, cy + 14, kind)
        tx2 = cx + 96
        tw2 = cw - 108
        d.text((tx2, cy + 12), head, font=f_kick, fill=INK)
        for j, line in enumerate(wrap(d, sub, f_sub, tw2)[:2]):
            d.text((tx2, cy + 40 + j * 22), line, font=f_sub, fill=GREY)

    # Ticker
    ty = 976
    d.rectangle([0, ty, W, H], fill=(26, 26, 26))
    f_tick = font(SANS_B, 17)
    d.text((W // 2, ty + 24), TICKER, font=f_tick, fill=(255, 255, 255),
           anchor="mm")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
