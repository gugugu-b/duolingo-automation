#!/usr/bin/env python3
"""Locate word tiles / answer tokens / option cards in a Duolingo screenshot.

Works on dark-theme iPhone screenshots.  No OCR needed: finds the rounded
rectangles' bright outline + text as connected components and prints their
centers in **screenshot pixel coordinates** (same space as win.click).

Usage: find_tokens.py <screenshot> [--min-y 0.35] [--max-w 420]
"""
from PIL import Image
import argparse


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('image')
    ap.add_argument('--min-y', type=float, default=0.35,
                    help='only scan below this fraction of image height (default 0.35)')
    ap.add_argument('--max-w', type=int, default=420,
                    help='maximum box width (default 420)')
    args = ap.parse_args()

    im = Image.open(args.image).convert('RGB')
    w, h = im.size
    px = im.load()
    y_start = int(h * args.min_y)

    def bright(x, y):
        r, g, b = px[x, y]
        return max(r, g, b) > 45

    seen = bytearray(w * h)
    comps = []
    for y0 in range(y_start, h):
        base = y0 * w
        for x0 in range(w):
            idx = base + x0
            if seen[idx] or not bright(x0, y0):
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
                        if not seen[j] and bright(nx, ny):
                            seen[j] = 1
                            stack.append((nx, ny))
            bw = maxx - minx + 1
            bh = maxy - miny + 1
            if 36 <= bw <= args.max_w and 36 <= bh <= 140:
                comps.append((minx, miny, maxx, maxy, n))

    # Cluster by centre-y into rows (word banks wrap across lines).
    boxes = []
    for minx, miny, maxx, maxy, n in comps:
        boxes.append({'x': (minx + maxx) // 2, 'y': (miny + maxy) // 2,
                      'bbox': (minx, miny, maxx, maxy), 'px': n})
    boxes.sort(key=lambda b: b['y'])
    rows = []
    for b in boxes:
        for row in rows:
            if abs(row['y'] - b['y']) <= 45:
                row['items'].append(b)
                row['y'] = sum(i['y'] for i in row['items']) // len(row['items'])
                break
        else:
            rows.append({'y': b['y'], 'items': [b]})
    rows.sort(key=lambda r: r['y'])

    for i, row in enumerate(rows, 1):
        items = sorted(row['items'], key=lambda b: b['x'])
        print(f'-- row {i} (y~{row["y"]}) --')
        for b in items:
            x0, y0, x1, y1 = b['bbox']
            print(f'  center=({b["x"]},{b["y"]})  bbox=({x0},{y0},{x1},{y1})  px={b["px"]}')


if __name__ == '__main__':
    main()