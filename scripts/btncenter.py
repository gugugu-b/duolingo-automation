#!/usr/bin/env python3
"""Find the largest green connected component in the lower 40% of a screenshot.

Usage: btncenter.py <screenshot>
Prints top candidates and a final line: CENTER x y
Requires: Pillow
"""
from PIL import Image
import sys
im = Image.open(sys.argv[1]).convert('RGB')
w,h = im.size
px = im.load()
seen = set(); comps = []
for y in range(int(h*0.6), h):
    for x in range(w):
        r,g,b = px[x,y]
        if x in seen: continue
        if not (g>150 and r<190 and b<120): continue
        st=[(x,y)]; seen.add((x,y)); xs=[]; ys=[]
        while st:
            cx,cy=st.pop(); xs.append(cx); ys.append(cy)
            for nx,ny in ((cx+1,cy),(cx-1,cy),(cx,cy+1),(cx,cy-1)):
                if 0<=nx<w and int(h*0.6)<=ny<h and (nx,ny) not in seen:
                    rr,gg,bb=px[nx,ny]
                    if gg>150 and rr<190 and bb<120:
                        seen.add((nx,ny)); st.append((nx,ny))
        if len(xs)>2000: comps.append((len(xs), min(xs),min(ys),max(xs),max(ys)))
comps.sort(reverse=True)
for c in comps[:3]:
    print(c[0], 'bbox', c[1],c[2],c[3],c[4], 'center', (c[1]+c[3])//2, (c[2]+c[4])//2)
if comps:
    c=comps[0]; print('CENTER', (c[1]+c[3])//2, (c[2]+c[4])//2)