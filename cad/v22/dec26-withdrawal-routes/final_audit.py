"""Exact native route candidate replay."""
from pathlib import Path
import sys,json,math,itertools,os
import cadquery as cq,numpy as np
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
ROOT=Path(os.environ['PROOF_OUTPUT']).resolve();CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22';COLD=CAD/'dec26-macro15-latest-cold-source';HAR=CAD/'dec26-macro15-removable-sled-power-reset'
for _p,_digest in json.loads(Path(__file__).with_name('source-sha256.json').read_text()).items():
 assert __import__('hashlib').sha256((CAD.parent.parent/_p).read_bytes()).hexdigest()==_digest,_p
(ROOT/'power-harness').mkdir(parents=True,exist_ok=True);os.chdir(ROOT)
sys.path[:0]=[str(p) for p in [HAR/'source',COLD]]
from wire_geometry_helper import native_path,sweep
D=ROOT/'native'
def ld(n):return cq.importers.importStep(str(D/(n+'.step'))).val()
def b(s):q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def v(s):return sum(q.Volume()for q in s.Solids())
def co(a,b0):
 aa,bb=b(a),b(b0)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return v(a.intersect(b0))
paths={n:w['points']for n,w in json.loads((HAR/'audit/mechanical-removable-sled-power-reset-candidate.json').read_text())['paths'].items()}
guards={n:sweep(native_path(p,2)[0],.4)for n,p in paths.items()}
from itertools import combinations
from cadquery import Vector as V
from m4_shcs import M4,positive,pose
from narrow_merged import Narrow,Layout,Slack,mounts,place
from door_m4 import Hardware
from battery import Battery
from power_holder import holder as power_holder
sys.path.insert(0,str(CAD/'dec26-hardware-family-review/reset-positive'))
import reset_positive as RP
names=['withdrawal','main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','sled-M4-reinforced-case-crop','new-service-crop','pack','clearance','bottom-cover','battery-door','sled-screws']
ob={n:ld(n)for n in names}
L=Layout(width=Narrow().stock_width,back=Narrow().back_y);s=Slack()
ob['reset-holder']=place(RP.holder(),L.reset_x,L.reset_y+s.reset_shift_y,270)
ob['power-holder']=place(power_holder().rotate((0,0,0),(1,0,0),-90),L.power_x,L.front,0,L.power_z)
H=Hardware()
ob['all-cover-screws']=cq.Compound.makeCompound([pose(positive(M4(),False),(x,y,H.seat_z),(0,0,1))for x,y in mounts(Narrow())+[(44.5,-53.5)]])
# Source stationary solder-tail guard map exactly as T3.
rows=json.loads((CAD/'dec26-nrf-four-strip-sled/actual-solder-tail-guard-map.json').read_text())['rows']
tails={str(i):cq.Solid.makeCylinder(r['guard_d_mm']/2,r['guard_z'][1]-r['guard_z'][0],V(*r['xyz'][:2],r['guard_z'][0]))for i,r in enumerate(rows)}
names=['battery-negative-direct','switch-positive-return']
historical={n:paths[n]for n in names}
from routes import replacements
paths.update(replacements(paths))
new={}
R={'scope':'Native local service-route candidate with source cold crop+mount and independent archived historical local case; not full assembled final body certification, no mechanical geometry edits.','motion':'Rigid Z−10..0, source full populated PCB and male strip conservative native envelope, USB cable removed; cover removed for service','historical_collision':{},'new':{},'wire_pairs':{}}
pcb=ld('pcb')
for n in names:
 old=sweep(native_path(historical[n],2)[0],.4)
 R['historical_collision'][n]={'keepout':co(old,ob['withdrawal']),'PCB at -2.1 mm':co(old,pcb.translate((0,0,-2.1))),'PCB at -2.5 mm':co(old,pcb.translate((0,0,-2.5)))}
 print('old',n,R['historical_collision'][n],flush=True)
for n,p in paths.items():
 w,r=native_path(p,2.0);g=sweep(w,.4);wire=sweep(w,.35);new[n]=g
 r0=dict(points=p,length_mm=w.Length(),min_bend_radius_mm=min(r),guard_OD_mm=.8,wire_OD_mm=.7,
   overlap={k:co(g,t)for k,t in ob.items()},
   keepout_clearance_mm=g.distance(ob['withdrawal']),
   tail_guard_overlaps={k:co(g,t)for k,t in tails.items()},
   pcb_motion_samples_mm3={str(z):co(g,pcb.translate((0,0,z)))for z in (0,-1,-2.1,-2.5,-3,-5,-7.5,-10)})
 R['new'][n]=r0
 cq.exporters.export(g,str(D/(n+'-final-guard.step')));cq.exporters.export(wire,str(D/(n+'-final-wire.step')))
 print('NEW',n,json.dumps(r0),flush=True)
 (D/'final-audit-progress.json').write_text(json.dumps(R,indent=2))
for (n,g),(m,h) in combinations(new.items(),2):
 R['wire_pairs'][n+' / '+m]={'overlap':co(g,h),'minimum_guard_clearance_mm':g.distance(h)}
 print(n,m,R['wire_pairs'][n+' / '+m],flush=True)
(D/'final-audit.json').write_text(json.dumps(R,indent=2))
