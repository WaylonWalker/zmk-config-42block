"""Local explicit insulated wire envelope clearance at corrected native crossover.
Actual wire product, bends and retention not measured; short center segment only."""
from full_depth_routing import *
p=Route();n=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
r=row(0,p);c=col(0,p);x=cross(0,0,p)
union=valid(fuse(r,c,x).clean(),'native crossover local channel')
rr=p.wire_assumed_diameter/2;xx=p.col_x_offset;yy=p.row_y_offset
wr=tube((xx-1.5,yy,.4),(xx+1.5,yy,.4),rr)
wc=tube((xx,yy-.5,1.3),(xx,yy+.5,1.3),rr)
report={'status':'corrected local crossover; short straight nominal 0.8 wire envelopes only; transitions, insulation and physical fit unverified','params':asdict(p),'cross_own':overlap(x,n),'cross_next':overlap(x,n.translate((0,19,0))),'cross_row':overlap(x,r),'cross_col':overlap(x,c),'wire_wire_overlap':overlap(wr,wc),'nominal_wire_surface_clearance_mm':wr.distance(wc),'row_wire_outside_channel_mm3':cut(wr,union).Volume(),'short_col_wire_outside_channel_mm3':cut(wc,union).Volume()}
print(report,flush=True);(Path('full-depth-routing')/'corrected-crossing-wire-fit.json').write_text(json.dumps(report,indent=2))
