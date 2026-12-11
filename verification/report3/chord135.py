"""Chord-based concave-corner audit on the merged copper outline. args: pcb outjson [baseline_mm=0.03]
At every outline vertex B the two edge directions are taken to the points reached after walking `baseline` along the
outline backwards and forwards (so short arc-approximation segments are not skipped, sub-baseline noise is averaged).
Concave corners (empty side) < 130 deg are 'sharp'; 130..134 'borderline'. Corners are clustered (0.05 mm) and then
attached to track entries into SMD pads, THT pads and vias (within w/2 + 0.30 mm of the point where the track leaves it)."""
import sys, math, json, collections, pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1]); BASE = float(sys.argv[3]) * MM if len(sys.argv) > 3 else 0.03 * MM
LAY = ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu']; L = {n: b.GetLayerID(n) for n in LAY}; LN = {v: k for k, v in L.items()}
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]; vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
fps = list(b.GetFootprints()); zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
raw = collections.defaultdict(pcbnew.SHAPE_POLY_SET)
def add(it, net, l): it.TransformShapeToPolygon(raw[(net, l)], l, 0, 2000, pcbnew.ERROR_INSIDE)
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_VIA_T:
        for l in L.values(): add(t, t.GetNetname(), l)
    else: add(t, t.GetNetname(), t.GetLayer())
for f in fps:
    for p in f.Pads():
        for l in L.values():
            if p.IsOnLayer(l): add(p, p.GetNetname(), l)
for g in b.GetDrawings():
    if g.Type() == pcbnew.PCB_SHAPE_T and g.GetLayer() in LN: add(g, g.GetNetname(), g.GetLayer())
full = {}
for k, ps in raw.items():
    m = pcbnew.SHAPE_POLY_SET(ps)
    for z in zones:
        if z.GetNetname() == k[0] and z.IsOnLayer(k[1]): m.Append(z.GetFilledPolysList(k[1]))
    m.Simplify(); full[k] = m
def walk(pts, i, step):
    """point reached after walking BASE along the ring from vertex i in direction step (+1/-1)"""
    n = len(pts); rem = BASE; cur = pts[i]; j = i
    for _ in range(n):
        j = (j + step) % n; nx = pts[j]; d = math.hypot(nx[0] - cur[0], nx[1] - cur[1])
        if d >= rem: return (cur[0] + (nx[0] - cur[0]) * rem / d, cur[1] + (nx[1] - cur[1]) * rem / d)
        rem -= d; cur = nx
    return cur
def corners(ps):
    out = []
    def ring(ch, hole):
        n = ch.PointCount(); pts = [(ch.CPoint(i).x, ch.CPoint(i).y) for i in range(n)]
        if n < 3: return
        area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        sgn = (1 if area > 0 else -1) * (-1 if hole else 1)
        for i in range(n):
            B = pts[i]; A = walk(pts, i, -1); C = walk(pts, i, 1)
            v1 = (B[0] - A[0], B[1] - A[1]); v2 = (C[0] - B[0], C[1] - B[1]); l1 = math.hypot(*v1); l2 = math.hypot(*v2)
            if l1 < BASE * 0.5 or l2 < BASE * 0.5: continue
            if (v1[0] * v2[1] - v1[1] * v2[0]) * sgn >= 0: continue
            ang = 180 - math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)))))
            if ang < 134.999: out.append([B[0], B[1], ang])
    for i in range(ps.OutlineCount()):
        ring(ps.Outline(i), False)
        for h in range(ps.HoleCount(i)): ring(ps.Hole(i, h), True)
    out.sort(key=lambda c: c[2]); keep = []
    for c in out:                                   # cluster: keep the sharpest vertex of each 0.05 mm group
        if not any(math.hypot(c[0] - k[0], c[1] - k[1]) < 50000 for k in keep): keep.append(c)
    return keep
allc = {k: corners(ps) for k, ps in full.items()}
def V(x, y): return pcbnew.VECTOR2I(int(round(x)), int(round(y)))
POWER = {'GND', '+3.3', '+5', '+24', '/MOTOR TB6600HG/VMOTOR', '3.3VA', '/VH', '+3.3_MCU_Ex', 'Net-(JDC1-T)', 'Net-(D10-A)', '/ETH_CHASSIS', 'Net-(D1-BOT)'}
pads_by_net = collections.defaultdict(list)
for f in fps:
    for p in f.Pads(): pads_by_net[p.GetNetname()].append(p)
via_by = collections.defaultdict(list)
for v in vias: via_by[v.GetNetname()].append(v)
recs = []; used = set()
for t in tracks:
    net, layer, w = t.GetNetname(), t.GetLayer(), t.GetWidth()
    for e, o in ((t.GetStart(), t.GetEnd()), (t.GetEnd(), t.GetStart())):
        tgt = None
        for p in pads_by_net[net]:
            if p.IsOnLayer(layer) and p.HitTest(e, 0):
                sz = p.GetSize(layer); tgt = ('SMD' if p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD else 'THT', p.GetParentFootprint().GetReference() + '.' + p.GetNumber(), min(sz.x, sz.y), lambda q, p=p: p.HitTest(q, 0)); break
        if not tgt:
            for v in via_by[net]:
                c = v.GetPosition(); r = v.GetWidth(layer) / 2
                if math.hypot(c.x - e.x, c.y - e.y) <= r:
                    tgt = ('VIA', 'via@%.3f,%.3f' % (c.x / MM, c.y / MM), 2 * r, lambda q, c=c, r=r: math.hypot(q.x - c.x, q.y - c.y) <= r); break
        if not tgt: continue
        kind, name, dim, inside = tgt
        if inside(o) or dim <= w + 1000: continue
        lo, hi = 0.0, 1.0
        for _ in range(26):
            m = (lo + hi) / 2
            if inside(V(e.x + (o.x - e.x) * m, e.y + (o.y - e.y) * m)): lo = m
            else: hi = m
        cx, cy = e.x + (o.x - e.x) * hi, e.y + (o.y - e.y) * hi
        recs.append(dict(kind=kind, name=name, net=net, layer=LN[layer], x=round(cx / MM, 3), y=round(cy / MM, 3), w=w / MM, dim=round(dim / MM, 3),
                         cls='power' if net in POWER else 'signal', corners=[], _k=(net, layer), _c=(cx, cy), _w=w))
by_k = collections.defaultdict(list)
for r in recs: by_k[r['_k']].append(r)
for k, cs in allc.items():                          # each corner goes to the NEAREST entry only
    for c in cs:
        best = None
        for r in by_k.get(k, []):
            d = math.hypot(c[0] - r['_c'][0], c[1] - r['_c'][1])
            if d <= r['_w'] / 2 + 0.30 * MM and (best is None or d < best[0]): best = (d, r)
        if best: best[1]['corners'].append(round(c[2], 1)); best[1].setdefault('pts', []).append((round(c[0] / MM, 3), round(c[1] / MM, 3))); used.add((k[0], k[1], c[0], c[1]))
for r in recs:
    r['corners'].sort(); del r['_k'], r['_c'], r['_w']
tot = sum(len(v) for v in allc.values()); sharp_all = sum(1 for v in allc.values() for c in v if c[2] < 130)
print('baseline %.3f mm | clustered concave corners <134.999: %d (of which <130: %d) | by layer <130:' % (BASE / MM, tot, sharp_all),
      dict(collections.Counter(LN[k[1]] for k, v in allc.items() for c in v if c[2] < 130)))
free = [(k[0], LN[k[1]], round(c[0] / MM, 3), round(c[1] / MM, 3), round(c[2], 1)) for k, v in allc.items() for c in v if c[2] < 130 and (k[0], k[1], c[0], c[1]) not in used]
print('corners <130 not attached to any pad/via entry: %d | nets: %s' % (len(free), collections.Counter(f[0] for f in free).most_common(8)))
for kind in ('SMD', 'THT', 'VIA'):
    K = [r for r in recs if r['kind'] == kind]; sh = [r for r in K if r['corners'] and r['corners'][0] < 130]; bl = [r for r in K if r['corners'] and 130 <= r['corners'][0]]
    print('%s: entries into wider pad/via %d | sharp (<130) %d [signal %d, power %d; pads/vias %d; nets %d] | borderline 130-134: %d | clean %d' % (
        kind, len(K), len(sh), sum(r['cls'] == 'signal' for r in sh), sum(r['cls'] == 'power' for r in sh), len({r['name'] for r in sh}), len({r['net'] for r in sh}), len(bl), len(K) - len(sh) - len(bl)))
    print('   by layer:', dict(collections.Counter(r['layer'] for r in sh)), '| min-angle buckets:', sorted(collections.Counter(int(r['corners'][0] // 10) * 10 for r in sh).items()))
    print('   by (w, dim):', collections.Counter((r['w'], r['dim']) for r in sh).most_common(10))
    for r in sorted(sh, key=lambda r: r['corners'][0])[:10]: print('     ', r['name'], r['net'], r['layer'], (r['x'], r['y']), 'w', r['w'], 'dim', r['dim'], r['corners'][:4])
json.dump({'entries': recs, 'free': free}, open(sys.argv[2], 'w'), ensure_ascii=False)


