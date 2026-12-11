"""Compare merged-copper outline corners between two boards. args: old new
Reports concave corners (empty side <134.999) and convex acute tips (copper side <60) that exist only on the new board."""
import sys, math, collections, pcbnew
MM = 1e6
def build(path):
    b = pcbnew.LoadBoard(path)
    LAY = ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu']; L = {n: b.GetLayerID(n) for n in LAY}; LN = {v: k for k, v in L.items()}
    raw = collections.defaultdict(pcbnew.SHAPE_POLY_SET)
    def add(it, net, l): it.TransformShapeToPolygon(raw[(net, l)], l, 0, 2000, pcbnew.ERROR_INSIDE)
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T:
            for l in L.values(): add(t, t.GetNetname(), l)
        else: add(t, t.GetNetname(), t.GetLayer())
    for f in b.GetFootprints():
        for p in f.Pads():
            for l in L.values():
                if p.IsOnLayer(l): add(p, p.GetNetname(), l)
    for g in b.GetDrawings():
        if g.Type() == pcbnew.PCB_SHAPE_T and g.GetLayer() in LN: add(g, g.GetNetname(), g.GetLayer())
    zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
    out = {}
    for k, ps in raw.items():
        m = pcbnew.SHAPE_POLY_SET(ps)
        for z in zones:
            if z.GetNetname() == k[0] and z.IsOnLayer(k[1]): m.Append(z.GetFilledPolysList(k[1]))
        m.Simplify(); out[(k[0], LN[k[1]])] = m
    return out
def corners(ps, minleg):
    cc, cv = [], []
    def ring(ch, hole):
        n = ch.PointCount(); pts = [(ch.CPoint(i).x, ch.CPoint(i).y) for i in range(n)]
        if n < 3: return
        area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        sgn = (1 if area > 0 else -1) * (-1 if hole else 1)
        for i in range(n):
            A, B, C = pts[i - 1], pts[i], pts[(i + 1) % n]
            v1 = (B[0] - A[0], B[1] - A[1]); v2 = (C[0] - B[0], C[1] - B[1]); l1 = math.hypot(*v1); l2 = math.hypot(*v2)
            if l1 < minleg or l2 < minleg: continue
            cr = (v1[0] * v2[1] - v1[1] * v2[0]) * sgn
            inner = 180 - math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)))))
            if cr < 0 and inner < 134.999: cc.append((B[0], B[1], round(inner, 2), round(l1 / MM, 3), round(l2 / MM, 3)))
            if cr > 0 and inner < 60: cv.append((B[0], B[1], round(inner, 2), round(l1 / MM, 3), round(l2 / MM, 3)))
    for i in range(ps.OutlineCount()):
        ring(ps.Outline(i), False)
        for h in range(ps.HoleCount(i)): ring(ps.Hole(i, h), True)
    return cc, cv
o = build(sys.argv[1]); n = build(sys.argv[2])
for minleg in (30000, 3000):
    print('=== min edge %.3f mm' % (minleg / MM))
    tot = collections.Counter(); newc = []; newv = []; gone = 0
    for k in sorted(set(o) | set(n)):
        oc, ov = corners(o[k], minleg) if k in o else ([], []); nc, nv = corners(n[k], minleg) if k in n else ([], [])
        tot['old concave'] += len(oc); tot['new concave'] += len(nc); tot['old acute tip'] += len(ov); tot['new acute tip'] += len(nv)
        def near(c, lst): return any(abs(c[0] - d[0]) < 20000 and abs(c[1] - d[1]) < 20000 for d in lst)
        newc += [(k,) + c for c in nc if not near(c, oc)]; newv += [(k,) + c for c in nv if not near(c, ov)]
        gone += sum(1 for c in oc if not near(c, nc))
    print(dict(tot), '| concave corners removed vs old:', gone)
    print('concave corners only on NEW board:', len(newc))
    for c in newc[:40]: print('   ', c[0], (c[1] / MM, c[2] / MM), 'angle', c[3], 'legs', c[4], c[5])
    print('convex acute tips (<60) only on NEW board:', len(newv))
    for c in newv[:40]: print('   ', c[0], (c[1] / MM, c[2] / MM), 'angle', c[3], 'legs', c[4], c[5])
