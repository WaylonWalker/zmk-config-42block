"""Audits actual candidate guards, real stationary nominal female-tail contacts,
all matrix/power pairs, complete source field/body regions and native hardware.
No actual physical solder or purchased hardware claimed."""
from pathlib import Path
import sys,json,itertools,math,os
import cadquery as cq,numpy as np
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22';A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native';COLD=CAD/'dec26-macro15-latest-cold-source'
for _p,_sha in json.loads(Path(__file__).with_name('source-sha256.json').read_text()).items():
 assert __import__('hashlib').sha256((CAD.parent.parent/_p).read_bytes()).hexdigest()==_sha,_p
sys.path[:0]=[str(COLD),str(COLD/'hardware'),str(CAD/'dec26-hardware-family-review/reset-positive')]
from m4_shcs import M4,positive,pose
from narrow_merged import Narrow,Layout,Slack,mounts,place
from door_m4 import Hardware
from power_holder import holder as power_holder
import reset_positive as RP
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def b(s):q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def v(s):return sum(q.Volume()for q in s.Solids())
def co(a,b0):
 aa,bb=b(a),b(b0)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return v(a.intersect(b0))
def comp(xs):return cq.Compound.makeCompound(list(xs))
names=['row-1','row-2','row-3','column-1','column-2','column-3','column-4','column-5']
fixed={n:ld(D/(n+'.step'))for n in ('withdrawal','main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','sled-M4-reinforced-case-crop','new-service-crop','pack','clearance','bottom-cover','battery-door','sled-screws')}
L=Layout(width=Narrow().stock_width,back=Narrow().back_y);s=Slack();H=Hardware()
fixed['reset-holder']=place(RP.holder(),L.reset_x,L.reset_y+s.reset_shift_y,270)
fixed['power-holder']=place(power_holder().rotate((0,0,0),(1,0,0),-90),L.power_x,L.front,0,L.power_z)
fixed['cover-screws']=comp(pose(positive(M4(),False),(x,y,H.seat_z),(0,0,1))for x,y in mounts(Narrow())+[(44.5,-53.5)])
power={n:ld(D/(n+'-final-guard.step'))for n in ('battery-positive-feed','switch-positive-return','battery-negative-direct','reset-RST','reset-GND')}
tailmap=json.loads((CAD/'dec26-nrf-four-strip-sled/actual-solder-tail-guard-map.json').read_text())['rows']
tails={i:cq.Solid.makeCylinder(r['guard_d_mm']/2,r['guard_z'][1]-r['guard_z'][0],V(*r['xyz'][:2],r['guard_z'][0]))for i,r in enumerate(tailmap)}
female=fixed['female-metal'].Solids();assert len(female)==26
G={};J={};W={}
rep=dict(scope='Bounded source-native mechanical routes to stationary female tails on reference13 model; case unchanged, physical connector/diode fitting, actual solder/strain relief and electrical continuity not certified',nets={},matrix_pairs={},matrix_power_pairs={},contacts={})
def save():
 (A/'assembly-audit-progress.json').write_text(json.dumps(rep,indent=2)+'\n')
for n in names:
 r=json.loads((A/(n+'.json')).read_text());g=ld(A/(n+'-guard.step'));s=ld(A/(n+'-splice-guard.step'));a=ld(A/(n+'-bare.step'));f=ld(A/(n+'-flex.step'));j=ld(A/(n+'-tail-contact.step'));pieces=[g,s]
 if n.startswith('row'):pieces.append(ld(A/(n+'-diode-branch-access-guard.step')))
 q=comp(pieces);G[n]=q;J[n]=j;W[n]=g
 # Use full native route (not truncated search fanout), and the source
 # field audit separately covers exact case y>=−44.
 obs={k:co(q,t)for k,t in fixed.items()}
 rr=dict(**r,obstacle_overlap_mm3=obs,continuous_withdrawal_min_distance_mm=g.distance(fixed['withdrawal']),all_26_tail_guard_overlap_mm3={str(i):co(q,t)for i,t in tails.items()},field=json.loads((A/(n+'-field-audit.json')).read_text())if(A/(n+'-field-audit.json')).exists()else None)
 rep['nets'][n]=rr;print('NET',n,json.dumps(rr),flush=True);save()
 # The intentional bare 30AWG contact overlaps exactly one real modeled
 # stationary female metal part; check individual target and every other.
 xyz=r['source_tail']['xyz'];wanted=[t for t in female if abs((b(t)[0]+b(t)[1])/2-xyz[0])<1e-5 and abs((b(t)[2]+b(t)[3])/2-xyz[1])<1e-5];assert len(wanted)==1
 tr=next(i for i,t in tails.items()if abs((b(t)[0]+b(t)[1])/2-xyz[0])<1e-5 and abs((b(t)[2]+b(t)[3])/2-xyz[1])<1e-5)
 hit=co(j,wanted[0]);others=sum(co(j,t)for t in female if t is not wanted[0]);tc={k:co(j,t)for k,t in fixed.items()if k!='female-metal'}
 # The bare proxy intentional metal common is within the source tail guard.
 actual=j.intersect(wanted[0]);outside=v(actual.cut(tails[tr])) if actual.Solids() else 0
 rep['contacts'][n]={'target_pin':r['pin'],'target_tail_xyz':xyz,'actual_target_metal_overlap_mm3':hit,'adjacent_female_metal_overlap_mm3':others,'contact_outside_target_guard_metal_mm3':outside,'other_obstacle_overlap_mm3':tc,'physical_scope':'targeted nominal contact only; solder iron/joint real fit unverified; pre-wire removable sled outside case'}
 print('CONTACT',n,json.dumps(rep['contacts'][n]),flush=True);save()
for (n,g),(m,h) in itertools.combinations(G.items(),2):
 # Include actual individual terminal contact solids against all other nets.
 x=co(g,h)+co(J[n],h)+co(g,J[m])+co(J[n],J[m])
 rep['matrix_pairs'][n+' / '+m]={'overlap_mm3':x,'main_guard_min_distance_mm':W[n].distance(W[m])}
 print('PAIR',n,m,rep['matrix_pairs'][n+' / '+m],flush=True);save()
for n,g in G.items():
 for m,h in power.items():
  x=co(g,h)+co(J[n],h);rep['matrix_power_pairs'][n+' / '+m]={'overlap_mm3':x,'main_guard_min_distance_mm':W[n].distance(h)}
  print('POWERPAIR',n,m,rep['matrix_power_pairs'][n+' / '+m],flush=True);save()
(A/'assembly-audit.json').write_text(json.dumps(rep,indent=2)+'\n')
