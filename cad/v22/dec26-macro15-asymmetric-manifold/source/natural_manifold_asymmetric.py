"""Native simplified continuous row/column/nRF collector replacing prior literal
markup interpretation. Uses clean battery-throat baseline, avoids new sliver
walls and traced wire bends. Actual proof has separate optional wire envelope samples.
"""
from narrow_merged import *
from raw_mesh_audit_vector import audit
@dataclass(frozen=True)
class Manifold:
 x:float=-39.;y:float=-35.5;width:float=30.;depth:float=17.;z:float=14.4;radius:float=5.5;roof_end_depth:float=.20

def manifold(p=Manifold()):
 # One extruded rounded footprint clipped by a native asymmetric 45-degree
 # roof, rather than independent round loft stepped into the nRF shelf.
 low=p.y-p.depth/2;high=p.y+p.depth/2;ridge=-38.0;half=p.roof_end_depth/2;left=ridge-half;right=ridge+half;z=p.z;x0=p.x-p.width/2-.1
 pts=[V(x0,low,-.1),V(x0,high,-.1),V(x0,high,z-(high-right)),V(x0,right,z),V(x0,left,z),V(x0,low,z-(left-low))]
 roof=cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(p.width+.2,0,0))
 footprint=rounded(p.width,p.depth,p.radius,-.1,z+.1,p.x,p.y)
 return valid(intersect(roof,footprint),'native coherent asymmetric 45 degree rounded manifold')
def witnesses():
 # NO red dogleg trace: same X line fits real nRF and side row trunk.
 # Three discrete example row wires at spaced heights, straight paths.
 row_samples=[tube((-51.5,-45.,z),(-51.5,-17.,z),.4) for z in (.8,1.8,2.8)]
 # Separate conservative eight-wire cross section (4 x 2), independently
 # usable through open broad manifold from nRF to horizontal collector.
 bundle=[tube((x,-44.,z),(x,-28.5,z),.4) for z in (.8,1.8) for x in (-38.5,-37.5,-36.5,-35.5)]
 # Optional slack R4 witness separate shape not carved; no mandatory U cut.
 from owner_slack_pocket import witness
 loop,l=witness()
 return row_samples,bundle,loop,l
if __name__=='__main__':
 P=Path('narrow-merged/final-candidate');BASE=Path('narrow-merged/battery-throat-successor');D=Path('narrow-merged/natural-manifold-asymmetric-successor');D.mkdir(exist_ok=True);p=Narrow();q=Manifold();tool=manifold(q);row_samples,bundle,w,L=witnesses();hw=native_hardware(p);L0=Layout();from nrf_holder import posts,Holder
 pp=[place(s,L0.nrf_x,L0.front,-90,0) for s in posts(Holder())];t,j=narrow_shared(p);clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));effective=intersect(tool,clip);neg=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val();keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)];mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys];stock=blank(p);well=rounded(98,60,3,10.1,8.9,0,11);mg=[cylinder(6,12,x,y,0) for x,y in mounts(p)]+[cylinder(6,14,44.5,-53.5,0)]
 shared=valid(fuse(t,tool,hw['nRF']).clean(),'one native connected nRF row+column and slack manifold');r={'status':'native asymmetric 45 degree manifold local guard and independent bundle examples, not full wire routing','params':dict(asdict(q),ridge_y_mm=-38.0,front_vertical_to_z_mm=8.5,rear_vertical_to_z_mm=3.5),'top_web_mm':18-q.z,'min_outer_left_wall_mm':bbox(tool)[0]-p.stock_left,'pocket_outside_stock_mm3':cut(effective,stock).Volume(),'pocket_overlap_preexisting_merged_trunk_mm3':overlap(tool,t),'pocket_overlap_nrf_mm3':overlap(tool,hw['nRF']),'pocket_overlap_existing_spur_mm3':overlap(tool,spur(p)),'pocket_overlap_well_mm3':overlap(tool,well),'pocket_overlap_other_hardware':{k:overlap(tool,s) for k,s in hw.items() if k!='nRF'},'pocket_overlap_nrf_posts':[overlap(tool,s) for s in pp],'min_distance_nrf_posts':[tool.distance(s) for s in pp],'pocket_overlap_M4_guards':[overlap(tool,s) for s in mg],'pocket_overlap_all_MX':[overlap(tool,neg.translate((x,y,0))) for x,y in keys],'pocket_overlap_markers':[overlap(tool,s) for s in mr],'row_wire_sample_diameter_mm':.8,'straight_row_wire_sample_count':len(row_samples),'straight_row_length_each_mm':28,'straight_row_outside_shared_void':[cut(s,shared).Volume() for s in row_samples],'eight_wire_bundle_count':len(bundle),'eight_wire_bundle_length_each_mm':15.5,'eight_wire_bundle_outside_shared_void':[cut(s,shared).Volume() for s in bundle],'loop_length_mm':L,'loop_outside_shared_void':cut(w,shared).Volume(),'wire_bundle_sample_scope':'row wires and 8-wire bundle/loop are separate example geometries, not simultaneous harness proof'}
 print(json.dumps(r,indent=2),flush=True);(D/'natural-manifold-local.json').write_text(json.dumps(r,indent=2));cq.exporters.export(tool,str(D/'native-manifold-tool.step'));cq.exporters.export(w,str(D/'slack-loop-witness.step'));cq.exporters.export(cq.Compound.makeCompound(row_samples),str(D/'three-straight-row-witness.step'));cq.exporters.export(cq.Compound.makeCompound(bundle),str(D/'eight-bundle-witness.step'))
 tests=[r['pocket_outside_stock_mm3'],r['pocket_overlap_well_mm3'],*r['pocket_overlap_other_hardware'].values(),*r['pocket_overlap_nrf_posts'],*r['pocket_overlap_M4_guards'],*r['pocket_overlap_all_MX'],*r['pocket_overlap_markers'],r['loop_outside_shared_void'],*r['straight_row_outside_shared_void'],*r['eight_wire_bundle_outside_shared_void']];assert max(tests)<1e-5,tests
 assert r['pocket_overlap_preexisting_merged_trunk_mm3']>0 and r['pocket_overlap_existing_spur_mm3']>0
 b=valid(cq.importers.importStep(str(BASE/'case.step')).val(),'battery-only native case baseline');c=valid(cq.importers.importStep(str(P/'bottom-cover.step')).val(),'primary cover unchanged exterior');d=valid(cq.importers.importStep(str(P/'battery-door.step')).val(),'primary door');b2=valid(cut(b,tool),'native clean simple manifold cut');delta=b.Volume()-b2.Volume();print('full native manifold removed',delta,flush=True);cq.exporters.export(b2,str(D/'case.step'));f=D/'case-RAW-REVIEW.stl';b2.exportStl(str(f),.025,.1);r['full_raw']=audit(f);print('raw',r['full_raw'],flush=True)
 mv=sorted([s.Volume() for s in intersect(b2,cq.Compound.makeCompound(mr)).Solids()]);assert len(mv)==15 and all(abs(v-math.pi*.025**2*.5)<1e-10 for v in mv)
 A=cq.Compound.makeCompound(row_samples+bundle+[w]);r.update(added_available_void_mm3=delta,added_case_material_mm3=cut(b2,b).Volume(),marker_volumes=mv,all_samples_case_overlap=overlap(A,b2),all_samples_cover_overlap=overlap(A,c),case_cover=overlap(b2,c),case_door=overlap(b2,d),cover_door=overlap(c,d));print(json.dumps(r,indent=2),flush=True);(D/'natural-manifold-full.json').write_text(json.dumps(r,indent=2))
