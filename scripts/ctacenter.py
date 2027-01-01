#!/usr/bin/env python3
"""Find the largest bright, wide button in a Duolingo screenshot.

Unlike btncenter.py (green only), this handles green / yellow / blue / purple
/ white CTA buttons by looking for a wide, horizontally elongated bright
connected component.  Prints its bbox center in screenshot pixels.

Usage: ctacenter.py <screenshot> [--full]
  --full   scan the whole lower 75% (for popups whose CTA is mid-screen),
           otherwise only the bottom 30%.
"""
from PIL import Image
import argparse


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('image')
    ap.add_argument('--full', action='store_true')
    args = ap.parse_args()

    im = Image.open(args.image).convert('RGB')
    w, h = im.size
    px = im.load()
    y_start = int(h * (0.25 if args.full else 0.70))

    def is_cta(x, y):
        r, g, b = px[x, y]
        return max(r, g, b) >= 110

    seen = bytearray(w * h)
    comps = []
    for y0 in range(y_start, h):
        base = y0 * w
        for x0 in range(w):
            idx = base + x0
            if seen[idx] or not is_cta(x0, y0):
                continue
            stack = [(x0, y0)]
            seen[idx] = 1
            minx = maxx = x0
            miny = maxy = y0
            n = 0
            while stack:
                x, y = stack.pop()
                n += 1
                if x < minx: minx = x
                if x > maxx: maxx = x
                if y < miny: miny = y
                if y > maxy: maxy = y
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < w and y_start <= ny < h:
                        j = ny * w + nx
                        if not seen[j] and is_cta(nx, ny):
                            seen[j] = 1
                            stack.append((nx, ny))
            bw = maxx - minx + 1
            bh = maxy - miny + 1
            if (bw >= 0.30 * w and bw <= 0.99 * w and 35 <= bh <= 150
                    and bw / bh >= 2.2 and n >= 1000):
                comps.append((n, minx, miny, maxx, maxy))

    comps.sort(reverse=True)
    for n, minx, miny, maxx, maxy in comps[:5]:
        print(f'area={n} bbox=({minx},{miny},{maxx},{maxy}) center=({(minx+maxx)//2},{(miny+maxy)//2})')
    if comps:
        n, minx, miny, maxx, maxy = comps[0]
        print(f'CENTER {(minx+maxx)//2} {(miny+maxy)//2}')


if __name__ == '__main__':
    main()