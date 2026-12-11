"""Diff two boards: tracks, vias, footprints, pads, zones, copper graphic shapes. args: old new"""
import sys, collections, pcbnew
MM = 1e6
def load(p):
    b = pcbnew.LoadBoard(p)
    tr = collections.Counter(); vi = collections.Counter(); fp = collections.Counter(); pd = collections.Counter(); gf = {}; zn = collections.Counter()
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T:
            vi[(t.GetNetname(), t.GetPosition().x, t.GetPosition().y, t.GetWidth(pcbnew.F_Cu), t.GetDrillValue())] += 1
        else:
            a, e = (t.GetStart().x, t.GetStart().y), (t.GetEnd().x, t.GetEnd().y)
            tr[(t.GetNetname(), t.GetLayerName(), min(a, e), max(a, e), t.GetWidth())] += 1
    for f in b.GetFootprints():
        fp[(f.GetReference(), f.GetPosition().x, f.GetPosition().y, f.GetOrientationDegrees(), f.GetLayerName(), f.GetFPID().GetUniStringLibItemName())] += 1
        for p in f.Pads():
            pd[(f.GetReference(), p.GetNumber(), p.GetNetname(), p.GetPosition().x, p.GetPosition().y, p.GetSize(pcbnew.F_Cu).x, p.GetSize(pcbnew.F_Cu).y)] += 1
    for g in b.GetDrawings():
        if g.Type() == pcbnew.PCB_SHAPE_T and pcbnew.IsCopperLayer(g.GetLayer()):
            ps = pcbnew.SHAPE_POLY_SET(); g.TransformShapeToPolygon(ps, g.GetLayer(), 0, 2000, pcbnew.ERROR_INSIDE)
            pts = tuple((ps.Outline(0).CPoint(i).x, ps.Outline(0).CPoint(i).y) for i in range(ps.Outline(0).PointCount())) if ps.OutlineCount() else ()
            gf[(g.GetNetname(), g.GetLayerName(), pts)] = g
    for z in b.Zones():
        o = z.Outline(); zn[(z.GetNetname(), z.GetLayerSet().FmtHex(), z.GetIsRuleArea(), o.TotalVertices(), round(o.Area()), z.GetAssignedPriority())] += 1
    return b, tr, vi, fp, pd, gf, zn
bo, tro, vio, fpo, pdo, gfo, zno = load(sys.argv[1]); bn, trn, vin, fpn, pdn, gfn, znn = load(sys.argv[2])
for name, a, c in [('tracks', tro, trn), ('vias', vio, vin), ('footprints', fpo, fpn), ('pads', pdo, pdn), ('zones(outline)', zno, znn)]:
    print(name, 'old', sum(a.values()), 'new', sum(c.values()), 'removed', sum((a - c).values()), 'added', sum((c - a).values()))
    for k in list((a - c).keys())[:5]: print('   -', k)
    for k in list((c - a).keys())[:5]: print('   +', k)
add = [k for k in gfn if k not in gfo]; rem = [k for k in gfo if k not in gfn]
print('copper graphics old', len(gfo), 'new', len(gfn), 'added', len(add), 'removed', len(rem))
print('added by net/layer:', collections.Counter((k[0], k[1]) for k in add).most_common())
print('removed by net/layer:', collections.Counter((k[0], k[1]) for k in rem).most_common())
# sanity of the added polygons: area, min edge, min interior angle (acute convex tips), no-net shapes
import math
def stats(pts):
    n = len(pts); area = abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))) / 2 / MM / MM
    me = min(math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]) for i in range(n)) / MM
    ang = []
    for i in range(n):
        A, B, C = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1 = (A[0] - B[0], A[1] - B[1]); v2 = (C[0] - B[0], C[1] - B[1])
        ang.append(math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2)))))))
    return area, me, min(ang)
print('added polygons: net, layer, n, area mm2, min edge mm, min interior angle, centroid')
for k in sorted(add, key=lambda k: (k[0], k[2][0] if k[2] else (0, 0))):
    pts = k[2]
    if len(pts) < 3: print('   degenerate', k[0], k[1], pts); continue
    a, me, an = stats(pts); cx = sum(p[0] for p in pts) / len(pts) / MM; cy = sum(p[1] for p in pts) / len(pts) / MM
    print('   %-28s %s n=%d area=%.4f minedge=%.3f minang=%.1f at (%.3f, %.3f)' % (k[0] or '<NO NET>', k[1], len(pts), a, me, an, cx, cy))
nonet = [k for k in gfn if not k[0]]
print('copper graphics without net on new board:', len(nonet))
