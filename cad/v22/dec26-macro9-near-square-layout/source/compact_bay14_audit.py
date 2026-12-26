"""Analytic rectangular packing proof of source native reference13 board
positive bounds, revised proposed tail roof14mm; native key overlap guard."""
from pathlib import Path
import sys,json,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
R=Path('..');O=R/'macro9/compact-native';B=Path('power-harness/reference13');V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
q=cq.Solid.makeBox(22,39,14.1,V(-44,-42,-.1));A=q.BoundingBox();parts={k:ld(B/f'ref13-macro-{k}.step').translate((3,49,0))for k in ['pcb','gold','metal','chip','cream']};bounds={k:bbox(v)for k,v in parts.items()};eps=1e-6
inside={k:(v[0]>=A.xmin-eps and v[1]<=A.xmax+eps and v[2]>=A.ymin-eps and v[3]<=A.ymax+eps and v[4]>=A.zmin-eps and v[5]<=A.zmax+eps)for k,v in bounds.items()};assert all(inside.values())
neg=ld(R/'negative-refinement/v9-final-checkpoint/negative-0.05.step')
for name,z in [('usb-only-side-sled',0),('wireless-measured-pack-stacked',10)]:
 d=O/name;d.mkdir(exist_ok=True);keys=[(x,y)for y in (-19,0,19)for x in (-10,9,28)]
 o={'scope':'actual native positive group bounding boxes analytically contained in proposed compact rectangular sled envelope; actual header holder/USB access unknown','source_board_positive_bounds':bounds,'all_positive_groups_bbox_contained':inside,'proposed_sled_envelope_bounds':bbox(q),'provisional_tail_top':13.25,'roof_clearance_mm':.75,'all_nine_key_cut_guard_overlap_mm3':[overlap(q,neg.translate((x,y,z)))for x,y in keys],'old_nested_compound_boolean_note':'first layout-preflight combined PCB compound cut incorrectly returned full positive mass; not an outside-volume witness. Each independent actual positive bounding box is contained in this axis-aligned rectangular envelope.'}
 assert max(o['all_nine_key_cut_guard_overlap_mm3'])==0
 cq.exporters.export(q,str(d/'proposed-sled-bay14-envelope.step'));q.exportStl(str(d/'proposed-sled-bay14-envelope.stl'))
 print(name,o,flush=True);(d/'actual-source-board-bay14-audit.json').write_text(json.dumps(o,indent=2))
