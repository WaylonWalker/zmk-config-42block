"""Exact native complete matrix guard group checks vs every fixed obstacle.
All nonzero groups require isolation; zero guarantees all members clear."""
from pathlib import Path
import sys,json,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22';A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native';COLD=CAD/'dec26-macro15-latest-cold-source'
sys.path[:0]=[str(COLD),str(COLD/'hardware'),str(CAD/'dec26-hardware-family-review/reset-positive')]
from m4_shcs import M4,positive,pose
from narrow_merged import Narrow,Layout,Slack,mounts,place
from door_m4 import Hardware
from power_holder import holder as power_holder
import reset_positive as RP
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def comp(xs):return cq.Compound.makeCompound(xs)
def co(a,b):return sum(t.Volume()for t in a.intersect(b).Solids())
names=[x+'-'+str(i)for x,k in [('row',3),('column',5)]for i in range(1,k+1)]
q=comp([ld(A/(n+'-'+k+'.step'))for n in names for k in (['guard','splice-guard','diode-branch-access-guard'] if n.startswith('row')else ['guard','splice-guard'])])
fixed={n:ld(D/(n+'.step'))for n in ('withdrawal','main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','sled-M4-reinforced-case-crop','new-service-crop','pack','clearance','bottom-cover','battery-door','sled-screws')}
L=Layout(width=Narrow().stock_width,back=Narrow().back_y);s=Slack();H=Hardware()
fixed['reset-holder']=place(RP.holder(),L.reset_x+s.reset_shift_y*0,L.reset_y+s.reset_shift_y,270)
fixed['power-holder']=place(power_holder().rotate((0,0,0),(1,0,0),-90),L.power_x,L.front,0,L.power_z)
fixed['cover-screws']=comp([pose(positive(M4(),False),(x,y,H.seat_z),(0,0,1))for x,y in mounts(Narrow())+[(44.5,-53.5)]])
tailmap=json.loads((CAD/'dec26-nrf-four-strip-sled/actual-solder-tail-guard-map.json').read_text())['rows']
fixed['all26-tail-guards']=comp([cq.Solid.makeCylinder(r['guard_d_mm']/2,r['guard_z'][1]-r['guard_z'][0],V(*r['xyz'][:2],r['guard_z'][0]))for r in tailmap])
groups=[['withdrawal'],['new-service-crop'],['sled-M4-reinforced-case-crop'],['main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','all26-tail-guards'],['pack','clearance','reset-holder','power-holder'],['bottom-cover','battery-door','sled-screws','cover-screws']]
r={'static_groups':[],'all_eight_withdrawal_tail_guard_min_clearance_mm':{}}
def save():(A/'static-group-audit.json').write_text(json.dumps(r,indent=2))
for g in groups:
 t=comp([fixed[k]for k in g]);x=co(q,t);row=dict(obstacles=g,net_count=8,measured_overlap_mm3=x)
 print(row,flush=True);r['static_groups'].append(row);save()
for n in names:
 t=ld(A/(n+'-guard.step'));d=t.distance(fixed['withdrawal'])
 r['all_eight_withdrawal_tail_guard_min_clearance_mm'][n]=d
 print('withdrawal clearance',n,d,flush=True);save()
