"""Generate static/src/img/honeycomb.svg: a gold honeycomb strip that tiles
seamlessly left to right, dense at the bottom and fading out towards the top.

Usage: python3 tools/honeycomb.py static/src/img/honeycomb.svg
"""
import math
import random
import sys

r = 24                      # flat-top hexagon radius
dx, dy = 1.5 * r, math.sqrt(3) * r
cols, rows, H = 12, 6, 240  # tile is 12*36 = 432 wide, repeats seamlessly in x
W = int(cols * dx)
gold = "#e0b446"
rnd = random.Random(7)
cells = {}
for c in range(cols):
    for row in range(rows):
        t = row / (rows - 1)                         # 0 bottom -> 1 top
        if row >= 2 and rnd.random() < t * 0.85:     # ragged top edge
            continue
        fill = rnd.random() < 0.12 * (1 - t) + 0.03  # some "honey" cells
        cells[(c, row)] = (round(0.5 - 0.42 * t, 2), fill, round(rnd.uniform(0.10, 0.25) * (1 - 0.6 * t), 2))


def hexpts(cx, cy):
    return " ".join(f"{cx + r*math.cos(math.radians(60*k)):.1f},{cy + r*math.sin(math.radians(60*k)):.1f}" for k in range(6))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
for c in range(-1, cols + 1):
    for row in range(rows):
        key = (c % cols, row)
        if key not in cells:
            continue
        op, fill, fop = cells[key]
        cx = c * dx
        cy = H - row * dy - (dy / 2 if c % 2 else 0) + 4
        f = f'fill="{gold}" fill-opacity="{fop}"' if fill else 'fill="none"'
        out.append(f'<polygon points="{hexpts(cx, cy)}" {f} stroke="{gold}" stroke-opacity="{op}" stroke-width="2" stroke-linejoin="round"/>')
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
