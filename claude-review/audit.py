import sys, math, json, collections
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1])
out = {}
def mm(v): return round(v / MM, 4)

# ---- M01: outline, layers, side
bb = b.GetBoardEdgesBoundingBox()
out['outline_mm'] = [mm(bb.GetWidth()), mm(bb.GetHeight()), mm(bb.GetX()), mm(bb.GetY())]
out['copper_layers'] = b.GetCopperLayerCount()
fps = list(b.GetFootprints())
out['footprints'] = len(fps)
out['back_side'] = [f.GetReference() for f in fps if f.GetLayer() != pcbnew.F_Cu]
ox, oy = bb.GetX(), bb.GetY()
out['mounting'] = [(f.GetReference(), mm(f.GetPosition().x - ox), mm(f.GetPosition().y - oy),
                    [mm(p.GetDrillSize().x) for p in f.Pads()]) for f in fps if f.GetReference().startswith('MH') or 'MountingHole' in str(f.GetFPID().GetLibItemName())]
out['no_3d'] = [f.GetReference() for f in fps if len(f.Models()) == 0]
out['placeholder_fp'] = [f.GetReference() for f in fps if 'RESERVED' in str(f.GetFPID().GetLibItemName())]

tracks = [t for t in b.GetTracks() if t.Type() in (pcbnew.PCB_TRACE_T, pcbnew.PCB_ARC_T)]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
out['n_tracks'] = len(tracks); out['n_vias'] = len(vias)
out['arcs'] = sum(1 for t in tracks if t.Type() == pcbnew.PCB_ARC_T)

# ---- zones
zs = []
for z in b.Zones():
    if z.GetIsRuleArea():
        zs.append(('RULEAREA', z.GetZoneName(), [b.GetLayerName(l) for l in z.GetLayerSet().Seq()])); continue
    zs.append((z.GetNetname(), [b.GetLayerName(l) for l in z.GetLayerSet().Seq()], round(z.GetFilledArea() / 1e12, 1) if z.IsFilled() else None, z.GetPadConnection()))
out['zones'] = zs

# ---- per-net stats
bynet = collections.defaultdict(lambda: {'tr': [], 'via': []})
for t in tracks: bynet[t.GetNetname()]['tr'].append(t)
for v in vias: bynet[v.GetNetname()]['via'].append(v)

# ---- corner angle scan (E08a): junction of exactly two same-layer segments
def key(p): return (round(p.x / 1000), round(p.y / 1000))
right, acute = [], []
tee90 = []
for net, d in bynet.items():
    for layer in set(t.GetLayer() for t in d['tr']):
        ends = collections.defaultdict(list)
        segs = [t for t in d['tr'] if t.GetLayer() == layer and t.Type() == pcbnew.PCB_TRACE_T]
        for t in segs:
            ends[key(t.GetStart())].append((t, t.GetEnd()))
            ends[key(t.GetEnd())].append((t, t.GetStart()))
        for k, lst in ends.items():
            if len(lst) < 2: continue
            for i in range(len(lst)):
                for j in range(i + 1, len(lst)):
                    (t1, o1), (t2, o2) = lst[i], lst[j]
                    v1 = (o1.x - k[0] * 1000, o1.y - k[1] * 1000); v2 = (o2.x - k[0] * 1000, o2.y - k[1] * 1000)
                    l1 = math.hypot(*v1); l2 = math.hypot(*v2)
                    if l1 < 1000 or l2 < 1000: continue
                    c = (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)
                    ang = math.degrees(math.acos(max(-1, min(1, c))))
                    rec = (net, b.GetLayerName(layer), k[0] / 1000, k[1] / 1000, round(ang, 1), round(l1 / MM, 3), round(l2 / MM, 3), mm(t1.GetWidth()), len(lst))
                    if ang < 89.0 and ang > 1.0: acute.append(rec)
                    elif abs(ang - 90) <= 1.0: right.append(rec)
out['right_angle_joints'] = right
out['acute_joints'] = acute

# ---- off-45 segments
odd = []
for t in tracks:
    if t.Type() != pcbnew.PCB_TRACE_T: continue
    dx = t.GetEnd().x - t.GetStart().x; dy = t.GetEnd().y - t.GetStart().y
    L = math.hypot(dx, dy)
    if L < 0.3 * MM: continue
    a = math.degrees(math.atan2(dy, dx)) % 45
    if min(a, 45 - a) > 1.0: odd.append((t.GetNetname(), b.GetLayerName(t.GetLayer()), mm(t.GetStart().x), mm(t.GetStart().y), mm(t.GetEnd().x), mm(t.GetEnd().y), round(L / MM, 3)))
out['off45_segments'] = odd

# ---- via inventory
vs = collections.Counter()
for v in vias: vs[(mm(v.GetWidth(pcbnew.F_Cu)), mm(v.GetDrillValue()))] += 1
out['via_sizes'] = [(k, n) for k, n in vs.items()]
out['via_per_net'] = sorted(((n, len(d['via'])) for n, d in bynet.items() if d['via']), key=lambda x: -x[1])

# ---- MDI pairs (E12)
mdi = {}
for n in ['/TX+', '/TX-', '/RX+', '/RX-', 'Net-(J4-RD+)', 'Net-(J4-RD-)', '/USB_D+', '/USB_D-']:
    pass
for n, d in bynet.items():
    if any(s in n for s in ['TX+', 'TX-', 'RX+', 'RX-', 'RD+', 'RD-', 'TD+', 'TD-', 'D+', 'D-', 'DP', 'DM']):
        mdi[n] = {'len': round(sum(t.GetLength() for t in d['tr']) / MM, 3), 'vias': len(d['via']),
                  'layers': sorted(set(b.GetLayerName(t.GetLayer()) for t in d['tr'])), 'widths': sorted(set(mm(t.GetWidth()) for t in d['tr']))}
out['diff_like'] = mdi

# ---- pad dump for path analysis
pads = []
for f in fps:
    for p in f.Pads():
        pads.append((f.GetReference(), p.GetNumber(), p.GetNetname(), mm(p.GetPosition().x), mm(p.GetPosition().y), p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH,
                     mm(p.GetSize(pcbnew.F_Cu).x), mm(p.GetSize(pcbnew.F_Cu).y), p.GetOrientationDegrees()))
segs = [(t.GetNetname(), b.GetLayerName(t.GetLayer()), mm(t.GetStart().x), mm(t.GetStart().y), mm(t.GetEnd().x), mm(t.GetEnd().y), mm(t.GetWidth())) for t in tracks]
vv = [(v.GetNetname(), mm(v.GetPosition().x), mm(v.GetPosition().y), mm(v.GetWidth(pcbnew.F_Cu)), mm(v.GetDrillValue())) for v in vias]
json.dump({'pads': pads, 'segs': segs, 'vias': vv, 'origin': [mm(ox), mm(oy)]}, open(sys.argv[2] + '/geom.json', 'w'))
json.dump(out, open(sys.argv[2] + '/audit.json', 'w'), indent=1, ensure_ascii=False)
for k in ['outline_mm', 'copper_layers', 'footprints', 'back_side', 'mounting', 'no_3d', 'placeholder_fp', 'n_tracks', 'n_vias', 'arcs', 'via_sizes', 'diff_like']:
    print(k, '=', out[k])
print('zones:'); [print('  ', z) for z in zs]
print('right_angle_joints', len(right)); [print('  ', r) for r in right[:60]]
print('acute_joints', len(acute)); [print('  ', r) for r in acute[:60]]
print('off45', len(odd)); [print('  ', r) for r in odd[:40]]
print('via_per_net top', out['via_per_net'][:25])
