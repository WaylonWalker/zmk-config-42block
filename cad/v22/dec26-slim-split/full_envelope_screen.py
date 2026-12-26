"""All-key native conservative lower cutter-envelope +4mm containment.
Union of exact rectangular bounding prisms, not mesh. The raw full V9a cutter
including rail and wire lies within each such rectangle; rectangle expansion
by 4 local X/Y is stricter than 4mm Euclidean margin at corners.
"""
from family import *
from split_stock import placed_envelope
from family_proof import cut,valid
from pathlib import Path
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
import sys
n=sys.argv[1];o=split_stock_parameters(n);keys=build_split_layout(n);out=Path('stock-proof')/n;s=cq.importers.importStep(str(out/'right-stock.step')).solids().val()
q=placed_envelope(keys,expand=4);tools=[cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x,y,0) for x,y in pts],close=True),[],V(0,0,.05)) for pts in q]
u=tools[0]._bool_op((tools[0],),tuple(tools[1:]),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(u)
rows=[]
for z in [.1,5,10.05]:
 t=u.translate((0,0,z));v=cut(t,s).Volume();r=dict(z_mm=z,whole_envelope_volume_mm3=t.Volume(),outside_stock_mm3=v);rows.append(r);print(r,flush=True)
(out/'full-envelope-plus4-screen.json').write_text(json.dumps(rows,indent=2));assert max(r['outside_stock_mm3'] for r in rows)<1e-5
