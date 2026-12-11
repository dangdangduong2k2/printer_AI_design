"""Placement revision: explicit functional blocks; no free packing or routing.
Coordinates are mm from board top-left. Top edge is the product connector panel.
"""
from pathlib import Path
import sys,os,json,copy,math,collections,itertools,hashlib
W=Path(__file__).resolve().parent;O=W.parent
# Protect routed user work from the archived placement-only generator.
if (O/'schematic.kicad_pcb').exists():
 import re
 assert not re.search(r'(?m)^\s*\((?:segment|via|zone)\b',(O/'schematic.kicad_pcb').read_text()), 'Routed board exists. Use routing-build/rebuild_power.py to create a separate review copy.'

sys.path.insert(0,os.environ.get('KCP_SKILL',str(Path.home()/'.codex/skills/kicad-clean-pcb')))
# Project-local footprint and model libraries are bundled.
from kcp.sexpr import Node,QStr,load,loads,dumps
from kcp.footprints import FootprintLibrary,place_footprint,stable_uuid,fmt
from kcp.board import BoardBuilder
from kcp.geometry import to_board,bbox_of
from kcp.place import row,array
P=json.loads((W/'source-parts.json').read_text(encoding='utf-8'))
prior=json.loads((W/'baseline-placement.json').read_text(encoding='utf-8'))
P={r:p for r,p in P.items() if p['on_board']}; lib=FootprintLibrary(O);templates={};groups=copy.deepcopy(prior['groups'])
groups['PRINT'].remove('J2');groups['RS232'].append('J2')
for r,p in P.items():
 p['group']=next(g for g,rr in groups.items() if r in rr)
 if p['footprint']:templates[r]=copy.deepcopy(lib.load(p['footprint']))
 else:
  templates[r]=copy.deepcopy(lib.load('layout_pending:RESERVED_'+r))
  p['courtyard']=prior['placement'][r]['bbox']
  q=BoardBuilder.new();q.add_footprint(place_footprint(templates[r],'layout_pending:RESERVED_'+r,r,(0,0)))
  p['courtyard']=q.board().footprints[0].courtyard_bbox()
assert not list(O.glob('~*.lck')), 'Close KiCad before rebuilding.'
for fn,digest in json.loads((W/'schematic-hashes.json').read_text()).items():
 assert hashlib.sha256((O/fn).read_bytes()).hexdigest()==digest, 'Schematic changed; update source-parts before rebuilding'
placed={}
model_overrides=json.loads((W/'model-overrides.json').read_text(encoding='utf-8'))
for r,desc in model_overrides.items():
 for m in list(templates[r].all('model')):templates[r].remove(m)
 for txt in desc['models']:templates[r].append(loads(txt))
def origin(r,x,y,a=0):
 assert r not in placed,r
 placed[r]=(round(x,6),round(y,6),a)
def center(r,x,y,a=0):
 bb=P[r]['courtyard'];cx=(bb[0]+bb[2])/2;cy=(bb[1]+bb[3])/2
 dx,dy=to_board((0,0),a,(cx,cy));origin(r,x-dx,y-dy,a)
def crow(refs,x,y,pitch=2.5,axis='x',a=90):
 for r,at in row(refs.split(),(x,y),pitch,axis,a).items():center(r,*at)

# Panel X datums and screw centers fixed. J2 flange front moved to Y=0 (origin6.35).
for r in ['J3','J2','J4','SW1']:
 p=prior['placement'][r];origin(r,p['x'],p['y'],p['rotation'])
origin('PUSB1',74,-2.8,0) # BF90 body centreline x74; mouth overhang2.8, from product drawing.
origin('JDC1',88.5,10.9,180) # PJ-102AH mouth datum13.7mm from pin1 -> front atY=-2.8.

# USB host: ESD at connector, series termination toward MCU. P4 and its own RC stay together.
center('D3',6.5,19.5);crow('D15 D16',5.1,23,2.2,a=90);center('D14',10.7,20,90)
crow('R84 R86',5.1,27,2.5,a=90)
center('P4',6.2,34,90);center('R19',14,32,90);center('R17',14,36,90)

# RS232 charge pump, local bypass and TVS are arranged around actual IC sides.
center('U2',29,24,90);center('D7',25,15.5);center('D8',33,15.5)
center('C12',25.5,19,0);center('C11',21.5,27,90);center('C48',29.5,19,0)
center('C49',39,19,90);center('C44',25.5,30,90);center('C45',29,30,90)
crow('R13 R14',37,23,3,axis='y',a=0)

# Ethernet: MDI points to RJ45; SPI points to MCU. Crystal directly below XI/XO.
center('U12',55,30,270);center('U5',55,39.2)
crow('C17 C18',51,23.5,4,a=0)
crow('C19 C20 C21 C22',62,27,2.7,axis='y',a=180)
crow('C30 C36',58,21,2.5,a=90);crow('R60 R62',65,18.5,2.5,a=90)
crow('R67 R71',48.5,21,4,a=0);center('C37',65.5,22,0);center('C39',45,18,90);center('R68',45,22,90)
center('C40',58.8,42,0);center('C41',62,39,90);center('R61',64.7,27,90)
crow('C29 C32',51.8,38.5,6.4,a=90);center('R57',55,36.3,0)
crow('R54 R56 R58',45,26,2.5,axis='y',a=0);crow('R81 R63',45,34,2.5,axis='y',a=0)
crow('R66 R69',66,31,3,axis='y',a=0);center('R72',64,43)
center('IC2',54,47,0);crow('C31 C43',47.5,40,3,axis='y',a=0);center('L4',60,46,90)
crow('C38 C42 C46 C47',48,52,4,a=0)

# USB device / CH340 block. Keep ESD beside the port and bypass beside supply pins.
center('D5',74,16.5);crow('D12 D13',71,20,2.5,a=90);center('D9',78,16.5,90)
center('U4',74,25,90);crow('C56 C57',72.5,30,3,a=90);center('D6',79,25,90);center('R28',79,29,90)

# Buck: input caps -> U1/Schottky -> inductor -> output caps. Noisy loop stays at upper right.
center('U1',94,24,180);center('L1',105.5,23)
center('C9',90.3,17,90);center('C10',94,17,90);center('C1',98.5,18,90)
center('D1',96,30);center('C2',104,33.5);center('C8',113,39.5)
center('C3',110,31,90);center('D10',104,41,0);center('D11',104,46,0)
crow('R1 R2',87,23,2.5,axis='y',a=0);crow('R82 R83',87,29,2.5,axis='y',a=0)
center('C28',94,41);center('IC1',82,39,0);center('C4',82,44.5);center('C5',82,33.5)
crow('C52 C53 C54 C55',97.5,50,4,a=0)
center('LED1',100,14,0);center('R3',96,14,0)

# MCU, reset and boot. External-antenna module: no invented PCB antenna keepout.
center('M1',28,44,90);crow('C13 C14',16,47,3,axis='y',a=0)
center('S1',21,60);center('S2',33,60)
crow('R39 C15',20,56,4,a=0);crow('R40 C16',32,56,4,a=0)

# RFID and panel I/O remain near the left edge, grouped with their own connector.
center('P1',6,66,90);crow('R99 R15 R16',13.8,58,4,axis='y',a=90)
center('B1',23,68);center('Q3',32,68);center('D4',32,64);center('R18',37,68);center('R22',32,72)
crow('C59 C60 C61 C62',42,63,3.5,axis='y',a=0)
center('P3',6.2,88,90);center('Q2',14,80);center('Q4',14,85)
center('R20',17,80,90);center('R21',17,84,90);center('R23',13.5,74,90);center('R24',16,74,90)

# TCA9535. Two resistor rows follow the IC banks, address pulls on the address-pin side.
center('U9',60,63,180)
crow('R87 R88 R89 R90 R91',51.5,59,2.5,axis='y',a=0)
crow('R124 R125',47.5,64,4,axis='y',a=90)
crow('R92 R93 R94',55,70.5,3,a=90)
crow('R126 R127 R128 R129 R130',67.5,59,2.5,axis='y',a=0)
crow('R131 R132 R133',55,55,4,a=90)
crow('R95 R96',70.8,55,3,a=90)
center('C69',54.5,66,90);center('C68',54.5,62,90)

# Three sensor channels use one relative placement template. Identical roles stay aligned.
# Body centres of the wider, lower 3386P pots share Y=94; replacement pads remain reachable.
roles=[['U13','C67','C70','R34','R36','R37','R100','R101','R102','RV1','RV4','R109','R110','R111'],
       ['U14','C66','C71','R35','R31','R32','R103','R104','R105','RV2','RV5','R112','R113','R114'],
       ['U15','C65','C72','R33','R41','R38','R106','R107','R108','RV3','RV6','R115','R116','R117']]
template={'IC':(0,0,0),'DECOUPLE':(4,0,0),'FILTER_C':(4,4,0),'PULLUP':(8,4,90),'LIMIT':(8,0,90),
 'OUT_R':(-5,-3,0),'FILTER_R':(8,7,0),'SET_R':(-4,3.5,90),'HYST':(-1,3.5,90),
 'THRESH':(-4,14,0),'LED':(7,14,0),'FIXED_TOP':(-5,7,0),'FIXED_BOTTOM':(-1,7,0),'FIXED_LED':(3,7,90)}
for i,refs in enumerate(roles):
 x=23+22*i;y=80
 for r,at in zip(refs,template.values()):center(r,x+at[0],y+at[1],at[2])
center('P7',19,105);center('P8',30,105);center('P5',46,105);center('P6',65,105)

# Motor local support follows actual TB6600 pad functions, not reference number.
origin('U3',108,59,270);center('P2',113,108)
center('F1',104,54);center('C25',96,60);center('C26',104,64,180);center('C50',104,78,180)
center('R11',101,73,180);center('R12',101,69,180);center('C51',104,82,180)
center('C24',104,61,180);center('TP1',91,66);center('R6',95,67)
center('R5',104,57);center('TP2',89,53);center('R7',104,87);center('TP3',104,90);center('TP4',115,90)
center('R120',104,84.5);crow('R121 R122 R123',89,71,3,a=90)
center('RV7',84,63);crow('R8 R9',80.5,55.5,6,a=90);crow('R118 R119',80.5,70,6,a=90)

# Printhead interface: matching series/pulldown rows, logic receiver and power switch.
origin('H1',91,107,0);center('U8',84,81,180);center('C6',96,87.5)
center('Q1',110,96);center('D2',101,96);center('R42',101,99)
center('Q5',95,96);center('R46',101,93.5);center('R48',98,99,90);center('R50',95,100)
center('Q6',76,74);center('R78',72,74);center('R85',76,69);center('R76',76,71.3,0)
crow('R59 R64 R70 R74',81,94.5,3.3,a=90)
crow('R73 R75 R77 R79',81,98.5,3.3,a=90)
crow('R4 R44 R49 R52',91.5,77.3,2.7,a=90)
crow('R10 R47 R51 R53',91.5,80.8,2.7,a=90)
center('R55',92,102.5);center('R65',82,90.5,0)
center('R45',80,102.5);center('R43',74.3,102.5,0);center('C35',74.3,105,0);center('C58',74.3,107.5,0)
center('C63',84,102.5);center('C64',88,102.5)

# Compact placement adjustments, kept separate from the functional templates.
def reset(r,x,y,a=0):
 del placed[r];center(r,x,y,a)
reset('L1',105.7,23)
reset('P1',6,64.4,270) # FFC mouth toward left edge; pin1 is upper end of pad row.
reset('R43',73,102.5)
reset('C35',73,105)
reset('C58',73,107.5)
reset('R12',101,68,180) # Increase the gap between the two power sense resistors.

assert set(P)==set(placed),(set(P)-set(placed),set(placed)-set(P))
b=BoardBuilder.new(copper=4,title='Printer PCB - compact functional blocks',revision='PLACEMENT-04',date='2026-12-08')
outline=[(0,0),(120,0),(120,115),(0,115)]
for a,z in zip(outline,outline[1:]+outline[:1]):b.add_line(a,z,'Edge.Cuts',.05)
def unique(node,ref,path=''):
 for i,c in enumerate(node):
  if isinstance(c,Node):
   if c.name=='uuid':c[1]=QStr(stable_uuid('printer-placement',ref,path,i))
   else:unique(c,ref,path+'/'+str(i))
for r,p in P.items():
 x,y,a=placed[r];pending=not p['footprint'];fields={k:str(v) for k,v in p['fields'].items() if k not in ['Reference','Value','Footprint']}
 fields['Model3D_Status']=model_overrides[r]['status']
 if pending:fields.update(Geometry_Status='UNVERIFIED_RESERVATION_NO_PADS',SourceReference=r,ExpectedPinCount=str(len(p['pins'])))
 fp=place_footprint(templates[r],p['footprint'] or 'layout_pending:RESERVED_'+r,r,(x,y),a,nets={} if pending else p['pins'],fields=fields,value=p['value'],path=None if pending else p['path'],board_only=pending)
 if p['dnp']:fp.get('attr').append('dnp')
 if r in ['J3','J2','J4','PUSB1','JDC1','SW1']:fp.append(Node(['locked','yes']))
 for prop in fp.all('property'):
  if str(prop[1])=='Reference':prop.get('layer')[1]=QStr('F.Fab')
  if str(prop[1])=='Value' and prop.get('hide') is None:prop.append(Node(['hide','yes']))
 unique(fp,r);b.add_footprint(fp)
for r,at in prior['board_only_holes'].items():
 fp=place_footprint(lib.load('MountingHole:MountingHole_3.2mm_M3'),'MountingHole:MountingHole_3.2mm_M3',r,at,value='M3 NPTH3.2',board_only=True);fp.append(Node(['locked','yes']));unique(fp,r);b.add_footprint(fp)

# Function names: place accessible sensor labels below connectors; crowded block names on assembly drawing.
for text,xy in [('USB HOST',(6.5,31)),('RS232',(28,34)),('ETHERNET',(54,16)),('USB-B',(74,33)),('POWER',(96,11)),('ESP32',(28,53)),('RFID',(6,51)),('I2C IO',(60,75)),('MOTOR',(92,57)),('GAP1',(23,113)),('GAP2',(46,113)),('RIBBON',(65,113)),('PRINTHEAD',(100,113))]:
 b.add_text(text,xy,'Dwgs.User' if text in ['ETHERNET','MOTOR','ESP32','RS232'] else 'F.SilkS',1,.15)
for i in range(3):
 x=23+22*i
 b.add_text('THR',(x-4,100.5),'F.SilkS',1,.15);b.add_text('LED',(x+7,100.5),'F.SilkS',1,.15)
for r in ['RV7','P2','P3','P4','P1']:
 x,y,_=placed[r];b.add_text(r,(x,y),'Dwgs.User',1,.15)
b.add_text('120 x 115 mm / 4 LAYERS / PLACEMENT ONLY',(60,120),'Dwgs.User',1.2,.18)
b.add_text('MH1 Y=20 PROPOSED; P1 F-FPC1M12P-B310 / ZK EXTERNAL',(60,123),'Dwgs.User',1,.15)
b.add_rect((117.5,52),(126,88),'Dwgs.User',.15)
from overlay_artwork import apply_overlay
apply_overlay(b, W/'overlay-artwork.json')
model=b.board();boxes={f.ref:f.courtyard_bbox() for f in model.footprints}
def overlap(a,c,margin=0):return a[0]<c[2]+margin and a[2]>c[0]-margin and a[1]<c[3]+margin and a[3]>c[1]-margin
hits=[(r,s) for (r,a),(s,c) in itertools.combinations(boxes.items(),2) if a and c and overlap(a,c)]
screw=[]
for r,a in boxes.items():
 if r.startswith('MH'):continue
 for h,(x,y) in prior['board_only_holes'].items():
  if overlap(a,(x-4,y-4,x+4,y+4)):screw.append((r,h))
edge=[(r,bb) for r,bb in boxes.items() if bb and r not in ['J3','J2','J4','PUSB1','JDC1','SW1'] and (bb[0]<.5 or bb[1]<.5 or bb[2]>119.5 or bb[3]>114.5)]
report=copy.deepcopy(prior);report.update(board_size_mm=[120,115],placement={},groups=groups,fixed_placement_collisions=hits,screw_access_collisions=screw,edge_collisions=edge,verified_footprints=sum(bool(p['footprint']) for p in P.values()),unresolved_reservations=[r for r,p in P.items() if not p['footprint']])
report.update(main_body_size_mm=[120,115],overall_size_mm=[120,115],outline_points_mm=outline,module_mount=None)
for r,(x,y,a) in placed.items():report['placement'][r]={'x':x,'y':y,'rotation':a,'bbox':boxes[r],'fixed':True,'group':P[r]['group'],'placeholder':not bool(P[r]['footprint'])}
(W/'placement.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
b.save(W/'schematic.kicad_pcb')
print(json.dumps({'overlaps':hits,'screw_access':screw,'edge':edge,'counts':len(placed)},indent=2))

assert not hits and not screw and not edge, 'Placement checks failed'
print('Candidate only; main PCB not overwritten.')
