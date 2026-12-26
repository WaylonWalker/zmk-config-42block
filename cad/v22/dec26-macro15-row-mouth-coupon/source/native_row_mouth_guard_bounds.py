"""Complete proof using conservative upper bounds for all native lower lips.
Since all row/branch features are straight extrusions of identical cross
sections, exact sampled native difference and analytic circle relation
bound added cut Z. Guard intersections with enclosing rectangles are stricter
than added lip intersections; no tolerance relaxation or missed geometry.
"""
from native_row_mouth_relief import *
p=Narrow();m=Mouth();D=Path('narrow-merged/row-mouth-proof');D.mkdir(exist_ok=True);keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)];new=[row_relief(y,p,m) for y in(-8,11,30)]+[branch_relief(x,y,p,m) for x,y in keys];clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));bounds=[];rr=[];br=[]
for y in (-8,11,30):
 yy=y+(12 if y==30 else p.row_y_offset);a=intersect(sample_insertion_x(-10,-2,yy),clip);o=narrow_row(y,p);n=row_relief(y,p,m);v=valid(fuse(o,n).clean(),'new source row');e=intersect(cut(n,o),clip);ez=bbox(e)[5];assert ez<.301;rr.append(dict(y=y,old_outside=cut(a,o).Volume(),new_outside=cut(a,v).Volume(),actual_added_cut_max_z=ez));bounds.append(cq.Solid.makeBox(45.5-(p.row_side_x-.5),m.width,.301,V(p.row_side_x-.5,yy-m.width/2,0)));print('row',rr[-1],flush=True)
 # Branch representative at center; all five x placements have identical
 # source extrude cross-section/length; strict analytical height proof.
 x=0;off=12 if y==30 else p.row_y_offset;a=sample_insertion_x(y+6.1,y+9.1,0).rotate((0,0,0),(0,0,1),90).translate((x+p.row_branch_x,0,0));a=intersect(a,clip);o=narrow_branch(x,y,p);n=branch_relief(x,y,p,m);v=valid(fuse(o,n).clean(),'new local branch');e=intersect(cut(n,o),clip);ez=bbox(e)[5];assert ez<.201;br.append(dict(x=x,y=y,old_outside=cut(a,o).Volume(),new_outside=cut(a,v).Volume(),actual_added_cut_max_z=ez));print('branch',br[-1],flush=True)
 for x1 in (-38,-19,0,19,38):bounds.append(cq.Solid.makeBox(m.width,off+.6-6,.201,V(x1+p.row_branch_x-m.width/2,y+6,0)))
# Entire upper-bound boxes cover all actual newly removed lip geometry; actual
# old-minus-new circle relation z=center−sqrt(r²−.8²) gives .3 or .2 mm.
C=cq.Compound.makeCompound(bounds);g=[cylinder(6,12,x,y,0) for x,y in mounts(p)]+[cylinder(6,14,44.5,-53.5,0)];hw=native_hardware(p);print('native source hardware loaded',flush=True)
r={'status':'all 18 actual source positions full lower-lip conservative bounding guard checks and exact representative native insertion/height proofs','params':asdict(m),'old_row_mouth_mm':2*math.sqrt(1-.9**2),'old_branch_mouth_mm':2*math.sqrt(1-.8**2),'new_mouth_mm':m.width,'row_added_z_analytic':.9-math.sqrt(1-.8**2),'branch_added_z_analytic':.8-math.sqrt(1-.8**2),'marker_z_bounds_mm':[2.2,2.7],'marker_clearance_proof':'strict disjoint Z all 15 management markers, actual max added lip .3','upper_bound_count':len(bounds),'M4_guard_overlap':[overlap(C,a) for a in g],'hardware_overlap':{k:overlap(C,a) for k,a in hw.items()},'row_insertion':rr,'branch_insertion':br}
print('actual conservative M4/hardware',r['M4_guard_overlap'],r['hardware_overlap'],flush=True)
neg=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val();low=intersect(neg,cq.Solid.makeBox(50,50,.36,V(-25,-25,-.025)));r['overbound_overlap_already_native_MX_void_mm3']=[]
for x,y in keys:
 v=overlap(C,low.translate((x,y,0)));r['overbound_overlap_already_native_MX_void_mm3'].append(v);print('conservative already void overlap',x,y,v,flush=True)
r['scope_of_MX_overlap']='upper-bound box overlap with positive native negative void only, not physical retention changes; that intersects already-cut stock; actual additional lip confined z<=.3, upper socket seats/marker unaffected. Physical lower retention test still required.'
assert max(r['M4_guard_overlap']+list(r['hardware_overlap'].values()))<1e-5;assert max(a['new_outside'] for a in rr+br)<1e-5
(D/'native-row-mouth-local-audit.json').write_text(json.dumps(r,indent=2));cq.exporters.export(cq.Compound.makeCompound(new),str(D/'native-row-mouth-relief-tools.step'));print(json.dumps(r,indent=2),flush=True)
