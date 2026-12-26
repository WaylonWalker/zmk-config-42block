"""Native owner-marked excess-wire pocket at left junction: deliberate separate
successor, no MX alterations, no exterior/retainer/M4 cuts."""
from narrow_merged import *
from raw_mesh_audit_vector import audit
@dataclass(frozen=True)
class Stow:
 x:float=-37.5; y:float=-35; width:float=28; depth:float=14; z:float=14.4; radius:float=4.5; roof_end_depth:float=.2

def pocket(p=Stow()):
 roof=(p.depth-p.roof_end_depth)/2;v=p.z-roof
 def w(xx,yy,r,z):return cq.Sketch().rect(xx,yy).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((p.x,p.y,z))
 low=rounded(p.width,p.depth,p.radius,-.1,v+.1,p.x,p.y)
 top=cq.Solid.makeLoft([w(p.width,p.depth,p.radius,v),w(p.width-2*roof,p.roof_end_depth,.09,p.z)],ruled=True)
 return valid(fuse(low,top).clean(),'owner stow pocket native 45 degree loft')
def witness():
 # One open almost-racetrack, R4 native curves, .8 radius bundle envelope;
 # a short segment at left remains open intentionally, not closed wire ring.
 a=V(-43,-39.5,1.2);b=V(-30,-39.5,1.2);c=V(-30,-31.5,1.2);d=V(-43,-31.5,1.2);e=V(-47,-35.5,1.2)
 path0=cq.Wire.assembleEdges([cq.Edge.makeLine(a,b),cq.Edge.makeThreePointArc(b,V(-26,-35.5,1.2),c),cq.Edge.makeLine(c,d),cq.Edge.makeThreePointArc(d,V(-43-4/math.sqrt(2),-35.5+4/math.sqrt(2),1.2),e)])
 return valid(cq.Solid.sweep(cq.Wire.makeCircle(.8,a,V(1,0,0)),[],path0,makeSolid=True,isFrenet=False),'native illustrative wire slack loop'),path0.Length()
def incoming():
 pts=[(-49,-50,1.2),(-49,-34,1.2),(-52.75,-30,1.2),(-52.75,-18,1.2)]
 w=path(pts,4)
 return valid(cq.Solid.sweep(cq.Wire.makeCircle(.8,V(*pts[0]),V(0,1,0)),[],w,makeSolid=True,isFrenet=False),'native incoming nRF to row trunk path'),w.Length()
if __name__=='__main__':
 P=Path('narrow-merged/final-candidate');BASE=Path('narrow-merged/battery-throat-successor');D=Path('narrow-merged/owner-slack-successor');D.mkdir(exist_ok=True);p=Narrow();q=Stow();tool=pocket(q);w,L=witness();a,A=incoming();hw=native_hardware(p);L0=Layout();from nrf_holder import posts,Holder
 pp=[place(s,L0.nrf_x,L0.front,-90,0) for s in posts(Holder())];t,j=narrow_shared(p);clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));effective=intersect(tool,clip);neg=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val();keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)];mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys];stock=blank(p);well=rounded(98,60,3,10.1,8.9,0,11);mg=[cylinder(6,12,x,y,0) for x,y in mounts(p)]+[cylinder(6,14,44.5,-53.5,0)]
 shared=valid(fuse(t,tool,hw['nRF']).clean(),'actual connected nRF row column and slack void');r={'status':'owner markup actual native local pocket and cable continuity. Full candidate cut/mesh separately','params':asdict(q),'top_web_mm':18-q.z,'min_outer_left_wall_mm':bbox(tool)[0]-p.stock_left,'pocket_outside_stock_mm3':cut(effective,stock).Volume(),'pocket_overlap_preexisting_merged_trunk_mm3':overlap(tool,t),'pocket_overlap_nrf_mm3':overlap(tool,hw['nRF']),'pocket_overlap_existing_spur_mm3':overlap(tool,spur(p)),'pocket_overlap_well_mm3':overlap(tool,well),'pocket_overlap_other_hardware':{k:overlap(tool,s) for k,s in hw.items() if k!='nRF'},'pocket_overlap_nrf_posts':[overlap(tool,s) for s in pp],'min_distance_nrf_posts':[tool.distance(s) for s in pp],'pocket_overlap_M4_guards':[overlap(tool,s) for s in mg],'pocket_overlap_all_MX':[overlap(tool,neg.translate((x,y,0))) for x,y in keys],'pocket_overlap_markers':[overlap(tool,s) for s in mr],'wire_pair_radius_mm':.8,'loop_length_mm':L,'loop_outside_shared_void':cut(w,shared).Volume(),'incoming_length_mm':A,'incoming_outside_shared_void':cut(a,shared).Volume(),'incoming_loop_overlap_mm3':overlap(a,w)}
 print(json.dumps(r,indent=2),flush=True);(D/'owner-slack-local-audit.json').write_text(json.dumps(r,indent=2));cq.exporters.export(tool,str(D/'slack-pocket-tool.step'));cq.exporters.export(w,str(D/'slack-loop-witness.step'));cq.exporters.export(a,str(D/'incoming-wire-witness.step'))
 tests=[r['pocket_outside_stock_mm3'],r['pocket_overlap_well_mm3'],*r['pocket_overlap_other_hardware'].values(),*r['pocket_overlap_nrf_posts'],*r['pocket_overlap_M4_guards'],*r['pocket_overlap_all_MX'],*r['pocket_overlap_markers'],r['loop_outside_shared_void'],r['incoming_outside_shared_void']]
 assert max(tests)<1e-5,tests
 assert r['pocket_overlap_preexisting_merged_trunk_mm3']>0 and r['pocket_overlap_existing_spur_mm3']>0
 b=valid(cq.importers.importStep(str(BASE/'case.step')).val(),'previous native battery throat case');c=valid(cq.importers.importStep(str(P/'bottom-cover.step')).val(),'primary cover');d=valid(cq.importers.importStep(str(P/'battery-door.step')).val(),'primary door');b2=valid(cut(b,tool),'owner marked actual native pocket cut');delta=b.Volume()-b2.Volume();print('full native slack pocket material removed',delta,flush=True);cq.exporters.export(b2,str(D/'case.step'));f=D/'case-RAW-REVIEW.stl';b2.exportStl(str(f),.025,.1);r['full_raw']=audit(f);print('raw',r['full_raw'],flush=True)
 mv=sorted([s.Volume() for s in intersect(b2,cq.Compound.makeCompound(mr)).Solids()]);assert len(mv)==15 and all(abs(v-math.pi*.025**2*.5)<1e-10 for v in mv)
 r.update(added_available_void_mm3=delta,added_case_material_mm3=cut(b2,b).Volume(),marker_volumes=mv,loop_case_overlap=overlap(w,b2),incoming_case_overlap=overlap(a,b2),loop_cover_overlap=overlap(w,c),incoming_cover_overlap=overlap(a,c),case_cover=overlap(b2,c),case_door=overlap(b2,d),cover_door=overlap(c,d));print(json.dumps(r,indent=2),flush=True);(D/'owner-slack-full-audit.json').write_text(json.dumps(r,indent=2))
