#!/usr/bin/env python3
"""Render an ANSI frame (from macscope --snapshot capture) to a PNG."""
import re
import sys


def parse_ansi(s, cols_guess=None):
    grid = {}
    if cols_guess is None:
        cols_guess = [400]
    x = y = 0
    fg = (200, 200, 200)
    bg = (0, 0, 0)
    bold = False
    last = " "
    default_fg = (200, 200, 200)
    default_bg = (0, 0, 0)
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == "\x1b":
            j = i + 1
            if j < n and s[j] == "[":
                k = j + 1
                while k < n and not ("@" <= s[k] <= "~"):
                    k += 1
                params = s[j + 1 : k]
                cmd = s[k] if k < n else ""
                i = k + 1
                if cmd == "H":
                    if params:
                        p = params.split(";")
                        y = int(p[0]) - 1 if p[0] else 0
                        x = int(p[1]) - 1 if len(p) > 1 and p[1] else 0
                    else:
                        x = y = 0
                elif cmd == "m":
                    parts = params.split(";") if params else ["0"]
                    q = 0
                    while q < len(parts):
                        p = parts[q]
                        if p in ("0", ""):
                            fg, bg, bold = default_fg, default_bg, False
                        elif p == "1":
                            bold = True
                        elif p == "22":
                            bold = False
                        elif p == "39":
                            fg = default_fg
                        elif p == "49":
                            bg = default_bg
                        elif p == "38" and q + 4 < len(parts) and parts[q + 1] == "2":
                            fg = (int(parts[q + 2]), int(parts[q + 3]), int(parts[q + 4]))
                            q += 4
                        elif p == "48" and q + 4 < len(parts) and parts[q + 1] == "2":
                            bg = (int(parts[q + 2]), int(parts[q + 3]), int(parts[q + 4]))
                            q += 4
                        q += 1
                elif cmd == "b":
                    cnt = int(params) if params else 1
                    for _ in range(cnt):
                        grid[(x, y)] = (last, fg, bg, bold)
                        x += 1
                elif cmd == "K":
                    # erase from the cursor to the end of the line with the current background
                    for k in range(x, cols_guess[0]):
                        grid[(k, y)] = (" ", fg, bg, False)
                elif cmd in ("l", "h"):
                    pass
                continue
            i += 2
            continue
        if c == "\r":
            x = 0
            i += 1
            continue
        if c == "\n":
            y += 1
            i += 1
            continue
        grid[(x, y)] = (c, fg, bg, bold)
        last = c
        x += 1
        i += 1
    return grid


def main():
    src, dst = sys.argv[1], sys.argv[2]
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 132
    rows = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    cw, ch = 10, 21
    scale = 2
    s = open(src, "rb").read().decode("utf-8", "replace")
    grid = parse_ansi(s, [cols])
    from PIL import Image, ImageDraw, ImageFont

    W, H = cols * cw, rows * ch
    img = Image.new("RGB", (W * scale, H * scale), (0, 0, 0))
    d = ImageDraw.Draw(img)
    reg = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15 * scale)
    boldf = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15 * scale, index=1)
    for yy in range(rows):
        for xx in range(cols):
            ch_, fg, bg, bold = grid.get((xx, yy), (" ", (200, 200, 200), (0, 0, 0), False))
            x0, y0 = xx * cw * scale, yy * ch * scale
            d.rectangle([x0, y0, x0 + cw * scale, y0 + ch * scale], fill=bg)
            if ch_ != " ":
                f = boldf if bold else reg
                d.text((x0, y0 + 2 * scale), ch_, font=f, fill=fg)
    img.save(dst)
    print("wrote", dst, img.size)


if __name__ == "__main__":
    main()
