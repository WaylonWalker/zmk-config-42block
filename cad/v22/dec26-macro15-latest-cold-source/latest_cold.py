"""Cold source-native Macro15 latest direct-board engineering geometry.

Every input is rebuilt from editable source in this run, never an original
or prior source checkpoint. Latest actual case feature chronology uses
battery throat -> asymmetric manifold (supersedes owner slack alternative)
-> row mouths -> clean ledge -> power raceways -> reset raceway.
Direct-board historical option only; removable sled is separate.
"""
from pathlib import Path
import argparse,json,hashlib,subprocess,sys,os,tempfile,math,shutil
import cadquery as cq
ROOT=Path(__file__).resolve().parent
V=cq.Vector
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def source_digest():
 h=hashlib.sha256()
 for p in sorted(ROOT.rglob('*.py')):
  if '__pycache__' not in p.parts:h.update(str(p.relative_to(ROOT)).encode()+b'\0'+p.read_bytes()+b'\0')
 return h.hexdigest()
def valid(s,label):assert s.isValid() and len(s.Solids())==1,label;return s
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();out=a.output.resolve();out.mkdir(parents=True,exist_ok=False)
 for ext in ('*.step','*.stl','*.zip'):
  assert not list(ROOT.rglob(ext)),f'cold source tree must not contain generated binary inputs {ext}'
 rep=dict(scope='Latest direct-board engineering source-native Macro15, all15 lower cuts; removable sled independent, no physical print or electrical fit claim',source_only=True,source_commit=os.environ.get('GITHUB_SHA'),source_digest=source_digest(),stages=[],status='running');q=out/'proof.json'
 def record(r):rep['stages'].append(r);q.write_text(json.dumps(rep,indent=2));print(r,flush=True)
 # Source modules resolve from checkout, working directory starts empty.
 # Some historical helpers create empty output directories, never use old
 # input artifacts; the cold source narrow_complete uses native geometry.
 with tempfile.TemporaryDirectory(prefix='macro15-source-cold-') as tmp:
  w=Path(tmp);old=os.getcwd();os.chdir(w)
  try:
   subprocess.run([sys.executable,str(ROOT/'narrow_complete.py')],cwd=w,check=True)
   from narrow_merged import Narrow,Layout,Slack,Battery,Hardware,blank,place,native_hardware,mounts,cylinder,roof_prism,cut,fuse,intersect,overlap
   from battery import rim_outline
   from door_m4 import door_blank
   from plate_m4_recess import PlateRecess,plate_m4_recess
   from natural_manifold_asymmetric import manifold
   from native_row_mouth_relief import row_relief,branch_relief
   from native_clean_ledge import tools as ledge_tools
   from power_relief_candidate import build as power_tools
   from reset_relief_candidate import tool as reset_tool
   from m4_shcs import M4,positive,pose
   from measured_eemb import build as measured_eemb
   from independent_raw_audit import audit
   p=Narrow();h=Hardware();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();bp=Battery();by=L.battery_y+S.battery_shift_y;ry=L.reset_y+S.reset_shift_y
   c=w/'narrow-merged/complete';baseline=json.loads((c/'complete-audit.json').read_text());expected=math.pi*.025**2*.5
   assert len(baseline['marker_volumes'])==15 and all(abs(v-expected)<1e-10 for v in baseline['marker_volumes'])
   assert all(v['outside_or_preexisting_cut_mm3']<1e-5 for v in baseline['M4_guards'])
   shutil.copy2(c/'complete-audit.json',out/'cold-base-native-audit.json')
   body=valid(cq.importers.importStep(str(c/'case.step')).val(),'fresh source-built narrow case');base_body=body
   keys=[(x,y)for y in(-8,11,30)for x in(-38,-19,0,19,38)];marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys]
   # Every new tool is source-born; an ordinary STEP serialization/reparse
   # reproduces the actual historic native workflow from this run alone.
   tdir=w/'source-born-tools';tdir.mkdir()
   mount_defs=[((xx,yy),cylinder(6,14 if xx==44.5 else 12,xx,yy,0))for xx,yy in mounts(p)+[(44.5,-53.5)]]
   mount_clear={str(xy):0. for xy,g in mount_defs}
   def same_run(s,name):
    valid(s,name);f=tdir/(name+'.step');cq.exporters.export(s,str(f));a=valid(cq.importers.importStep(str(f)).val(),name+' parsed');return a
   def remove(name,tools):
    nonlocal body
    before=body.Volume();ts=[same_run(s,f'{len(rep["stages"]):02d}-{i:02d}')for i,s in enumerate(tools)]
    stage_guard={}
    for xy,g in mount_defs:
     v=sum(overlap(t,g)for t in ts);stage_guard[str(xy)]=v;mount_clear[str(xy)]+=v;assert v<1e-5,(name,xy,v)
    try:z=valid(cut(body,*ts),name);method='native multi-tool cut'
    except Exception:z=body;method='deterministic native per-tool sequence';print(name,'native fallback',flush=True)
    if method!='native multi-tool cut':
     for t in ts:z=valid(cut(z,t),name+' serial')
    body=z;removed=before-body.Volume();assert removed>1e-5,name+' no actual source material removed';record(dict(stage=name,removed_mm3=removed,valid=True,solids=1,method=method,tool_count=len(ts),exact_source_tool_mount_guard_overlap_mm3=stage_guard))
   # Actual source verified throat (source curved lead path isn't operative
   # geometry; the native peaked raceway and named entry bell are).
   t=roof_prism(-22,-8,-71,0,4.5,4);r=.8;z=1.05;bell=valid(fuse(cq.Solid.makeCylinder(r,z+.1,V(-11.7,-68.65,-.1)),cq.Solid.makeCone(r,.02,r-.02,V(-11.7,-68.65,z))).clean(),'source entry bell');hw=native_hardware(p)
   throat=valid(cut(valid(fuse(t,bell).clean(),'battery throat with entry bell'),hw['battery_latch']),'source exact latch exclusion')
   remove('native verified battery wire throat',[throat])
   remove('native asymmetric manifold',[manifold()])
   remove('3 native lower row mouths',[row_relief(y,p)for y in(-8,11,30)])
   for j,y in enumerate((-8,11,30)):remove(f'5 native lower branches row {j+1}',[branch_relief(x,y,p)for x in(-38,-19,0,19,38)])
   remove('native clean ledge and tail opening',[valid(fuse(*ledge_tools()).clean(),'native ledge source fusion')])
   remove('native source power raceways',list(power_tools().values()))
   remove('native source reset raceway',[reset_tool()])
   # Same native cover and door construction as owner-confirmed standard
   # recess successor: original Ø7.5 cylinder, .4×45 entry, flat bearing.
   profile=PlateRecess(h.cover_bottom,h.seat_z,h.boss_top)
   cover=blank(p,height=2,bottom=-2,chamfer=False)
   dtool=place(cq.Solid.extrudeLinear(rim_outline(bp,bp.seat_clearance,-3),[],V(0,0,4)),L.battery_x,by,-90,0)
   cover=valid(cut(cover,dtool,cylinder(6.4,2.2,L.reset_x,ry,-2.1)),'cover access')
   for xx,yy in mounts(p):
    cover=valid(fuse(cover,cylinder(h.boss_radius,h.boss_top,xx,yy,0)).clean(),'cover boss')
    cover=valid(cut(cover,plate_m4_recess(profile,(xx,yy))),'cover shared recess')
   door=door_blank(bp);door=valid(fuse(door,cq.Solid.makeCylinder(h.boss_radius,h.boss_top,V(0,bp.screw_y,0))).clean(),'battery door boss')
   dy=(bp.length-50)/2;xx=-h.tab_width/2;yz=[(-26,0),(-26.6,0),(-27,.4),(-27,1.2),(-28.5,2.7),(-28.5,h.tab_height),(-27,h.tab_height),(-25.5,1.5),(-25.5,0)]
   tab=cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(xx,y-dy,z)for y,z in yz],close=True),[],V(h.tab_width,0,0));door=valid(fuse(door,tab).clean(),'door retention tab');door=place(valid(cut(door,plate_m4_recess(profile,(0,bp.screw_y))),'door shared recess'),L.battery_x,by,-90,0)
   # Complete actual source-native physical envelopes, no donor inputs.
   screws=[pose(positive(M4(),False),(xx,yy,h.seat_z),(0,0,1))for xx,yy in mounts(p)+[(44.5,-53.5)]]
   screw=cq.Compound.makeCompound(screws)
   batt=measured_eemb();pack=place(batt['pack'],L.battery_x,by,-90,0);guard=place(batt['clearance'],L.battery_x,by,-90,0)
   m=intersect(body,cq.Compound.makeCompound(marks));mv=sorted(s.Volume()for s in m.Solids());assert len(mv)==15 and all(abs(v-expected)<1e-10 for v in mv)
   checks={'case_cover':overlap(body,cover),'case_door':overlap(body,door),'cover_door':overlap(cover,door),'screw_case':overlap(screw,body),'screw_cover':overlap(screw,cover),'screw_door':overlap(screw,door),'pack_case':overlap(pack,body),'pack_cover':overlap(pack,cover),'pack_door':overlap(pack,door),'pack_clearance_case':overlap(guard,body),'pack_clearance_cover':overlap(guard,cover),'pack_clearance_door':overlap(guard,door)}
   mount_guard=[dict(xy=xy,all_new_source_tool_guard_overlap_mm3=mount_clear[str(xy)],proof='each complete native successor tool exact disjoint from mount guard; existing source mount stock untouched')for xy,g in mount_defs]
   # Whole source guide across each all-three-key column, no local-only
   # sample: exact guard material must be zero.
   col_wires=[cq.Solid.makeCylinder(.4,66.4,V(xx-6.9,-30.4,1.3),V(0,1,0))for xx in(-38,-19,0,19,38)]
   col_guard=overlap(body,cq.Compound.makeCompound(col_wires));assert col_guard<1e-5
   rep.update(actual_marker_volumes=mv,expected_marker_volume=expected,actual_native_mating_mm3=checks,actual_mount_guards=mount_guard,actual_five_full_column_guard_overlap_mm3=col_guard,common_M4_profile=dict(head_bore_mm=7.5,entry_chamfer_mm=.4,entry_mouth_mm=8.3),actual_lower_keys=15,raw={});q.write_text(json.dumps(rep,indent=2));print('actual final marker and mating',checks,flush=True);assert max(checks.values())<1e-5
   for name,s in [('case',body),('bottom-cover',cover),('battery-door',door)]:
    valid(s,name);f=out/(name+'.step');cq.exporters.export(s,str(f));parsed=valid(cq.importers.importStep(str(f)).val(),name+' delivered STEP')
    # Render actual world pose directly from source-native shape. Raw direct
    # topology independently checked; print form for each part also checked.
    raw=out/(name+'.stl');s.exportStl(str(raw),.025,.1,relative=False);r=audit(raw)
    if not r['topology_pass']:
     # Same delivered STEP, no mesh fixes. Exact native equivalence required
     # before accepting direct tessellation of this valid source-native STEP.
     m0=cut(s,parsed).Volume();m1=cut(parsed,s).Volume();absolute=abs(s.Volume()-parsed.Volume());relative=absolute/max(abs(s.Volume()),1.)
     assert max(m0,m1)<1e-5 and absolute<1e-4 and relative<1e-9
     parsed.exportStl(str(raw),.025,.1,relative=False);r=audit(raw);r['parsed_STEP_equivalence']=dict(missing_mm3=m0,added_mm3=m1,integrated_mm3=absolute,relative=relative)
    assert r['topology_pass'],name
    printshape=parsed.translate((0,0,-parsed.BoundingBox().zmin));print_raw=out/(name+'-PRINT.stl');printshape.exportStl(str(print_raw),.025,.1,relative=False);pr=audit(print_raw);assert pr['topology_pass'],name+' print'
    rep['raw'][name]={'world':r,'print':pr,'step_sha256':sha(f),'mesh_sha256':sha(raw),'print_mesh_sha256':sha(print_raw),'native_valid':True};q.write_text(json.dumps(rep,indent=2))
   rep['status']='all15 complete latest native direct-board source-only engineering proof, exact raw pass';q.write_text(json.dumps(rep,indent=2));print(rep['status'],flush=True)
  finally:os.chdir(old)
if __name__=='__main__':main()
