"""Native source vertical copy / Boolean union of source thumb wire tools.
FS Transform57..72 / Boolean29..35 and independently measured original analytic
cylinder axis levels specify source-designed shared underside wire cavity.
Right column stack differs from left. Source exact marker and switch upper
seat guards, no original geometry operand. Sharp miter source-axis interim;
insulated wire fit/terminal/electrical claims are separate from geometry.
"""
from dataclasses import dataclass
import json
import cadquery as cq
from row_route_native import R,P,layout,load,placing,marker,fastover,fuse,V
from thumb_row_native import tools as thumb_row_tools
from thumb_column_native import tool as thumb_column_tool,pts as thumb_column_pts
@dataclass(frozen=True)
class SourceStacks:
 row_levels:tuple=(-.1,.4,.9)
 right_column_levels:tuple=(-.1,.4,.9,1.4,1.9)
 left_column_levels:tuple=(-.1,.4,.9,1.9)
 authored_base_z:float=.9

def stack(shape,levels,p=SourceStacks()):
 ss=[shape.translate((0,0,z-p.authored_base_z)) for z in levels];o=fuse(ss[0],*ss[1:]);assert o.isValid() and len(o.Solids())==1;return o

def tools(side,p=SourceStacks()):
 t,bs=thumb_row_tools(side=side);row=fuse(t,*[b for _,b in bs]);assert row.isValid() and len(row.Solids())==1;row=stack(row,p.row_levels,p);levels=p.right_column_levels if side=='right' else p.left_column_levels;cols=[stack(thumb_column_tool(c,side),levels,p) for c in [0,1,2]];combined=fuse(row,*cols);assert combined.isValid() and len(combined.Solids())==1
 return row,cols,combined

def guard(tool,side):
 b=tool.BoundingBox();seat=cq.Solid.makeBox(400,250,25,V(-200,-125,3.0));g=fastover(tool,seat);marks=[dict(key=i+1,mm3=fastover(tool,marker(k,side))) for i,k in enumerate(layout())];assert g==0 and max(m['mm3'] for m in marks)==0 and b.zmax<3
 return dict(tool_zmin=b.zmin,tool_zmax=b.zmax,switch_seat_guard_zmin=3.0,switch_seat_tool_overlap_mm3=g,marker_tool_overlaps=marks)
if __name__=='__main__':
 out=R/'out';p=SourceStacks();rows=[]
 for side in ['right','left']:
  row,cols,comb=tools(side,p);g=guard(comb,side);r=dict(side=side,source_row_levels=p.row_levels,source_column_levels=(p.right_column_levels if side=='right' else p.left_column_levels),native_combined_valid=comb.isValid(),native_combined_solids=len(comb.Solids()),native_combined_volume_mm3=comb.Volume(),different_logical_source_tool_overlaps=[],**g)
  cq.exporters.export(row,str(out/f'{side}-thumb-row-stacked-miter-tool.step'));cq.exporters.export(comb,str(out/f'{side}-thumb-all-stacked-miter-tool.step'))
  for i,t in enumerate(cols):
   cq.exporters.export(t,str(out/f'{side}-thumb-column-{i}-stacked-miter-tool.step'));r['different_logical_source_tool_overlaps'].append(dict(first='thumb-row',second=f'thumb-column-{i}',overlap_mm3=fastover(row,t)))
   for j in range(i):r['different_logical_source_tool_overlaps'].append(dict(first=f'thumb-column-{j}',second=f'thumb-column-{i}',overlap_mm3=fastover(cols[j],t)))
  rows.append(r);print(r,flush=True);(out/'thumb-stacked-native-tool-proof.json').write_text(json.dumps(dict(source='FS vertical copy/union chronology and independently measured exact original analytical cylinder axis height levels; sharp miter interim. Source distinct logical paths share physical cavities; no electrical isolation.',rows=rows),indent=2))
