import json,sys,csv
o=json.load(open(sys.argv[1],encoding='utf-8'))['entries']; n=json.load(open(sys.argv[2],encoding='utf-8'))['entries']; n6=json.load(open(sys.argv[3],encoding='utf-8'))['entries']
key=lambda r:(r['kind'],r['name'],r['layer'],r['x'],r['y'])
O={key(r):r for r in o}; N={key(r):r for r in n}; N6={key(r):r for r in n6}
m=lambda r: r['corners'][0] if r and r['corners'] else 180
ch=[(k,m(O.get(k)),m(N[k])) for k in N if abs(m(O.get(k))-m(N[k]))>0.5]
print('entries whose min chord angle changed old->new:',len(ch))
for k,a,b in sorted(ch,key=lambda x:x[2]): print('  ',k[1],k[2],(k[3],k[4]),'%.1f -> %.1f'%(a,b),'| base0.06:',m(N6.get(k)), N[k].get('pts'))
# Codex's 31
rows=list(csv.reader(open(sys.argv[4],encoding='utf-8-sig')))
print(rows[0])
for r in rows[1:]:
    x=float(r[2]);y=float(r[3]); c=[k for k in N if k[0]=='SMD' and k[1]==r[0] and abs(k[3]-x)<0.02 and abs(k[4]-y)<0.02]
    print('  ',r[0],r[1][:22],'codex before/after',r[4],r[6],'| chord old/new/new0.06:',[(m(O.get(k)),m(N[k]),m(N6.get(k))) for k in c])
