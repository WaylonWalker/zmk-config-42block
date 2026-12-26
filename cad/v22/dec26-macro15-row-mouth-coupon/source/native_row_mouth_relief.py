"""Separate proposed lower-only native row wire access relief. Existing shallow
round channel remains all upper geometry; only narrow underside lip relieved.
No negative cutter change. Source-local tests first, full integration optional.
"""
from narrow_merged import *
@dataclass(frozen=True)
class Mouth:
 width:float=1.6
 depth:float=1.25
 wire_d:float=.8

def row_relief(y,p=Narrow(),m=Mouth()):
 yy=y+(12 if y==30 else p.row_y_offset)
 return roof_prism(p.row_side_x-.5,45.5,yy,0,m.width,m.depth)
def branch_relief(x,y,p=Narrow(),m=Mouth()):
 p0=replace(p,row_y_offset=12.) if y==30 else p
 return roof_prism(y+6,y+p0.row_y_offset+.6,0,0,m.width,m.depth).rotate((0,0,0),(0,0,1),90).translate((x+p.row_branch_x,0,0))
def sample_insertion_x(x0,x1,y):
 # Actual nominal swept insertion envelope from underside up to z=.4,
 # clipped to material side. Box is swept center strip + upper semicircle.
 r=.4;a=tube((x0,y,.4),(x1,y,.4),r);b=cq.Solid.makeBox(x1-x0,2*r,.8,V(x0,y-r,-.4));return valid(fuse(a,b).clean(),'nominal .8 wire underside installation envelope')
if __name__=='__main__':
 p=Narrow();m=Mouth();D=Path('narrow-merged/row-mouth-proof');D.mkdir(exist_ok=True);keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)];old=[narrow_row(y,p) for y in(-8,11,30)]+[narrow_branch(x,y,p) for x,y in keys];new=[row_relief(y,p,m) for y in(-8,11,30)]+[branch_relief(x,y,p,m) for x,y in keys];extra=[cut(a,b) for a,b in zip(new,old)];clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));e=[intersect(t,clip) for t in extra];bb=[bbox(t) for t in e];g=[cylinder(6,12,x,y,0) for x,y in mounts(p)]+[cylinder(6,14,44.5,-53.5,0)];hw=native_hardware(p);neg=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val();markers=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
 # Native actual old/new route void, all relevant lower geometry below .5.
 rr=[]
 for y in (-8,11,30):
  yy=y+(12 if y==30 else p.row_y_offset);a=sample_insertion_x(-10,-2,yy);a=intersect(a,clip);o=narrow_row(y,p);v=valid(fuse(o,row_relief(y,p,m)).clean(),'new open-mouth row');rr.append({'row_y':y,'old_swept_wire_outside_mm3':cut(a,o).Volume(),'new_swept_wire_outside_mm3':cut(a,v).Volume()})
 br=[]
 for x,y in keys:
  # A 3mm insertion segment vertically below existing Y branch.
  a=sample_insertion_x(y+6.1,y+9.1,0).rotate((0,0,0),(0,0,1),90).translate((x+p.row_branch_x,0,0));a=intersect(a,clip);o=narrow_branch(x,y,p);v=valid(fuse(o,branch_relief(x,y,p,m)).clean(),'new open-mouth branch');br.append({'xy':[x,y],'old_swept_wire_outside_mm3':cut(a,o).Volume(),'new_swept_wire_outside_mm3':cut(a,v).Volume()})
 report={'status':'native lower-only row mouth relief isolated proof; no full case mutation; nominal wire envelope, physical fit not measured','params':asdict(m),'old_row_mouth_mm':2*math.sqrt(1-.9**2),'old_branch_mouth_mm':2*math.sqrt(1-.8**2),'new_mouth_mm':m.width,'max_actual_added_cut_z_mm':max(t[5] for t in bb),'local_added_cut_mm3':[t.Volume() for t in e],'M4_guard_overlap':[[overlap(t,a) for a in g] for t in e],'hardware_overlap':[{k:overlap(t,a) for k,a in hw.items()} for t in e],'marker_overlap':[[overlap(t,a) for a in markers] for t in e],'extra_overlap_native_MX_mm3':[[overlap(t,neg.translate((x,y,0))) for x,y in keys] for t in e],'row_insertion':rr,'branch_insertion':br,'limitations':'new relief maximum z derived exact BRep, only underside lower lip; existing upper tube remains. Native MX overlap means already void, not altered cutter; actual surrounding material/physical retention still assessed before integration.'}
 (D/'native-row-mouth-local-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True);cq.exporters.export(cq.Compound.makeCompound(new),str(D/'native-row-mouth-relief-tools.step'))
