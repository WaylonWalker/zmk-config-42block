"""Remove unnecessary rear crossover from earlier own native prototype by
restoring only the local analytic stock minus actual row tool. Final direct
source in deep_row_coupon.py skips this feature entirely."""
from full_depth_routing import *
from raw_mesh_audit import mesh_audit
out=Path('full-depth-routing');p=Route();old=cq.importers.importStep(str(out/'deep-row-three-key-side-proof.step')).val()
x=cross(-38,30,p);r=row(30,p);clip=cq.Solid.makeBox(49,115,18,V(-67,-65,0))
# Exact analytic local stock that extra crossover had removed. Already
# asserted no key/column/marker intersects at this rear boundary.
fill=intersect(cut(x,r),clip)
body=valid(fuse(old,fill).clean(),'restored unneeded rear crossover pocket')
mr=[intersect(body,cq.Solid.makeCylinder(.025,.5,V(-38-.635,y+3.81,2.2))).Volume() for y in [-8,11,30]]
expected=math.pi*.025**2*.5
assert all(abs(q-expected)<1e-10 for q in mr)
report={'status':'corrected bounded actual deep row prototype; 2 crossings (only front and middle rows), no physical verification','restored_native_material_mm3':body.Volume()-old.Volume(),'marker_volume_mm3':mr,'expected_marker_mm3':expected,'valid':body.isValid(),'solid_count':len(body.Solids())}
cq.exporters.export(body,str(out/'deep-row-three-key-corrected.step'));f=out/'deep-row-three-key-corrected-RAW-REVIEW.stl';body.exportStl(str(f),.025,.1)
report['raw_mesh']=mesh_audit(f);print(report,flush=True);(out/'deep-row-three-key-corrected-audit.json').write_text(json.dumps(report,indent=2))
