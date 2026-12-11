from pathlib import Path
import json
from kcp.sexpr import Node,loads
from kcp.footprints import fmt
def apply_overlay(builder, path):
    art=json.loads(Path(path).read_text())
    for ref,xy in art['moves'].items():
        n=builder.footprint(ref).get('at');n[1]=fmt(xy[0]);n[2]=fmt(xy[1])
    for ref,source in art['references'].items():
        f=builder.footprint(ref)
        for p in list(f.all('property')):
            if p[1]=='Reference':f.remove(p)
        f.append(loads(source))
        for t in list(f.all('fp_text')):
            if t.value('layer')=='F.Fab':f.remove(t)
        for t in art['fab_texts'][ref]:f.append(loads(t))
    for n in list(builder.tree):
        if isinstance(n,Node) and (n.name=='gr_text' and n.numbers('at')[1]<115 or n.name=='gr_poly' and n.value('layer')=='F.SilkS'):
            builder.tree.remove(n)
    for n in art['board_artwork']:builder.tree.append(loads(n))
