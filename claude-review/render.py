import json, sys, math, hashlib
from PIL import Image, ImageDraw
G = json.load(open(sys.argv[1]))
tiles = json.load(open(sys.argv[2]))  # [label, layer, cx, cy, half, hilite_net]
S = 70; T = 420
def col(net, hi):
    if net == hi: return (255, 215, 0)
    if net == 'GND': return (70, 90, 70)
    h = hashlib.md5(net.encode()).digest(); return (90 + h[0] % 120, 60 + h[1] % 100, 120 + h[2] % 120)
cols = 4; rows = math.ceil(len(tiles) / cols)
sheet = Image.new('RGB', (cols * (T + 6), rows * (T + 22)), (255, 255, 255))
for n, (label, layer, cx, cy, half, hi) in enumerate(tiles):
    s = T / (2 * half)
    im = Image.new('RGB', (T, T), (15, 15, 20)); d = ImageDraw.Draw(im)
    X = lambda x: (x - cx + half) * s; Y = lambda y: (y - cy + half) * s
    def inwin(pts): return any(abs(x - cx) < half + 3 and abs(y - cy) < half + 3 for x, y in pts)
    for net, ln, pts, holes in sorted(G['zones'], key=lambda z: z[0] == hi):
        if ln != layer or not inwin(pts): continue
        m = Image.new('L', (T, T), 0); md = ImageDraw.Draw(m)
        md.polygon([(X(x), Y(y)) for x, y in pts], fill=255)
        for h in holes: md.polygon([(X(x), Y(y)) for x, y in h], fill=0)
        im.paste(col(net, hi), (0, 0), m)
    d = ImageDraw.Draw(im)
    for net, ln, x1, y1, x2, y2, w in sorted(G['tracks'], key=lambda t: t[0] == hi):
        if ln != layer or not inwin([(x1, y1), (x2, y2)]): continue
        c = col(net, hi); r = w * s / 2
        d.line([(X(x1), Y(y1)), (X(x2), Y(y2))], fill=c, width=max(1, round(w * s)))
        for x, y in ((x1, y1), (x2, y2)): d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], fill=c)
    for name, net, ln, pts in G['pads']:
        if ln != layer or not inwin(pts): continue
        d.polygon([(X(x), Y(y)) for x, y in pts], fill=(200, 60, 60) if net != hi else (255, 140, 0), outline=(255, 255, 255))
        mx = sum(p[0] for p in pts) / len(pts); my = sum(p[1] for p in pts) / len(pts)
        d.text((X(mx) - 12, Y(my) - 5), name, fill=(255, 255, 255))
    for net, x, y, w, dr in G['vias']:
        if abs(x - cx) > half + 1 or abs(y - cy) > half + 1: continue
        r = w * s / 2; d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], fill=(0, 200, 255) if net == hi else (120, 120, 160), outline=(255, 255, 255))
        r = dr * s / 2; d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], fill=(0, 0, 0))
    d.ellipse([T / 2 - 3, T / 2 - 3, T / 2 + 3, T / 2 + 3], outline=(255, 0, 0))
    ox = (n % cols) * (T + 6); oy = (n // cols) * (T + 22)
    sheet.paste(im, (ox, oy + 20)); ImageDraw.Draw(sheet).text((ox + 2, oy + 4), f'{label} {layer} ({cx},{cy}) +-{half}mm', fill=(0, 0, 0))
sheet.save(sys.argv[3]); print('saved', sheet.size)

