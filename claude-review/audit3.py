import sys, math, json, collections
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1])
def mm(v): return round(v / MM, 3)
LAY = ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu']
L = {n: b.GetLayerID(n) for n in LAY}
fps = list(b.GetFootprints())
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
print('+24 vias 0.8/0.4:', sorted((mm(v.GetPosition().x), mm(v.GetPosition().y)) for v in vias if v.GetNetname() == '+24' and mm(v.GetWidth(pcbnew.F_Cu)) == 0.8))
print('+24 vias other:', sorted((mm(v.GetPosition().x), mm(v.GetPosition().y), mm(v.GetWidth(pcbnew.F_Cu))) for v in vias if v.GetNetname() == '+24' and mm(v.GetWidth(pcbnew.F_Cu)) != 0.8))
for ref in ['RV7', 'D6', 'U3', 'R5', 'R7', 'C51', 'C37', 'U4']:
    for f in fps:
        if f.GetReference() == ref:
            print(ref, f.GetValue(), [(p.GetNumber(), p.GetNetname(), mm(p.GetPosition().x), mm(p.GetPosition().y), mm(p.GetSize(pcbnew.F_Cu).x), mm(p.GetSize(pcbnew.F_Cu).y)) for p in f.Pads() if ref not in ('U3',) or p.GetNumber() in ('5', '24', '21', '22')])
for n in ['/MOTOR TB6600HG/VREF', '/MOTOR TB6600HG/VREG_5V', '/EN']:
    print(n, 'vias', [(mm(v.GetPosition().x), mm(v.GetPosition().y)) for v in vias if v.GetNetname() == n], 'pads', [(p.GetParentFootprint().GetReference() + '.' + p.GetNumber()) for f in fps for p in f.Pads() if p.GetNetname() == n])
# stackup
# geometry dump for rendering
G = {'tracks': [(t.GetNetname(), b.GetLayerName(t.GetLayer()), t.GetStart().x / MM, t.GetStart().y / MM, t.GetEnd().x / MM, t.GetEnd().y / MM, t.GetWidth() / MM) for t in tracks],
     'vias': [(v.GetNetname(), v.GetPosition().x / MM, v.GetPosition().y / MM, v.GetWidth(pcbnew.F_Cu) / MM, v.GetDrillValue() / MM) for v in vias], 'pads': [], 'zones': []}
for f in fps:
    for p in f.Pads():
        for ln in LAY:
            if not p.IsOnLayer(L[ln]): continue
            ps = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps, L[ln], 0, 5000, pcbnew.ERROR_INSIDE)
            if ps.OutlineCount() == 0: continue
            o = ps.Outline(0); G['pads'].append((f.GetReference() + '.' + p.GetNumber(), p.GetNetname(), ln, [(o.CPoint(i).x / MM, o.CPoint(i).y / MM) for i in range(o.PointCount())]))
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for ln in LAY:
        if not z.IsOnLayer(L[ln]): continue
        fp = z.GetFilledPolysList(L[ln])
        for k in range(fp.OutlineCount()):
            o = fp.Outline(k)
            holes = [[(fp.Hole(k, h).CPoint(i).x / MM, fp.Hole(k, h).CPoint(i).y / MM) for i in range(fp.Hole(k, h).PointCount())] for h in range(fp.HoleCount(k))]
            G['zones'].append((z.GetNetname(), ln, [(o.CPoint(i).x / MM, o.CPoint(i).y / MM) for i in range(o.PointCount())], holes))
json.dump(G, open(sys.argv[2] + '/render.json', 'w'))
print('dumped', len(G['zones']), 'zone polys')

