import json, sys, math, hashlib
from PIL import Image, ImageDraw
D = json.load(open(sys.argv[1])); tiles = json.load(open(sys.argv[2])); T = 420; MARKS = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else []
def col(net, hi):
    if net == hi: return (255, 215, 0)
    if net == 'GND': return (60, 85, 60)
    h = hashlib.md5(net.encode()).digest(); return (80 + h[0] % 110, 50 + h[1] % 90, 110 + h[2] % 110)
cols = 4; rows = math.ceil(len(tiles) / cols)
sheet = Image.new('RGB', (cols * (T + 6), rows * (T + 22)), (255, 255, 255))
for n, (label, layer, cx, cy, half, hi) in enumerate(tiles):
    s = T / (2 * half); im = Image.new('RGB', (T, T), (12, 12, 18))
    X = lambda x: (x - cx + half) * s; Y = lambda y: (y - cy + half) * s
    for net, ln, pts, holes in sorted(D['polys'], key=lambda z: z[0] == hi):
        if ln != layer: continue
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if max(xs) < cx - half or min(xs) > cx + half or max(ys) < cy - half or min(ys) > cy + half: continue
        m = Image.new('L', (T, T), 0); md = ImageDraw.Draw(m); md.polygon([(X(x), Y(y)) for x, y in pts], fill=255)
        for h in holes:
            if len(h) > 2: md.polygon([(X(x), Y(y)) for x, y in h], fill=0)
        im.paste(col(net, hi), (0, 0), m)
    d = ImageDraw.Draw(im)
    for name, net, ln, x1, y1, x2, y2 in D['pads']:
        if ln != layer or x2 < cx - half or x1 > cx + half or y2 < cy - half or y1 > cy + half: continue
        d.rectangle([X(x1), Y(y1), X(x2), Y(y2)], outline=(255, 255, 255) if net == hi else (150, 150, 150)); d.text((X(x1) + 2, Y(y1) + 2), name, fill=(255, 255, 255))
    for net, x, y, w, dr in D['vias']:
        if abs(x - cx) > half + 1 or abs(y - cy) > half + 1: continue
        r = w * s / 2; d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], outline=(0, 220, 255) if net == hi else (130, 130, 170), width=2)
        r = dr * s / 2; d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], fill=(0, 0, 0))
    for mx, my in MARKS:
        if abs(mx - cx) < half and abs(my - cy) < half: d.ellipse([X(mx) - 4, Y(my) - 4, X(mx) + 4, Y(my) + 4], outline=(255, 0, 0), width=2)
    ox = (n % cols) * (T + 6); oy = (n // cols) * (T + 22)
    sheet.paste(im, (ox, oy + 20)); ImageDraw.Draw(sheet).text((ox + 2, oy + 4), f'{label} {layer} ({cx},{cy}) +-{half}mm', fill=(0, 0, 0))
sheet.save(sys.argv[3]); print('saved', sheet.size)

