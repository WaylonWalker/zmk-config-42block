from socket_sled_native_v3_core import *
from pathlib import Path
import json
from dataclasses import replace
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
D=R/'compact-core';D.mkdir(exist_ok=True)
h=Header(mating_face_gap=.75,center_x=-33,first_y=-38.14)
p=Sled(top_bar_y=-38.2,mount_y=.1)
main,keeper,details=core_and_keeper(h,p,False)
out={'scope':'compact provisional core and keeper, no mount lock or actual PCB bay fit claimed','details':details,'header':asdict(h)}
for name,q in [('main-core',main),('keeper-core',keeper)]:
 b=q.BoundingBox();cq.exporters.export(q,str(D/(name+'.step')));f=D/(name+'.stl');q.exportStl(str(f),.025,.1,relative=False)
 out[name]={'bbox':[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],'mesh':audit(f)}
print(out,flush=True);(D/'compact-core-audit.json').write_text(json.dumps(out,indent=2))
