#!/usr/bin/env python3
"""Render the 1200x630 social card (docs/assets/og.png) in the blood palette.

Run: uv run --with pillow python tools/make_og.py
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter


def bezier(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def drop_points(cx, cy, r, top_y):
    """The SVG drop: M cx top_y C ... to (cx-r, cy) arc to (cx+r, cy) C ... back."""
    pts = []
    pts += bezier((cx, top_y), (cx, top_y), (cx - r, cy - 86), (cx - r, cy))[:-1]
    import math
    for i in range(0, 181, 6):
        a = math.radians(180 + i)
        pts.append((cx + r * math.cos(a), cy - r * math.sin(a)))
    pts += bezier((cx + r, cy), (cx + r, cy - 86), (cx, top_y), (cx, top_y))[:-1]
    return pts


def main():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (9, 9, 9))
    # radial red glow, top centre
    glow = Image.new("RGB", (W, H), (9, 9, 9))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.05, -H * 1.15, W * 0.95, H * 0.75], fill=(60, 12, 18))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.blend(img, glow, 0.75)
    d = ImageDraw.Draw(img)

    # drop mark (left)
    cx, cy, r = 170, 268, 96
    pts = drop_points(cx, cy, r, cy - 190)
    d.polygon(pts, fill=(255, 64, 87))
    # pulse line inside
    pulse = [(cx - 66, cy + 6), (cx - 40, cy + 6), (cx - 26, cy - 28), (cx - 6, cy + 52),
             (cx + 12, cy - 20), (cx + 24, cy + 6), (cx + 68, cy + 6)]
    d.line(pulse, fill=(9, 9, 9), width=13, joint="curve")

    bold = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 118, index=1)
    small = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", 26)
    mid = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 46, index=1)

    d.text((330, 92), "macscope", font=bold, fill=(246, 240, 236))
    d.text((334, 228), "Every beat. Every watt.", font=mid, fill=(255, 106, 125))
    d.text((334, 306), "the rootless macOS system monitor, written in Blood", font=small, fill=(171, 158, 154))
    d.text((334, 360), "Rust → Blood   ·   3.4 MB → 2.2 MB   ·   19 MB → 5 MB", font=small, fill=(255, 138, 154))
    d.text((334, 400), "9 tabs  ·  21 palettes  ·  0 sudo", font=small, fill=(171, 158, 154))

    d.rectangle([0, H - 8, W, H], fill=(255, 64, 87))
    img.save("docs/assets/og.png")
    print("wrote docs/assets/og.png", img.size)


if __name__ == "__main__":
    main()
