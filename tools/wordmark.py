"""Heavy geometric capitals for the SQ8L app icon, in the style of the Mirage remake's
wordmark (tools/wordmark.py there, traced from the DSK-8 panel).

Coordinates are in units of the cap height H: y = 0 is the cap line, y = 1 the baseline.
Letters are built from polygons and rounded rectangles (positive shapes) minus counters
and slots (negative shapes), rasterised with PIL in order.
"""
from PIL import Image, ImageDraw, ImageFilter

ST = 0.27      # horizontal stroke / counter inset
R = 0.24       # outer corner radius

def letters(text="SQ"):
    """Returns a list of draw ops (kind, args, positive) and the total width in H."""
    ops, x = [], 0.0
    gap = 0.12
    for ch in text:
        if ch == "S":
            w = 1.02
            ops.append(("rr", (x, 0, x + w, 1, R), True))
            ops.append(("rect", (x + ST, 0.21, x + w + 0.05, 0.40), False))     # upper slot, open right
            ops.append(("rect", (x - 0.05, 0.60, x + w - ST, 0.79), False))     # lower slot, open left
            x += w
        elif ch in "QO0":
            w = 1.12 if ch != "0" else 0.90
            ops.append(("rr", (x, 0, x + w, 1, R), True))
            ops.append(("rr", (x + 0.29, 0.21, x + w - 0.29, 0.79, 0.06), False))
            if ch == "Q":                                                          # tail
                ops.append(("poly", [(x + 0.50, 0.66), (x + 0.80, 0.66), (x + w + 0.10, 1.12),
                                     (x + w - 0.20, 1.12)], True))
            x += w
        elif ch == "8":
            w = 0.98
            ops.append(("rr", (x, 0, x + w, 1, R), True))
            ops.append(("rr", (x + 0.28, 0.19, x + w - 0.28, 0.41, 0.06), False))
            ops.append(("rr", (x + 0.28, 0.59, x + w - 0.28, 0.81, 0.06), False))
            x += w
        x += gap
    return ops, x - gap

def render(text, H, color, pad=0.2, blur=0.012):
    """RGBA image of `text`, cap height H pixels, padding in H."""
    ops, width = letters(text)
    W, Ht = int((width + 2 * pad) * H), int((1.30 + 0.12 + 2 * pad) * H)
    ox, oy = pad * H, (pad + 0.12) * H
    mask = Image.new("L", (W, Ht), 0)
    d = ImageDraw.Draw(mask)
    for kind, args, positive in ops:
        fill = 255 if positive else 0
        if kind == "poly":
            d.polygon([(ox + px * H, oy + py * H) for px, py in args], fill=fill)
        elif kind == "rr":
            x0, y0, x1, y1, r = args
            d.rounded_rectangle([ox + x0 * H, oy + y0 * H, ox + x1 * H, oy + y1 * H], r * H, fill=fill)
        else:
            x0, y0, x1, y1 = args
            d.rectangle([ox + x0 * H, oy + y0 * H, ox + x1 * H, oy + y1 * H], fill=fill)
    # soften the corners slightly, as printed
    mask = mask.filter(ImageFilter.GaussianBlur(H * blur)).point(lambda v: 255 if v > 128 else 0)
    mask = mask.filter(ImageFilter.GaussianBlur(max(0.6, H * 0.002)))
    img = Image.new("RGBA", (W, Ht), color + (0,))
    img.putalpha(mask)
    return img
