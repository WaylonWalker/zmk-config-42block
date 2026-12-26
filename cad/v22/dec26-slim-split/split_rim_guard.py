"""Check protected native new inside zone remains after exact 1mm rim; generated native operands only."""
from family import *
from family_proof import cut,common,valid
from pathlib import Path
import cadquery as cq
import sys
from split_stock import guard_tool
name=sys.argv[1];s=family_spec(name,electronics=Electronics(mode='split'));x=s['split_contract']['right_inside_x_mm'];out=Path('split-proof')/name
r=[]
for h in ['left','right']:
 box=guard_tool(build_split_layout(name),split_stock_parameters(name));box=box if h=='right' else box.mirror('YZ')
 a=cq.importers.importStep(str(out/(h+'-stock.step'))).solids().val();b=cq.importers.importStep(str(out/(h+'-representative-rim.step'))).solids().val()
 aa,bb=common(a,box),common(b,box);add=cut(bb,aa).Volume();rem=cut(aa,bb).Volume();q=dict(hand=h,stock_guard_mm3=aa.Volume(),added_mm3=add,removed_mm3=rem);r.append(q);print(q,flush=True);assert max(add,rem)<1e-5
(out/'rim-inside-wall-guard.json').write_text(json.dumps(r,indent=2))
