from pathlib import Path
import json,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native'
def ld(p):return cq.importers.importStep(str(p)).val()
def b(s):q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def v(s):return sum(q.Volume()for q in s.Solids())
def co(a,b0):
 aa,bb=b(a),b(b0)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return v(a.intersect(b0))
V=cq.Vector
fixed={n:ld(D/(n+'.step'))for n in ('withdrawal','main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','sled-M4-reinforced-case-crop','new-service-crop','pack','clearance','bottom-cover','battery-door','sled-screws')}
female=fixed['female-metal'].Solids();assert len(female)==26
rep={}
for n in [x+'-'+str(i)for x,k in [('row',3),('column',5)]for i in range(1,k+1)]:
 r=json.loads((A/(n+'.json')).read_text());j=ld(A/(n+'-tail-contact.step'))
 x,y,z=r['source_tail']['xyz'];wanted=[t for t in female if abs((b(t)[0]+b(t)[1])/2-x)<1e-5 and abs((b(t)[2]+b(t)[3])/2-y)<1e-5];assert len(wanted)==1
 g=cq.Solid.makeCylinder(.625,1.3,V(x,y,11.33))
 hit=co(j,wanted[0]);others=sum(co(j,t)for t in female if t is not wanted[0]);actual=j.intersect(wanted[0]);outside=v(actual.cut(g))if actual.Solids() else 0.
 tc={k:co(j,t)for k,t in fixed.items()if k!='female-metal'}
 rep[n]=dict(pin=r['pin'],target_tail_xyz=r['source_tail']['xyz'],intentional_target_metal_overlap_mm3=hit,adjacent_metal_overlap_mm3=others,outside_intended_tail_guard_mm3=outside,other_obstacle_overlap_mm3=tc)
 print(n,rep[n],flush=True);(A/'fast-contact-audit.json').write_text(json.dumps(rep,indent=2))
