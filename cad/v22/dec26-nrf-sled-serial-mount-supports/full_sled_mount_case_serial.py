"""Explicit two native collar/pilot source operations on latest native Macro15 case.
No original donor geometry or mesh repair. Preserve prior case."""
from socket_sled_native_v2 import *
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
from native_internal_m4_mounts import InternalM4,pilot
sys.path.insert(0,str(S/'macro15/hardware'));from nrf_holder import posts,Holder
import json
D=R/'full-mount-successor';D.mkdir(exist_ok=True)
old=cq.importers.importStep(str(S/'macro15/narrow-merged/reset-harness-successor/case.step')).val()
ip=InternalM4();axes=[(-47,-48.9),(-25,-48.9)]
oldposts=[q.rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))for q in posts(Holder())]
collars=[cq.Solid.makeCylinder(ip.insert_radius+ip.guard_wall,ip.insert_length+.05,V(x,y,ip.nrf_top))for x,y in axes]
pilots=[pilot(ip,x,y,ip.nrf_top,ip.nrf_insert_depth)for x,y in axes]
q=old
for n,t in enumerate(oldposts+collars):
 q=q.fuse(t)
 print('native fuse',n,q.isValid(),len(q.Solids()),flush=True)
for n,t in enumerate(pilots):
 q=q.cut(t)
 print('native cut',n,q.isValid(),len(q.Solids()),flush=True)
assert q.isValid() and len(q.Solids())==1
print('full native valid',q.Volume(),flush=True)
cq.exporters.export(q,str(D/'case.step'));f=D/'case-RAW-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r=audit(f)
print('raw',r,flush=True);(D/'full-mount-raw-audit.json').write_text(json.dumps(r,indent=2))
