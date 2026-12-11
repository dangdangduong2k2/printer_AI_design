import sys, math, collections
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1])
def mm(v): return round(v / MM, 3)
fps = list(b.GetFootprints())
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
pads_by_net = collections.defaultdict(list)
for f in fps:
    for p in f.Pads(): pads_by_net[p.GetNetname()].append(p)
tr_by = collections.defaultdict(list)
for t in tracks: tr_by[(t.GetNetname(), t.GetLayer())].append(t)
via_by = collections.defaultdict(list)
for v in vias: via_by[v.GetNetname()].append(v)
def V(x, y): return pcbnew.VECTOR2I(int(x), int(y))
def pdist(p, t):
    s, e = t.GetStart(), t.GetEnd(); dx, dy = e.x - s.x, e.y - s.y; l2 = dx * dx + dy * dy
    if l2 == 0: return math.hypot(p.x - s.x, p.y - s.y), 0
    u = ((p.x - s.x) * dx + (p.y - s.y) * dy) / l2; uu = max(0, min(1, u))
    return math.hypot(p.x - s.x - uu * dx, p.y - s.y - uu * dy), u
def copper(net, layer, pt, skip=()):
    for z in zones:
        if z.GetNetname() == net and z.IsOnLayer(layer) and z.HitTestFilledArea(layer, pt, 0): return 'zone'
    for p in pads_by_net[net]:
        if p.IsOnLayer(layer) and p.HitTest(pt, 0): return 'pad'
    for v in via_by[net]:
        if math.hypot(v.GetPosition().x - pt.x, v.GetPosition().y - pt.y) <= v.GetWidth(pcbnew.F_Cu) / 2: return 'via'
    for t in tr_by[(net, layer)]:
        if t in skip: continue
        if pdist(pt, t)[0] <= t.GetWidth() / 2: return 'track'
    return None
# ---- T junctions: endpoint on interior of another segment OR 3+ shared endpoints
seen = set(); T = []
for (net, layer), segs in tr_by.items():
    for a in segs:
        for e, o in ((a.GetStart(), a.GetEnd()), (a.GetEnd(), a.GetStart())):
            for t in segs:
                if t is a: continue
                d, u = pdist(e, t)
                tl = math.hypot(t.GetEnd().x - t.GetStart().x, t.GetEnd().y - t.GetStart().y)
                if d > 2000 or tl == 0: continue
                # interior hit, or shared endpoint where a third segment continues the trunk
                k = (net, layer, round(e.x / 1e4), round(e.y / 1e4))
                if k in seen: continue
                interior = 0.5 * t.GetWidth() / tl < u < 1 - 0.5 * t.GetWidth() / tl
                others = [s for s in segs if s is not a and min(math.hypot(s.GetStart().x - e.x, s.GetStart().y - e.y), math.hypot(s.GetEnd().x - e.x, s.GetEnd().y - e.y)) < 2000]
                if not interior and len(others) < 2: continue
                seen.add(k)
                if copper(net, layer, e, skip=tuple(segs)) in ('pad', 'via'): continue
                # directions leaving junction
                dirs = []
                for s in ([a] + others + ([t] if interior else [])):
                    for q in (s.GetStart(), s.GetEnd()):
                        vx, vy = q.x - e.x, q.y - e.y; l = math.hypot(vx, vy)
                        if l > 0.15 * MM: dirs.append((math.atan2(vy, vx), s.GetWidth()))
                dirs = sorted(set((round(math.degrees(x), 0) % 360, w) for x, w in dirs))
                if len(dirs) < 3: continue
                bad = []
                for i in range(len(dirs)):
                    a1, w1 = dirs[i]; a2, w2 = dirs[(i + 1) % len(dirs)]; gap = (a2 - a1) % 360
                    if gap <= 91:
                        mid = math.radians(a1 + gap / 2); w = max(w1, w2)
                        dd = w / 2 / math.sin(math.radians(gap / 2)) + 0.12 * MM
                        pr = V(e.x + math.cos(mid) * dd, e.y + math.sin(mid) * dd)
                        involved = [s for s in segs if pdist(e, s)[0] < 2000]
                        if not copper(net, layer, pr, skip=tuple(involved)): bad.append(int(gap))
                T.append((net, b.GetLayerName(layer), mm(e.x), mm(e.y), [d[0] for d in dirs], mm(a.GetWidth()), bad))
print('T/Y junctions outside pad/via:', len(T), ' with unfilled concave corner <=90deg:', sum(1 for t in T if t[6]))
for t in T:
    if t[6]: print('  OPEN', t)
print('  filled examples:', [t[:4] for t in T if not t[6]][:12])

# ---- 2-seg bends at exactly 90 outside pad/via were listed before; recount with track coverage
# ---- pad entries: shoulders (E08d)
ent = collections.Counter(); samples = collections.defaultdict(list)
for (net, layer), segs in tr_by.items():
    for t in segs:
        for e, o in ((t.GetStart(), t.GetEnd()), (t.GetEnd(), t.GetStart())):
            pad = next((p for p in pads_by_net[net] if p.IsOnLayer(layer) and p.HitTest(e, 0)), None)
            if not pad or pad.HitTest(o, 0): continue
            lo, hi = 0.0, 1.0
            for _ in range(24):
                m = (lo + hi) / 2
                if pad.HitTest(V(e.x + (o.x - e.x) * m, e.y + (o.y - e.y) * m), 0): lo = m
                else: hi = m
            L = math.hypot(o.x - e.x, o.y - e.y); ux, uy = (o.x - e.x) / L, (o.y - e.y) / L
            cx, cy = e.x + (o.x - e.x) * hi, e.y + (o.y - e.y) * hi
            w = t.GetWidth(); sz = pad.GetSize(pcbnew.F_Cu); minpad = min(sz.x, sz.y)
            if minpad - w < 0.25 * MM: ent['pad not wider than track by 0.25']+=1; continue
            sh = 0
            for sgn in (1, -1):
                pr = V(cx + ux * 0.07 * MM - uy * sgn * (w / 2 + 0.07 * MM), cy + uy * 0.07 * MM + ux * sgn * (w / 2 + 0.07 * MM))
                if copper(net, layer, pr, skip=(t,)): sh += 1
            cls = 'power' if net in ('GND', '+3.3', '+5', '+24', '3.3VA', '/VH', '+3.3_MCU_Ex', '/MOTOR TB6600HG/VMOTOR') else 'signal'
            ent[(cls, 'shoulders=%d' % sh)] += 1
            if sh < 2 and len(samples[cls]) < 12: samples[cls].append((pad.GetParentFootprint().GetReference() + '.' + pad.GetNumber(), net, mm(w), mm(sz.x), mm(sz.y), sh))
print('\npad entries (narrow track into wider pad):')
for k, v in sorted(ent.items(), key=str): print('  ', k, v)
print('  samples without both shoulders:', dict(samples))

# ---- EN via overlap
v = next(v for v in via_by['/EN'] if abs(v.GetPosition().x / MM - 40.25) < 0.01 and abs(v.GetPosition().y / MM - 58.25) < 0.01)
F = b.GetLayerID('F.Cu')
print('\nEN via dia', mm(v.GetWidth(F)), 'nearest F.Cu /EN track centreline dist:', sorted((mm(pdist(v.GetPosition(), t)[0]), mm(t.GetWidth())) for t in tr_by[('/EN', F)])[:2])
for p in pads_by_net['/EN']:
    if p.GetParentFootprint().GetReference() == 'C16':
        print('C16.2 centre', mm(p.GetPosition().x), mm(p.GetPosition().y), 'size', mm(p.GetSize(F).x), mm(p.GetSize(F).y), 'via centre in pad:', p.HitTest(v.GetPosition(), 0))
# all signal vias: track not ending at via centre (off-centre joins)
off = []
for net, vs in via_by.items():
    for vv in vs:
        for (n2, layer), segs in tr_by.items():
            if n2 != net: continue
            for t in segs:
                d, u = pdist(vv.GetPosition(), t)
                r = vv.GetWidth(F) / 2
                if d < r + t.GetWidth() / 2 and d > 0.05 * MM:
                    dend = min(math.hypot(t.GetStart().x - vv.GetPosition().x, t.GetStart().y - vv.GetPosition().y), math.hypot(t.GetEnd().x - vv.GetPosition().x, t.GetEnd().y - vv.GetPosition().y))
                    if dend > 0.05 * MM: off.append((net, b.GetLayerName(layer), mm(vv.GetPosition().x), mm(vv.GetPosition().y), mm(d), mm(r)))
print('tracks touching a via without ending on / passing through its centre:', len(off)); [print('  ', o) for o in off[:30]]
