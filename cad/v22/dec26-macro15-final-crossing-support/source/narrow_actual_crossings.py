"""Actual full primary body crossing census: 10 local orthogonal crossings;
rear row y42 beyond col guide end y36, not counted. No complete routed wires."""
from narrow_merged import *
D=Path('narrow-merged/final-candidate');p=Narrow();b=valid(cq.importers.importStep(str(D/'case.step')).val(),'final body');c=valid(cq.importers.importStep(str(D/'bottom-cover.step')).val(),'final cover')
rs=[];wires=[]
for y in (-8,11):
 for x in (-38,-19,0,19,38):
  yy=y+p.row_y_offset;xx=x+p.col_x_offset
  wr=tube((xx-1.5,yy,.4),(xx+1.5,yy,.4),.4);wc=tube((xx,yy-1.5,1.3),(xx,yy+1.5,1.3),.4)
  native=valid(fuse(narrow_row(y,p),col_guide(x,p)).clean(),'actual local native row and column')
  r=dict(x=x,y=y,crossing_xy=[xx,yy],wire_overlap=overlap(wr,wc),surface_gap_mm=wr.distance(wc),row_wire_outside_local_void=cut(wr,native).Volume(),col_wire_outside_local_void=cut(wc,native).Volume());rs.append(r);wires.extend((wr,wc));print(r,flush=True)
a=cq.Compound.makeCompound(wires);r={'status':'actual final all ten local crossings; straight 3mm nominal D.8 insulated envelopes only; no full-length/bend/retention/electrical assignment proof','rear_row_y':42,'column_guide_end_y':36,'crossings':rs,'all_local_wires_case_overlap':overlap(a,b),'all_local_wires_cover_overlap':overlap(a,c)}
print(json.dumps(r,indent=2),flush=True);(D/'actual-local-crossings.json').write_text(json.dumps(r,indent=2))
