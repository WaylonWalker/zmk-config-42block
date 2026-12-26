"""Actual full-depth native front row proof. Uses our prior verified native
five-key bounded checkpoint if present, or source-regenerates it independently.
No user/original CAD geometry.
"""
from full_depth_routing import *
from raw_mesh_audit import mesh_audit
OUT=Path('full-depth-routing');OUT.mkdir(exist_ok=True)
p=Route();tn=trunk(p)
old=Path('horizontal-slack/five-key-horizontal-slack.step')
if old.exists():body=valid(cq.importers.importStep(str(old)).val(),'generated native shallow checkpoint')
else:
 from assemble_negative_v9 import build as native_negative
 n=native_negative(marker_diameter=.05)
 body=cq.Solid.makeBox(134,50,18,V(-67,-42,0));body=valid(cut(body,rounded(98,22,3,10.1,8.9,0,-8)),'native well')
 for x in [-38,-19,0,19,38]:body=valid(cut(body,n.translate((x,-8,0))),'native switch')
body=valid(cut(body,tn),'full-depth horizontal undergrid trunk')
mk=[cq.Solid.makeCylinder(.025,.5,V(x-.635,-8+3.81,2.2)) for x in (-38,-19,0,19,38)]
mr=[intersect(body,q).Volume() for q in mk]
expected=math.pi*.025**2*.5
assert all(abs(x-expected)<1e-10 for x in mr),mr
r={'status':'actual bounded native five MX keys and FULL-DEPTH column trunk; no complete row/column assembly or physical print claimed','params':asdict(p),'native_trunk_volume_mm3':tn.Volume(),'top_skin_mm':p.body-p.depth,'side_web_mm':67-(52+p.end_radius),'marker_volume_mm3':mr,'expected_marker_volume_mm3':expected,'solid_count':len(body.Solids()),'valid':body.isValid(),'case_volume_mm3':body.Volume()}
print(json.dumps(r,indent=2),flush=True)
cq.exporters.export(body,str(OUT/'five-key-full-depth-trunk.step'));f=OUT/'five-key-full-depth-trunk-RAW-REVIEW.stl';body.exportStl(str(f),.025,.1)
r['raw_mesh']=mesh_audit(f);print(r['raw_mesh'],flush=True);(OUT/'five-key-full-depth-audit.json').write_text(json.dumps(r,indent=2))
