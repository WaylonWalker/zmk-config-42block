"""Provisional physical insulated wire cross-section packing within actual
source stacked thumb native cavities. Not electrical isolation/terminal/bend
radius/plate/print certification. Historical wire OD1, allowance .15 per side.
Proposed two vertical height levels .65 row and 1.95 column, nominal insulated
wire clearance .30 at shared XY, exact 1.3mm diameter guard volume contact 0.
"""
from dataclasses import replace,dataclass
import json
from row_route_native import R,P,load,cut,fastover,fuse
from thumb_row_native import ThumbTrace,tools as row_tools
from thumb_column_native import ThumbColumn,tool as col_tool
@dataclass(frozen=True)
class WirePacking:
 wire_od:float=1.
 allowance_per_side:float=.15
 row_center_z:float=.65
 column_center_z:float=1.95
 @property
 def diameter(self):return self.wire_od+2*self.allowance_per_side

def main():
 out=R/'out';p=WirePacking();report=[]
 for side in ['right','left']:
  cavity=load(out/f'{side}-thumb-all-stacked-miter-tool.step');r,bs=row_tools(ThumbTrace(diameter=p.diameter,z=p.row_center_z),side=side);rg=fuse(r,*[b for _,b in bs]);assert rg.isValid() and len(rg.Solids())==1
  cols=[col_tool(c,side,ThumbColumn(diameter=p.diameter,z=p.column_center_z)) for c in [0,1,2]];allg=[rg]+cols;rs=[]
  for i,g in enumerate(allg):
   assert g.isValid() and len(g.Solids())==1
   outside=cut(g,cavity).Volume();q=dict(role='row' if i==0 else f'column-{i-1}',native_guard_volume_mm3=g.Volume(),guard_outside_source_stacked_cavity_mm3=outside,z_min=g.BoundingBox().zmin,z_max=g.BoundingBox().zmax);print(side,q,flush=True);rs.append(q)
  overlap=[]
  for i in range(4):
   for j in range(i):overlap.append(dict(first=rs[j]['role'],second=rs[i]['role'],overlap_mm3=fastover(allg[j],allg[i])))
  result=dict(side=side,guards=rs,distinct_guard_overlap=overlap,actual_nominal_vertical_clearance_mm=p.column_center_z-p.row_center_z-p.wire_od,actual_nominal_wire_floor_clearance_mm=p.row_center_z-p.wire_od/2,minimum_guard_margin_per_side_mm=p.allowance_per_side);report.append(result);print(side,'overlaps',overlap,flush=True)
  (out/'thumb-proposed-wire-height-guard-audit.json').write_text(json.dumps(dict(status='static provisional two-height insulated wire guard volumes; actual curved installation, soldered terminals, plate, source R1 edge finish, physical print and isolation not certified',rows=report),indent=2))
if __name__=='__main__':main()
