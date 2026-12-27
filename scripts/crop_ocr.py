#!/usr/bin/env python3
"""Crop + upscale a region, then OCR it (helps when OCR merges adjacent word cards).

Usage: crop_ocr.py <src> x0 y0 x1 y1 [scale] <out>
Original coords = crop coords / scale + (x0, y0).
Requires: Pillow
"""
from PIL import Image
import sys
im = Image.open(sys.argv[1])
x0,y0,x1,y1 = map(int, sys.argv[2:6])
sc = float(sys.argv[6]) if len(sys.argv)>6 else 1.5
c = im.crop((x0,y0,x1,y1))
c = c.resize((int(c.width*sc), int(c.height*sc)))
c.save(sys.argv[7])