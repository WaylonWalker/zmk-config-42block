"""Direct native surface containment of cap well and rim against standalone stock."""
from family import *
from family_proof import cut,common,valid
from family_rim import build_rim
from pathlib import Path
import sys
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
n=sys.argv[1];out=Path('split-proof')/n
s=cq.importers.importStep(str(out/'right-stock.step')).solids().val()
w,_=build_split_rounded_well(n);t,_=build_rim(n);t=split_native_transform(t,n)
rs=[]
for z in [10.2,21.9,22.1,22.9,22.949]:
 layer=cq.Solid.makeBox(500,300,.05,V(-250,-150,z));q=common(w,layer)
 if z>=22:q=q.fuse(common(t,layer)).clean()
 outside=cut(q,s);r=dict(z_mm=z,tool_volume_mm3=q.Volume(),outside_stock_mm3=outside.Volume(),outside_stock_area_approx_mm2=outside.Volume()/.05);rs.append(r);print(r,flush=True)
z=22.99
plane=gp_Pln(gp_Pnt(0,0,z),gp_Dir(0,0,1))
def sec(shape):
 op=BRepAlgoAPI_Section(shape.wrapped,plane);op.Build();return cq.Shape.cast(op.Shape())
# The measurement is between actual native section boundary curves, not a mesh.
land=sec(s).distance(sec(t));print('near-top native section minimum land',land,flush=True)
(out/'outer-rim-containment.json').write_text(json.dumps(dict(samples=rs,near_top_z_mm=z,minimum_native_section_land_mm=land),indent=2))
assert land>1.5,'native top rim land below 1.5mm target' 
assert max(r['outside_stock_mm3'] for r in rs)<1e-5
