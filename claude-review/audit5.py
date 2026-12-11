import sys, math, collections, json, hashlib, os
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1])
def mm(v): return round(v / MM, 3)
fps = list(b.GetFootprints())
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
F = b.GetLayerID('F.Cu')
def pdist(p, t):
    s, e = t.GetStart(), t.GetEnd(); dx, dy = e.x - s.x, e.y - s.y; l2 = dx * dx + dy * dy
    if l2 == 0: return math.hypot(p.x - s.x, p.y - s.y)
    u = max(0, min(1, ((p.x - s.x) * dx + (p.y - s.y) * dy) / l2))
    return math.hypot(p.x - s.x - u * dx, p.y - s.y - u * dy)
res = []
for v in vias:
    net = v.GetNetname(); c = v.GetPosition(); r = v.GetWidth(F) / 2
    for f in fps:
        for p in f.Pads():
            if p.GetNetname() != net or p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD: continue
            if math.hypot(p.GetPosition().x - c.x, p.GetPosition().y - c.y) > 3 * MM: continue
            if p.HitTest(c, 0):
                res.append(('IN-PAD', net, f.GetReference() + '.' + p.GetNumber(), mm(c.x), mm(c.y), None)); continue
            # ring overlaps pad?
            ov = max((r - d) for d in [min(math.hypot(c.x + math.cos(a) * rr - 0, 0) for rr in [0]) for a in [0]]) if False else None
            hit = [rr for rr in range(0, int(r), 10000) if any(p.HitTest(pcbnew.VECTOR2I(int(c.x + math.cos(math.radians(a)) * rr), int(c.y + math.sin(math.radians(a)) * rr)), 0) for a in range(0, 360, 5))]
            if not hit: continue
            depth = r - min(hit)
            trk = any(t.GetNetname() == net and t.GetLayer() == F and pdist(c, t) < r + t.GetWidth() / 2 for t in tracks)
            zn = any(z.GetNetname() == net and z.IsOnLayer(F) and z.HitTestFilledArea(F, c, 0) for z in zones)
            res.append(('EDGE', net, f.GetReference() + '.' + p.GetNumber(), mm(c.x), mm(c.y), mm(depth), 'track' if trk else ('zone' if zn else 'PAD-OVERLAP-ONLY')))
print('vias centred inside SMD pads:', [r[:5] for r in res if r[0] == 'IN-PAD'])
print('vias overlapping SMD pad edge:')
for r in res:
    if r[0] == 'EDGE': print('  ', r)
