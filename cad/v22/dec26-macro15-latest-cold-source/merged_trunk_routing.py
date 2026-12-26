"""User-corrected shared full-depth wire cavity.
Three row traces meet dedicated deep side channel, which merges into the
horizontal column channel. Shared deep spur and nRF tail permit access.
Native stock with 3.6mm top skin and nominal 10mm side web. No donor CAD.
"""
from full_depth_routing import *
@dataclass(frozen=True)
class Merged(Route):
    col_depth:float=2.1
    stock_width:float=138
    row_side_x:float=-52.75
    row_side_width:float=4.5
    row_side_depth:float=14.4
    shared_spur_x:float=-49
    shared_spur_end_y:float=-45.5
    bend_end_radius:float=5
def row_main(p=Merged()):
 return roof_prism(p.y,44,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.row_side_x,0,0))
def spur(p=Merged()):
 return roof_prism(p.shared_spur_end_y,p.y+.1,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.shared_spur_x,0,0))
def shared_trunk(p=Merged()):
 a=trunk(p);b=row_main(p);c=spur(p)
 # Both intentional overlaps are real finite CAD volumes. Native end bulb
 # gives nominal ≥4mm wire turn space at shared junction.
 s=valid(fuse(a,b,c).clean(),'native merged full-depth row/column trunk')
 return s,dict(row_column_overlap_mm3=overlap(a,b),spur_column_overlap_mm3=overlap(a,c),row_spur_overlap_mm3=overlap(b,c))
def col_guide(x,p=Merged()):return col(x,p)
