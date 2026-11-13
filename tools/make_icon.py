#!/usr/bin/env python3
"""Draws the SQ8L app icon (resources/icon/SQ8L.png and SQ8L.icns).

Based on the Mirage remake's icon: "SQ" in heavy geometric capitals (tools/wordmark.py) in
grey, a light-grey stripe over a cyan one, and "DIGITAL WAVE SYNTHESIZER" in small spaced
white capitals.
usage: make_icon.py <sans font for the caption> <out dir>
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wordmark
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SANS, OUT = sys.argv[1], sys.argv[2]
S = 1024                      # canvas
BODY, R = 824, 185            # macOS icon body and corner radius
X0 = (S - BODY) // 2
LETTERS = (178, 181, 186)
GREY = (200, 202, 206)
CYAN = (0, 178, 214)
WHITE = (236, 236, 236)

def icon(scale=4):
    W = S * scale
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    # drop shadow
    sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([X0 * scale, (X0 + 12) * scale, (X0 + BODY) * scale, (X0 + BODY + 12) * scale],
                                         R * scale, fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * scale)))
    # panel: dark charcoal with a gentle vertical gradient
    panel = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    grad = Image.new("RGBA", (W, W))
    gd = ImageDraw.Draw(grad)
    for y in range(W):
        t = y / W
        c = tuple(int(a + (b - a) * t) for a, b in zip((58, 58, 62), (30, 30, 33)))
        gd.line([(0, y), (W, y)], fill=c + (255,))
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).rounded_rectangle([X0 * scale, X0 * scale, (X0 + BODY) * scale, (X0 + BODY) * scale], R * scale, fill=255)
    panel.paste(grad, (0, 0), mask)
    img.alpha_composite(panel)
    d = ImageDraw.Draw(img)

    # "SQ" from tools/wordmark.py
    # cap height chosen so "SQ" spans about the width of the Mirage icon's "Mi"; baseline at 508
    H = 262
    sq = wordmark.render("SQ", H * scale, LETTERS, pad=0.05, blur=5 / H)
    img.alpha_composite(sq, (int((W - sq.width) / 2), int((508 - H) * scale - 0.17 * H * scale)))
    d = ImageDraw.Draw(img)

    # stripes: grey above cyan, across the panel
    lx0, lx1 = (X0 + 0) * scale, (X0 + BODY) * scale
    gy = 588 * scale
    d.rectangle([lx0, gy, lx1, gy + 11 * scale], fill=GREY)
    ry = gy + 30 * scale
    d.rectangle([lx0, ry, lx1, ry + 22 * scale], fill=CYAN)

    # Small spaced capitals under the stripes, fitted to the panel width
    word = "DIGITAL  WAVE  SYNTHESIZER"
    size, maxw = 58, 700 * scale
    while True:
        fs = ImageFont.truetype(SANS, size * scale)
        spacing = size * 0.38 * scale
        widths = [d.textlength(ch, font=fs) for ch in word]
        total = sum(widths) + spacing * (len(word) - 1)
        if total <= maxw or size <= 20:
            break
        size -= 1
    x = (W - total) / 2
    y = ry + 22 * scale + (52 + (58 - size) * 0.5) * scale
    for ch, w in zip(word, widths):
        if ch != " ":
            d.text((x, y), ch, font=fs, fill=WHITE)
        x += w + spacing

    # clip everything to the body (stripes run to the edges)
    out = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    out.alpha_composite(img)
    body = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    body.paste(img, (0, 0), mask)
    shadow_only = img.copy()
    shadow_only.putalpha(Image.eval(shadow_only.getchannel("A"), lambda a: a) )
    final = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    final.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * scale)))
    final.alpha_composite(body)
    return final.resize((S, S), Image.LANCZOS)

im = icon()
im.save(f"{OUT}/SQ8L.png")
im.save(f"{OUT}/SQ8L.icns", sizes=[(16, 16), (32, 32), (64, 64), (128, 128), (256, 256), (512, 512), (1024, 1024)])
print("wrote", OUT)
