"""Native simplified continuous row/column/nRF collector replacing prior literal
markup interpretation. Uses clean battery-throat baseline, avoids new sliver
walls and traced wire bends. Actual proof has separate optional wire envelope samples.
"""
from narrow_merged import *
from raw_mesh_audit_vector import audit
@dataclass(frozen=True)
class Manifold:
 x:float=-39.;y:float=-35.5;width:float=30.;depth:float=17.;z:float=14.4;radius:float=5.5;roof_end_depth:float=.20

def manifold(p=Manifold()):
 # One extruded rounded footprint clipped by a native asymmetric 45-degree
 # roof, rather than independent round loft stepped into the nRF shelf.
 low=p.y-p.depth/2;high=p.y+p.depth/2;ridge=-38.0;half=p.roof_end_depth/2;left=ridge-half;right=ridge+half;z=p.z;x0=p.x-p.width/2-.1
 pts=[V(x0,low,-.1),V(x0,high,-.1),V(x0,high,z-(high-right)),V(x0,right,z),V(x0,left,z),V(x0,low,z-(left-low))]
 roof=cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(p.width+.2,0,0))
 footprint=rounded(p.width,p.depth,p.radius,-.1,z+.1,p.x,p.y)
 return valid(intersect(roof,footprint),'native coherent asymmetric 45 degree rounded manifold')
