import sys, math, json, collections, heapq
import pcbnew
MM = 1e6
b = pcbnew.LoadBoard(sys.argv[1])
def mm(v): return round(v / MM, 3)
L = {n: b.GetLayerID(n) for n in ['F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu']}
LN = {v: k for k, v in L.items()}
fps = list(b.GetFootprints())
tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
zones = [z for z in b.Zones() if not z.GetIsRuleArea()]
POWER = {'GND', '+3.3', '+5', '+24', '/MOTOR TB6600HG/VMOTOR', '3.3VA', '/VH', '+3.3_MCU_Ex', 'Net-(JDC1-T)', 'Net-(D10-A)', '/ETH_CHASSIS', 'Net-(D1-BOT)'}
pads_by_net = collections.defaultdict(list)
for f in fps:
    for p in f.Pads(): pads_by_net[p.GetNetname()].append(p)
def pname(p): return p.GetParentFootprint().GetReference() + '.' + p.GetNumber()
def zone_hit(net, layer, pt):
    for z in zones:
        if (net is None or z.GetNetname() == net) and z.IsOnLayer(layer) and z.HitTestFilledArea(layer, pt, 0): return z.GetNetname()
    return None
def pad_hit(net, layer, pt):
    for p in pads_by_net[net]:
        if p.IsOnLayer(layer) and p.HitTest(pt, 0): return p
    return None
def via_hit(net, pt, vs):
    for v in vs:
        d = math.hypot(v.GetPosition().x - pt.x, v.GetPosition().y - pt.y)
        if d <= v.GetWidth(pcbnew.F_Cu) / 2: return v
    return None

# ---------- 1. corner classification
tr_by = collections.defaultdict(list)
for t in tracks: tr_by[(t.GetNetname(), t.GetLayer())].append(t)
via_by = collections.defaultdict(list)
for v in vias: via_by[v.GetNetname()].append(v)
def key(p): return (round(p.x / 1000), round(p.y / 1000))
corners = []
for (net, layer), segs in tr_by.items():
    ends = collections.defaultdict(list)
    for t in segs:
        ends[key(t.GetStart())].append((t, t.GetEnd())); ends[key(t.GetEnd())].append((t, t.GetStart()))
    for k, lst in ends.items():
        J = pcbnew.VECTOR2I(k[0] * 1000, k[1] * 1000)
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                (t1, o1), (t2, o2) = lst[i], lst[j]
                v1 = (o1.x - J.x, o1.y - J.y); v2 = (o2.x - J.x, o2.y - J.y)
                l1 = math.hypot(*v1); l2 = math.hypot(*v2)
                if l1 < 1000 or l2 < 1000: continue
                ang = math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)))))
                if ang > 91 or ang < 1: continue
                w = max(t1.GetWidth(), t2.GetWidth())
                inpad = pad_hit(net, layer, J); atvia = via_hit(net, J, via_by[net])
                # inner-corner probe: along bisector beyond raw copper
                bx = v1[0] / l1 + v2[0] / l2; by = v1[1] / l1 + v2[1] / l2; bl = math.hypot(bx, by)
                d = w / 2 / math.sin(math.radians(ang / 2)) + 0.12 * MM
                probe = pcbnew.VECTOR2I(int(J.x + bx / bl * d), int(J.y + by / bl * d))
                inner = bool(zone_hit(net, layer, probe) or pad_hit(net, layer, probe) or via_hit(net, probe, via_by[net]))
                # outer-corner probe: where a mitred outer edge would have removed copper is not testable; test if outer square is padded by zone/pad
                d2 = w / 2 + 0.08 * MM
                probe2 = pcbnew.VECTOR2I(int(J.x - bx / bl * d2), int(J.y - by / bl * d2))
                outer = bool(zone_hit(net, layer, probe2) or pad_hit(net, layer, probe2) or via_hit(net, probe2, via_by[net]))
                corners.append(dict(net=net, layer=LN[layer], x=k[0] / 1000, y=k[1] / 1000, ang=round(ang, 1), l1=mm(l1), l2=mm(l2), w=mm(w), n=len(lst),
                                    inpad=pname(inpad) if inpad else None, atvia=bool(atvia), inner_filled=inner, outer_covered=outer))
bare = [c for c in corners if not c['inpad'] and not c['atvia']]
print('corners<=90:', len(corners), ' in pad:', sum(1 for c in corners if c['inpad']), ' at via:', sum(1 for c in corners if c['atvia'] and not c['inpad']), ' bare:', len(bare))
for c in sorted(bare, key=lambda c: (c['inner_filled'], c['net'])): print('  ', c)

# ---------- 2. signal path via counts
def seg_dist(a1, a2, b1, b2):
    def pd(p, s1, s2):
        dx, dy = s2[0] - s1[0], s2[1] - s1[1]; l2 = dx * dx + dy * dy
        if l2 == 0: return math.hypot(p[0] - s1[0], p[1] - s1[1])
        t = max(0, min(1, ((p[0] - s1[0]) * dx + (p[1] - s1[1]) * dy) / l2))
        return math.hypot(p[0] - s1[0] - t * dx, p[1] - s1[1] - t * dy)
    def ccw(p, q, r): return (r[1] - p[1]) * (q[0] - p[0]) - (q[1] - p[1]) * (r[0] - p[0])
    if ccw(a1, a2, b1) * ccw(a1, a2, b2) < 0 and ccw(b1, b2, a1) * ccw(b1, b2, a2) < 0: return 0
    return min(pd(a1, b1, b2), pd(a2, b1, b2), pd(b1, a1, a2), pd(b2, a1, a2))
G = collections.defaultdict(list)
def edge(a, c, w):
    G[a].append((c, w)); G[c].append((a, w))
nets = set(t.GetNetname() for t in tracks) | set(v.GetNetname() for v in vias)
allnets = set(pads_by_net.keys())
dangling = []
for net in allnets:
    if net in POWER or net == '': continue
    segs = [t for t in tracks if t.GetNetname() == net]
    P = pads_by_net[net]
    for i, t in enumerate(segs):
        a1 = (t.GetStart().x, t.GetStart().y); a2 = (t.GetEnd().x, t.GetEnd().y)
        for j in range(i + 1, len(segs)):
            u = segs[j]
            if u.GetLayer() != t.GetLayer(): continue
            if seg_dist(a1, a2, (u.GetStart().x, u.GetStart().y), (u.GetEnd().x, u.GetEnd().y)) <= 2000: edge(('s', id(t), net, i), ('s', id(u), net, j), 0)
        for p in P:
            if p.IsOnLayer(t.GetLayer()) and (p.HitTest(t.GetStart(), 0) or p.HitTest(t.GetEnd(), 0)): edge(('s', id(t), net, i), ('p', pname(p)), 0)
        for v in via_by[net]:
            c = (v.GetPosition().x, v.GetPosition().y)
            if seg_dist(a1, a2, c, c) <= v.GetWidth(pcbnew.F_Cu) / 2: edge(('s', id(t), net, i), ('v', id(v), t.GetLayer()), 0)
    for v in via_by[net]:
        ls = list(L.values())
        for a in range(4):
            for c in range(a + 1, 4): edge(('v', id(v), ls[a]), ('v', id(v), ls[c]), 1)
        for p in P:
            if p.HitTest(v.GetPosition(), 0):
                for l in ls:
                    if p.IsOnLayer(l): edge(('v', id(v), l), ('p', pname(p)), 0)
    # same-net small zones joining pads/segments: connect pad<->seg/via if both inside one filled zone island (approx: zone object)
    for z in zones:
        if z.GetNetname() != net: continue
        for layer in L.values():
            if not z.IsOnLayer(layer): continue
            members = []
            for p in P:
                if p.IsOnLayer(layer) and z.HitTestFilledArea(layer, p.GetPosition(), 0): members.append(('p', pname(p)))
            for i, t in enumerate(segs):
                if t.GetLayer() == layer and (z.HitTestFilledArea(layer, t.GetStart(), 0) or z.HitTestFilledArea(layer, t.GetEnd(), 0)): members.append(('s', id(t), net, i))
            for v in via_by[net]:
                if z.HitTestFilledArea(layer, v.GetPosition(), 0): members.append(('v', id(v), layer))
            for m in members[1:]: edge(members[0], m, 0)
# series 2-pin parts
series = []
for f in fps:
    r = f.GetReference()
    if r[0] in 'RDL' and r[1:].isdigit() and len(list(f.Pads())) == 2:
        p1, p2 = list(f.Pads())
        if p1.GetNetname() not in POWER and p2.GetNetname() not in POWER and p1.GetNetname() and p2.GetNetname():
            edge(('p', pname(p1)), ('p', pname(p2)), 0); series.append(r)
def is_passive(n):
    r = n.split('.')[0]; return r[0] in 'RCDL' and r[1:].isdigit() or r.startswith('TP')
padnodes = [n for n in G if n[0] == 'p']
term = [n for n in padnodes if not is_passive(n[1])]
res = []
for s in term:
    dist = {s: 0}; pq = [(0, 0, s)]; cnt = 0
    while pq:
        d, _, u = heapq.heappop(pq)
        if d > dist.get(u, 1e9): continue
        if u != s and u[0] == 'p' and not is_passive(u[1]): continue
        for v, w in G[u]:
            if d + w < dist.get(v, 1e9):
                dist[v] = d + w; cnt += 1; heapq.heappush(pq, (d + w, cnt, v))
    for n, d in dist.items():
        if n[0] == 'p' and n != s and not is_passive(n[1]) and s[1] < n[1]: res.append((d, s[1], n[1]))
res.sort(reverse=True)
print('\nterminal pad pairs:', len(res), ' max vias:', res[0] if res else None)
print('pairs >5 vias:', [r for r in res if r[0] > 5])
print('pairs ==5:', [r for r in res if r[0] == 5][:40])
# pad-to-passive inside net too (any pad pairs)
# unreachable pads
unreach = []
for net, P in pads_by_net.items():
    if net in POWER or net == '' or len(P) < 2: continue
    s = ('p', pname(P[0])); seen = {s}; st = [s]
    while st:
        u = st.pop()
        for v, w in G[u]:
            if v not in seen and not (v[0] == 'p' and v[1].split('.')[0] in series and False): seen.add(v); st.append(v)
    miss = [pname(p) for p in P if ('p', pname(p)) not in seen and p.GetNetname() == net]
    # only count same-net reachability (series edges may add others, harmless)
    if miss: unreach.append((net, miss))
print('nets my graph could not fully trace (zone/geometry limits):', unreach)

# stubs: segment ends not touching anything
stubs = []
for net in allnets:
    if net in POWER or net == '': continue
    segs = [t for t in tracks if t.GetNetname() == net]
    for t in segs:
        for e in (t.GetStart(), t.GetEnd()):
            touch = pad_hit(net, t.GetLayer(), e) or via_hit(net, e, via_by[net]) or zone_hit(net, t.GetLayer(), e)
            if not touch:
                for u in segs:
                    if u is not t and u.GetLayer() == t.GetLayer() and seg_dist((e.x, e.y), (e.x, e.y), (u.GetStart().x, u.GetStart().y), (u.GetEnd().x, u.GetEnd().y)) <= u.GetWidth() / 2: touch = True; break
            if not touch: stubs.append((net, LN[t.GetLayer()], mm(e.x), mm(e.y)))
print('dangling track ends:', stubs)
# vias used on only one layer (signal nets)
lone = []
for net, vs in via_by.items():
    if net in POWER: continue
    for v in vs:
        ls = set()
        for t in tracks:
            if t.GetNetname() == net and seg_dist((t.GetStart().x, t.GetStart().y), (t.GetEnd().x, t.GetEnd().y), (v.GetPosition().x, v.GetPosition().y), (v.GetPosition().x, v.GetPosition().y)) <= v.GetWidth(pcbnew.F_Cu) / 2: ls.add(t.GetLayer())
        for p in pads_by_net[net]:
            if p.HitTest(v.GetPosition(), 0): ls |= {l for l in L.values() if p.IsOnLayer(l)}
        for l in L.values():
            if zone_hit(net, l, v.GetPosition()): ls.add(l)
        if len(ls) < 2: lone.append((net, mm(v.GetPosition().x), mm(v.GetPosition().y), [LN[l] for l in ls]))
print('signal vias connected on <2 layers:', lone)

# ---------- 3. reference plane under signal tracks (E03)
REF = {L['F.Cu']: [L['In1.Cu']], L['B.Cu']: [L['In2.Cu']], L['In2.Cu']: [L['B.Cu'], L['In1.Cu']], L['In1.Cu']: [L['F.Cu'], L['In2.Cu']]}
gz = {l: [z for z in zones if z.GetNetname() == 'GND' and z.IsOnLayer(l)] for l in L.values()}
def gnd_at(l, pt): return any(z.HitTestFilledArea(l, pt, 0) for z in gz[l])
stat = collections.defaultdict(lambda: [0.0, 0.0, 0.0]); bylayer = collections.defaultdict(lambda: [0.0, 0.0])
for t in tracks:
    net = t.GetNetname()
    if net in POWER: continue
    s, e = t.GetStart(), t.GetEnd(); ln = math.hypot(e.x - s.x, e.y - s.y); n = max(1, int(ln / (0.25 * MM)))
    for i in range(n):
        f = (i + 0.5) / n; pt = pcbnew.VECTOR2I(int(s.x + (e.x - s.x) * f), int(s.y + (e.y - s.y) * f)); d = ln / n / MM
        adj = gnd_at(REF[t.GetLayer()][0], pt); anyg = adj or any(gnd_at(l, pt) for l in L.values() if l != t.GetLayer())
        stat[net][0] += d; bylayer[LN[t.GetLayer()]][0] += d
        if not adj: stat[net][1] += d; bylayer[LN[t.GetLayer()]][1] += d
        if not anyg: stat[net][2] += d
print('\nE03 signal length without GND on adjacent ref layer, per layer (total, missing):', {k: [round(x, 1) for x in v] for k, v in bylayer.items()})
worst = sorted(((n, round(v[0], 1), round(v[1], 1), round(v[2], 1)) for n, v in stat.items() if v[1] > 1.0), key=lambda x: -x[2])
print('nets with >1mm lacking adjacent GND (net,total,noAdjGND,noGNDanyLayer):', len(worst))
for w in worst[:45]: print('  ', w)

# ---------- 4. power via clusters
def near(ref, num, net, r):
    p = [p for f in fps if f.GetReference() == ref for p in f.Pads() if p.GetNumber() == num][0]
    c = p.GetPosition()
    return [(mm(v.GetWidth(pcbnew.F_Cu)), mm(v.GetDrillValue())) for v in via_by[net] if math.hypot(v.GetPosition().x - c.x, v.GetPosition().y - c.y) <= r * MM], p.GetNetname()
for ref, num, net, r in [('U1', '7', '+24', 8), ('Q1', '3', '+24', 12), ('Q1', '2', '/VH', 15), ('H1', '1', '/VH', 15), ('C26', '1', '/MOTOR TB6600HG/VMOTOR', 5), ('C50', '1', '/MOTOR TB6600HG/VMOTOR', 5), ('SW1', '2', '+24', 8)]:
    try:
        v, pn = near(ref, num, net, r); print(ref + '.' + num, 'padnet', pn, 'vias', net, 'within', r, 'mm:', len(v), collections.Counter(v))
    except Exception as ex: print(ref, num, 'ERR', ex)
print('+24 vias', collections.Counter((mm(v.GetWidth(pcbnew.F_Cu)), mm(v.GetDrillValue())) for v in via_by['+24']))
print('/VH vias', [(mm(v.GetPosition().x), mm(v.GetPosition().y)) for v in via_by['/VH']])
for ref in ['Q1', 'U1', 'C9', 'C10', 'C13', 'C14', 'M1', 'C26', 'C50', 'U3', 'L4', 'F1', 'SW1']:
    for f in fps:
        if f.GetReference() == ref:
            print(ref, mm(f.GetPosition().x), mm(f.GetPosition().y), [(p.GetNumber(), p.GetNetname()) for p in f.Pads()][:8] if ref != 'M1' and ref != 'U3' else '')
