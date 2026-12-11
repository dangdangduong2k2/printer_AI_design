"""Merged-copper audit: builds the real copper outline per (net, layer) from tracks, vias, pads,
zone fills AND copper graphic shapes, then measures concave corners, T junctions, pad entries, via/pad overlap."""
import sys, math, json, collections
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1]); outdir = sys.argv[2]; THR = float(sys.argv[3]) if len(sys.argv) > 3 else 132.0
def mm(v): return round(v / MM, 4)
LAY = ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu']; L = {n: b.GetLayerID(n) for n in LAY}; LN = {v: k for k, v in L.items()}
fps = list(b.GetFootprints())
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
arcs = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_ARC_T]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
ERR = 2000
raw = collections.defaultdict(pcbnew.SHAPE_POLY_SET)      # non-zone copper
gfx = collections.Counter()
def add(item, net, layer):
    item.TransformShapeToPolygon(raw[(net, layer)], layer, 0, ERR, pcbnew.ERROR_INSIDE)
for t in tracks + arcs: add(t, t.GetNetname(), t.GetLayer())
for v in vias:
    for l in L.values(): add(v, v.GetNetname(), l)
for f in fps:
    for p in f.Pads():
        for l in L.values():
            if p.IsOnLayer(l): add(p, p.GetNetname(), l)
    for g in f.GraphicalItems():
        if g.Type() == pcbnew.PCB_SHAPE_T and g.GetLayer() in LN:
            add(g, g.GetNetname() if hasattr(g, 'GetNetname') else '', g.GetLayer()); gfx['fp:' + LN[g.GetLayer()]] += 1
for g in b.GetDrawings():
    if g.Type() == pcbnew.PCB_SHAPE_T and g.GetLayer() in LN:
        add(g, g.GetNetname(), g.GetLayer()); gfx[(g.GetNetname(), LN[g.GetLayer()])] += 1
print('copper graphic shapes:', sum(gfx.values()), 'e.g.', gfx.most_common(8))
full = {}
for k, ps in raw.items():
    m = pcbnew.SHAPE_POLY_SET(ps)
    for z in zones:
        if z.GetNetname() == k[0] and z.IsOnLayer(k[1]): m.Append(z.GetFilledPolysList(k[1]))
    m.Simplify(); full[k] = m
    ps.Simplify()
for z in zones:
    for l in L.values():
        if z.IsOnLayer(l) and (z.GetNetname(), l) not in full:
            m = pcbnew.SHAPE_POLY_SET(z.GetFilledPolysList(l)); m.Simplify(); full[(z.GetNetname(), l)] = m
def V(x, y): return pcbnew.VECTOR2I(int(round(x)), int(round(y)))
def cu(net, layer, pt):
    ps = full.get((net, layer)); return bool(ps) and ps.Contains(pt)
POWER = {'GND', '+3.3', '+5', '+24', '/MOTOR TB6600HG/VMOTOR', '3.3VA', '/VH', '+3.3_MCU_Ex', 'Net-(JDC1-T)', 'Net-(D10-A)', '/ETH_CHASSIS', 'Net-(D1-BOT)'}
pads_by_net = collections.defaultdict(list)
for f in fps:
    for p in f.Pads(): pads_by_net[p.GetNetname()].append(p)
tr_by = collections.defaultdict(list)
for t in tracks: tr_by[(t.GetNetname(), t.GetLayer())].append(t)
via_by = collections.defaultdict(list)
for v in vias: via_by[v.GetNetname()].append(v)
def pname(p): return p.GetParentFootprint().GetReference() + '.' + p.GetNumber()
def pdist(p, t):
    s, e = t.GetStart(), t.GetEnd(); dx, dy = e.x - s.x, e.y - s.y; l2 = dx * dx + dy * dy
    if l2 == 0: return math.hypot(p.x - s.x, p.y - s.y), 0
    u = ((p.x - s.x) * dx + (p.y - s.y) * dy) / l2; uu = max(0, min(1, u))
    return math.hypot(p.x - s.x - uu * dx, p.y - s.y - uu * dy), u

# ---------- A. T / Y junctions and 2-segment bends (centreline topology, merged-copper probe)
seen = set(); TJ = []
for (net, layer), segs in tr_by.items():
    pts = collections.defaultdict(list)
    for a in segs:
        for e in (a.GetStart(), a.GetEnd()): pts[(round(e.x / 2000), round(e.y / 2000))].append(e)
    for k, lst in pts.items():
        e = lst[0]
        if any(p.IsOnLayer(layer) and p.HitTest(e, 0) for p in pads_by_net[net]): continue
        if any(math.hypot(v.GetPosition().x - e.x, v.GetPosition().y - e.y) <= v.GetWidth(pcbnew.F_Cu) / 2 for v in via_by[net]): continue
        dirs = {}
        for s in segs:
            d, u = pdist(e, s)
            if d > 2000: continue
            for q in (s.GetStart(), s.GetEnd()):
                vx, vy = q.x - e.x, q.y - e.y; l = math.hypot(vx, vy)
                if l > 0.15 * MM: dirs[round(math.degrees(math.atan2(vy, vx))) % 360] = max(dirs.get(round(math.degrees(math.atan2(vy, vx))) % 360, 0), s.GetWidth())
        ds = sorted(dirs.items())
        if len(ds) < 2: continue
        openc = []
        for i in range(len(ds)):
            a1, w1 = ds[i]; a2, w2 = ds[(i + 1) % len(ds)]; gap = (a2 - a1) % 360
            if len(ds) == 2 and gap > 180: continue
            if 0 < gap <= 91:
                mid = math.radians(a1 + gap / 2); w = max(w1, w2)
                res = []
                for extra in (0.04, 0.12):
                    dd = w / 2 / math.sin(math.radians(gap / 2)) + extra * MM
                    res.append(cu(net, layer, V(e.x + math.cos(mid) * dd, e.y + math.sin(mid) * dd)))
                if not all(res): openc.append((gap, res))
        if len(ds) >= 3 or openc: TJ.append(dict(net=net, layer=LN[layer], x=mm(e.x), y=mm(e.y), dirs=[d for d, _ in ds], open=openc))
tj3 = [t for t in TJ if len(t['dirs']) >= 3]
print('\nA. T/Y junctions outside pad/via:', len(tj3), '| with a concave corner <=90deg not filled:', sum(1 for t in tj3 if t['open']))
for t in tj3:
    if t['open']: print('   OPEN', t)
b2 = [t for t in TJ if len(t['dirs']) == 2 and t['open']]
print('   2-segment bends <=90deg outside pad/via with unfilled inner corner:', len(b2)); [print('     ', t) for t in b2[:20]]

# ---------- B. concave corners on the merged copper outline (per net/layer)
def concave(ps, thr=None, minleg=0.0):
    thr = THR
    out = []
    def ring(ch, hole):
        n = ch.PointCount(); pts = [(ch.CPoint(i).x, ch.CPoint(i).y) for i in range(n)]
        if n < 3: return
        area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        sgn = 1 if area > 0 else -1
        if hole: sgn = -sgn
        for i in range(n):
            A = pts[i - 1]; B = pts[i]; C = pts[(i + 1) % n]
            v1 = (B[0] - A[0], B[1] - A[1]); v2 = (C[0] - B[0], C[1] - B[1])
            l1 = math.hypot(*v1); l2 = math.hypot(*v2)
            if l1 < 30000 or l2 < 30000: continue
            cr = (v1[0] * v2[1] - v1[1] * v2[0]) * sgn
            if cr >= 0: continue        # convex for copper
            turn = math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)))))
            empty = 180 - turn           # angle of the empty wedge
            if empty < thr: out.append((B[0], B[1], round(empty, 4), l1 / MM, l2 / MM))
    for i in range(ps.OutlineCount()):
        ring(ps.Outline(i), False)
        for h in range(ps.HoleCount(i)): ring(ps.Hole(i, h), True)
    return out
allc = {}
for k, ps in full.items(): allc[k] = concave(ps)
tot = sum(len(v) for v in allc.values())
print('\nB. concave outline corners with empty-side angle <132deg (merged copper, all nets/layers):', tot)
print('   by angle bucket:', sorted(collections.Counter(int(c[2] // 15) * 15 for v in allc.values() for c in v).items()))

# ---------- C. pad entries
ent = collections.Counter(); bad_entries = []
for (net, layer), segs in tr_by.items():
    for t in segs:
        for e, o in ((t.GetStart(), t.GetEnd()), (t.GetEnd(), t.GetStart())):
            pad = next((p for p in pads_by_net[net] if p.IsOnLayer(layer) and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD and p.HitTest(e, 0)), None)
            if not pad or pad.HitTest(o, 0): continue
            lo, hi = 0.0, 1.0
            for _ in range(26):
                m = (lo + hi) / 2
                if pad.HitTest(V(e.x + (o.x - e.x) * m, e.y + (o.y - e.y) * m), 0): lo = m
                else: hi = m
            cx, cy = e.x + (o.x - e.x) * hi, e.y + (o.y - e.y) * hi
            w = t.GetWidth(); sz = pad.GetSize(pcbnew.F_Cu)
            if min(sz.x, sz.y) <= w + 1000: ent['pad short side <= track width']+=1; continue
            near = [c for c in allc.get((net, layer), []) if math.hypot(c[0] - cx, c[1] - cy) <= w / 2 + 0.30 * MM]
            sharp = [c for c in near if c[2] < THR]
            cls = 'power' if net in POWER else 'signal'
            ent[(cls, 'sharp' if sharp else 'ok')] += 1
            if sharp: bad_entries.append((pname(pad), net, LN[layer], mm(cx), mm(cy), mm(w), mm(sz.x), mm(sz.y), [(c[2], round(c[3], 3), round(c[4], 3)) for c in sharp]))
print('\nC. track entries into wider SMD pads; "sharp" = concave corner <132deg on merged outline within 0.30 mm of the entry')
for k, v in sorted(ent.items(), key=str): print('   ', k, v)
for x in bad_entries[:60]: print('    SHARP', x)

# ---------- D. vias vs SMD pads
res = []
for v in vias:
    net = v.GetNetname(); c = v.GetPosition(); r = v.GetWidth(pcbnew.F_Cu) / 2
    for p in pads_by_net[net]:
        if p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD or math.hypot(p.GetPosition().x - c.x, p.GetPosition().y - c.y) > 4 * MM: continue
        if p.HitTest(c, 0): res.append(('IN-PAD', net, pname(p), mm(c.x), mm(c.y))); continue
        hit = [rr for rr in range(0, int(r) + 1, 5000) if any(p.HitTest(V(c.x + math.cos(math.radians(a)) * rr, c.y + math.sin(math.radians(a)) * rr), 0) for a in range(0, 360, 3))]
        if hit: res.append(('EDGE', net, pname(p), mm(c.x), mm(c.y), mm(r - min(hit))))
print('\nD. vias centred in / overlapping same-net SMD pads:', res)
# via centre joins
offc = []
for net, vs in via_by.items():
    for vv in vs:
        c = vv.GetPosition(); r = vv.GetWidth(pcbnew.F_Cu) / 2
        for l in L.values():
            segs = tr_by.get((net, l), [])
            touching = [t for t in segs if pdist(c, t)[0] < r + t.GetWidth() / 2]
            if touching and not any(pdist(c, t)[0] < 5000 for t in touching): offc.append((net, LN[l], mm(c.x), mm(c.y), mm(min(pdist(c, t)[0] for t in touching))))
print('   vias touched by a track on a layer where no track passes through the via centre:', len(offc)); [print('     ', o) for o in offc[:25]]
for n, x, y in [('/EN', 40.95, 58.25), ('+5', 100.05, 40.4), ('+5', 100.05, 41.6), ('3.3VA', 60.95, 22.85)]:
    vv = [v for v in via_by[n] if abs(v.GetPosition().x / MM - x) < 0.02 and abs(v.GetPosition().y / MM - y) < 0.02]
    print('   via', n, (x, y), 'present:', bool(vv), 'layers with same-net copper at centre:', [ln for ln in LAY if vv and cu(n, L[ln], vv[0].GetPosition())] if vv else '')
print('   old vias still present?', [(n, x, y) for n, x, y in [('/EN', 40.25, 58.25), ('+5', 100.6, 40.4), ('+5', 100.6, 41.6), ('GND', 46.125, 39.5), ('GND', 95.8, 100.4), ('3.3VA', 60.95, 23.2)] if any(abs(v.GetPosition().x / MM - x) < 0.02 and abs(v.GetPosition().y / MM - y) < 0.02 for v in via_by[n])])
for ref, num in [('C74', '1'), ('R50', '2'), ('C16', '2'), ('D10', '2')]:
    p = [p for f in fps if f.GetReference() == ref for p in f.Pads() if p.GetNumber() == num][0]
    nv = sorted((mm(math.hypot(v.GetPosition().x - p.GetPosition().x, v.GetPosition().y - p.GetPosition().y)), mm(v.GetPosition().x), mm(v.GetPosition().y)) for v in via_by[p.GetNetname()])[:2]
    ntr = sum(1 for l in L.values() for t in tr_by.get((p.GetNetname(), l), []) if p.IsOnLayer(l) and (p.HitTest(t.GetStart(), 0) or p.HitTest(t.GetEnd(), 0)))
    inz = [z.GetZoneName() or 'zone' for z in zones if z.GetNetname() == p.GetNetname() and z.IsOnLayer(L['F.Cu']) and z.HitTestFilledArea(L['F.Cu'], p.GetPosition(), 0)]
    print('   pad', ref + '.' + num, p.GetNetname(), 'tracks ending in pad:', ntr, 'in F.Cu zone fill:', bool(inz), 'nearest vias (dist,x,y):', nv)

# ---------- E. dump for rendering
D = {'polys': [], 'marks': [(LN[k[1]], k[0], c[0] / MM, c[1] / MM, c[2]) for k, v in allc.items() for c in v], 'pads': []}
for (net, layer), ps in full.items():
    for i in range(ps.OutlineCount()):
        o = ps.Outline(i)
        D['polys'].append((net, LN[layer], [(o.CPoint(j).x / MM, o.CPoint(j).y / MM) for j in range(o.PointCount())],
                           [[(ps.Hole(i, h).CPoint(j).x / MM, ps.Hole(i, h).CPoint(j).y / MM) for j in range(ps.Hole(i, h).PointCount())] for h in range(ps.HoleCount(i))]))
for f in fps:
    for p in f.Pads():
        for ln in LAY:
            if p.IsOnLayer(L[ln]):
                bb = p.GetBoundingBox(); D['pads'].append((pname(p), p.GetNetname(), ln, bb.GetX() / MM, bb.GetY() / MM, bb.GetRight() / MM, bb.GetBottom() / MM))
D['vias'] = [(v.GetNetname(), v.GetPosition().x / MM, v.GetPosition().y / MM, v.GetWidth(pcbnew.F_Cu) / MM, v.GetDrillValue() / MM) for v in vias]
json.dump(D, open(outdir + '/merged.json', 'w'))
json.dump({'tj': TJ, 'bad_entries': bad_entries, 'via_pad': res}, open(outdir + '/v2_result.json', 'w'), ensure_ascii=False)


