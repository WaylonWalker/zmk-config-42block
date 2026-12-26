"""Source-native insertion sensitivity: ideal swept wire diameters into actual
old and proposed lower-open row channel; not physical material tolerance."""
from native_row_mouth_relief import *
p=Narrow();clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));yy=6.;o=narrow_row(-8,p);n=row_relief(-8,p);v=valid(fuse(o,n).clean(),'new native mouth');rows=[]
for d in [.8,1,1.2,1.4]:
 r=d/2;z=r;a=tube((-10,yy,z),(-2,yy,z),r);b=cq.Solid.makeBox(8,2*r,2*r,V(-10,yy-r,-r));q=intersect(valid(fuse(a,b).clean(),'swept wire insertion'),clip);rows.append({'diameter_mm':d,'old_insertion_outside_mm3':cut(q,o).Volume(),'new_insertion_outside_mm3':cut(q,v).Volume()})
D=Path('narrow-merged/row-mouth-proof');D.mkdir(exist_ok=True);(D/'wire-diameter-sensitivity.json').write_text(json.dumps({'scope':'8mm straight ideal swept wire local source proof; no physical tolerance','rows':rows},indent=2));print(rows,flush=True)
