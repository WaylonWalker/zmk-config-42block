"""Native BRep correction only to NEW M4 conical pilot apex singularities.
Original MX negative and every other feature unchanged. No STL repair.
Direct canonical source uses same native truncated lathe profile.
"""
from narrow_merged import *
from raw_mesh_audit_vector import audit
from door_m4_pointed_legacy import new_rear_tool as pointed,Hardware as OldHardware
D=Path('narrow-merged/complete');out=D/'native-flat-pilot-tip';out.mkdir(exist_ok=True)
bp=Battery();h=Hardware();old_tool=pointed(bp,OldHardware());new_tool=new_rear_tool(bp,h)
drop=cut(old_tool,new_tool);extra=cut(new_tool,old_tool)
expected=math.pi*h.roof_tip_radius**3/3
db=drop.BoundingBox()
rep={'status':'native new M4-only roof truncation, not mesh repair or MX cutter alteration','params':asdict(h),'old_minus_new_tool_mm3':drop.Volume(),'new_minus_old_tool_mm3':extra.Volume(),'expected_cone_tip_mm3':expected,'local_tool_difference_bbox':bbox(drop)}
assert abs(drop.Volume()-expected)<1e-6 and extra.Volume()<1e-7
assert db.zmin>=13.65-1e-6 and db.zmax<=13.75+1e-6
print('tool difference',rep,flush=True)
old=valid(cq.importers.importStep(str(D/'case.step')).val(),'actual complete native narrow body')
xy=mounts(Narrow())+[(44.5,-53.5)]
# True native stock restoration at each pointed roof. Cylinder overlaps
# existing stock beyond the old conical tip, so exact finite union, not
# tangent faceting; only previously missing conical tip gains material.
plugs=[cq.Solid.makeCylinder(.15,.15,V(x,y,13.65)) for x,y in xy]
delta=[cut(q,old).Volume() for q in plugs]
print('each independent local added volume',delta,flush=True)
assert all(abs(v-expected)<1e-6 for v in delta),delta
body=valid(fuse(old,*plugs),'five native truncated roof tips')
rep['local_added_volume_mm3']=delta;rep['total_case_volume_before']=old.Volume();rep['total_case_volume_after']=body.Volume();rep['total_case_volume_delta']=body.Volume()-old.Volume()
# Actual unchanged management marker cylinders.
mk=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for y in (-8,11,30) for x in (-38,-19,0,19,38)]
mm=intersect(body,cq.Compound.makeCompound(mk));mv=[v.Volume() for v in mm.Solids()]
assert len(mv)==15 and all(abs(v-math.pi*.025**2*.5)<1e-10 for v in mv)
rep['marker_volumes_mm3']=mv
cover=valid(cq.importers.importStep(str(D/'bottom-cover.step')).val(),'unchanged cover')
dr=valid(cq.importers.importStep(str(D/'battery-door.step')).val(),'unchanged door')
rep['part_overlap_mm3']={'case_cover':overlap(body,cover),'case_door':overlap(body,dr),'cover_door':overlap(cover,dr)}
assert max(rep['part_overlap_mm3'].values())<1e-5
print('native delta, marker and overlap gates',rep,flush=True)
cq.exporters.export(body,str(out/'case-native-flat-pilot-tip.step'))
cq.exporters.export(cq.Compound.makeCompound([body,cover,dr]),str(out/'assembly-native-flat-pilot-tip.step'))
f=out/'case-native-flat-pilot-tip-RAW-REVIEW.stl';body.exportStl(str(f),.025,.1)
rep['raw_mesh']=audit(f);print(rep['raw_mesh'],flush=True)
(out/'native-roof-tip-correction-audit.json').write_text(json.dumps(rep,indent=2))
