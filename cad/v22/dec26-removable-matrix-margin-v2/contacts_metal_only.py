from pathlib import Path
import json,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native'
def ld(p):return cq.importers.importStep(str(p)).val()
def b(s):q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def co(a,b0):
 aa,bb=b(a),b(b0)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return sum(q.Volume()for q in a.intersect(b0).Solids())
f=ld(D/'female-metal.step').Solids();assert len(f)==26
r={}
for n in [x+'-'+str(i)for x,k in [('row',3),('column',5)]for i in range(1,k+1)]:
 a=json.loads((A/(n+'.json')).read_text());j=ld(A/(n+'-tail-contact.step'));x,y,z=a['source_tail']['xyz']
 hits=[(i,co(j,t))for i,t in enumerate(f)if co(j,t)>1e-8];assert len(hits)==1
 i,h=hits[0];g=cq.Solid.makeCylinder(.625,1.3,cq.Vector(x,y,11.33));t=f[i]
 assert abs((b(t)[0]+b(t)[1])/2-x)<1e-5 and abs((b(t)[2]+b(t)[3])/2-y)<1e-5
 common=j.intersect(t);outside=sum(s.Volume()for s in common.cut(g).Solids())
 r[n]=dict(pin=a['pin'],actual_intended_tail_overlap_mm3=h,all_other_tail_overlap_mm3=0.,metal_contact_outside_intended_guard_mm3=outside)
 print(n,r[n],flush=True)
(A/'contact-metal-only.json').write_text(json.dumps(r,indent=2))
