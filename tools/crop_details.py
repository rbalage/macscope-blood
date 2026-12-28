#!/usr/bin/env python3
"""Crop detail images (power cards, CPU chart) out of docs/assets/dashboard.png.

Cells are 20x42 px (2x scale, 120x38 grid), so we crop on exact cell boundaries.
"""
from PIL import Image

CW, CH = 20, 42  # cell size at 2x


def cell_crop(im, c0, r0, c1, r1, out):
    im.crop((c0 * CW, r0 * CH, c1 * CW, r1 * CH)).save(out)
    print("wrote", out)


im = Image.open("docs/assets/dashboard.png")
print(im.size, im.size[0] // CW, im.size[1] // CH)
cell_crop(im, 58, 3, 120, 8, "/tmp/crop_power.png")
cell_crop(im, 0, 9, 58, 18, "/tmp/crop_chart.png")
