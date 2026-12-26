"""Deliberate native flush battery service window in broad M4 bottom plate.
Source native rim outline, visible .3mm clearance, deeper one-sided native lead-in.
Paired plate split/clip location adjusted left3mm to retain clip pockets instead
of cutting their original y positions; original benchmark and M4 plate preserved.
"""
from dataclasses import dataclass,asdict,replace
from pathlib import Path
import cadquery as cq,json,sys
from broad_m4 import M4,plate_parts,bcut,bcommon,bfuse,safe,vol
from plate_boss import Plate,Boss,positive,centers,valid,V
from clip_pockets import Clip,cutters
sys.path.insert(0,str(Path('../center-roof-orientation').resolve()))
from battery import Battery,rim_outline,positioned
@dataclass(frozen=True)
class Service:
    clearance_mm:float=.30
    front_lead_mm:float=1.10
    visible_front_relief_mm:float=.35
    lead_rise_mm:float=.45
    plate_split_shift_mm:float=-3.

def aperture(p=Service(),b=Battery()):
 # Source panel footprint local z−4(world−3) to−2(world−1), upper ring extends above.
 # Nominal outline cut through full plate at exact .3 outward offset.
 a=cq.Solid.extrudeLinear(rim_outline(b,p.clearance_mm,-4.2),[],V(0,0,4.4))
 # Local +Y maps to world +X; lead toward latch side (world−X). This
 # grows opening on rise, preserving source support-friendly build.
 w00=rim_outline(b,p.clearance_mm,-4.2).translate((0,-p.visible_front_relief_mm,0));w0=rim_outline(b,p.clearance_mm,-4.0).translate((0,-p.visible_front_relief_mm,0));w1=rim_outline(b,p.clearance_mm,-4+p.lead_rise_mm).translate((0,-p.front_lead_mm,0))
 l=valid(cq.Solid.makeLoft([w00,w0,w1],ruled=True));e=valid(cq.Solid.extrudeLinear(w1,[],V(0,0,4.0)))
 tool=valid(safe(bfuse(a,l,e)));return positioned(tool,b)
def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def pose(s,angle,dy,dz,b=Battery()):return positioned(s.rotate((0,-27,1.5),(1,-27,1.5),angle).translate((0,dy,dz)),b)
def poses():
 # Dense 0.25mm translation and 0.5degree angular sampling of original native
 # latch insertion sequence; measured actual intersections, not animation.
 return [(-10,1,-4+i*.25) for i in range(17)]+[(-10,1-i*.125,0) for i in range(1,9)]+[(-10+i*.5,0,0) for i in range(1,21)]
def main():
 p=Service();b=Battery();m=M4();q=replace(Plate(),split_x=Plate().split_x+p.plate_split_shift_mm,boss_rear_x=float(sys.argv[1]) if len(sys.argv)>1 else 136.5,boss_rear_y=float(sys.argv[2]) if len(sys.argv)>2 else 63.);out=Path('out');out.mkdir(exist_ok=True)
 parts=plate_parts(m,Boss(),q);tool=aperture(p,b);left,right=parts
 apos=[positive().translate((x,y,0)) for x,y in centers(q)];boss_overlap=[vol(bcommon(tool,s)) for s in apos]
 top,lower=cutters(Clip());clips=[]
 for i in range(2):
  for y in Clip().slots_y:
   for name,t in [('upper',top),('lower',lower)]:
    if i==0:t=t.mirror('YZ')
    w=t.translate((q.split_x+q.split_gap/2,y,0));clips.append(dict(plate=i,y=y,feature=name,aperture_overlap_mm3=vol(bcommon(w,tool)),minimum_exact_clearance_mm=w.distance(tool)))
 print('boss',boss_overlap,'clip min',min(r['minimum_exact_clearance_mm'] for r in clips),flush=True);assert max(boss_overlap+[r['aperture_overlap_mm3'] for r in clips])<1e-5 and min(r['minimum_exact_clearance_mm'] for r in clips)>1.
 new=valid(safe(bcut(right,tool)));assert new.Volume()<right.Volume()
 doorroot=Path('../center-battery-m4-successor/out-flush-door');door=load(doorroot/'door-flush-local.step');dw=load(doorroot/'door-flush-world.step');screw=load(doorroot/'door-flush-screw-world.step')
 static={'left_door_mm3':vol(bcommon(left,dw)),'right_door_mm3':vol(bcommon(new,dw)),'left_screw_mm3':vol(bcommon(left,screw)),'right_screw_mm3':vol(bcommon(new,screw)),'driver_access_mm3':vol(bcommon(new,cq.Solid.makeCylinder(1.5,30,V(32.5,25,-25))))};print('static',static,flush=True)
 # Actual local plate region encloses door's full opening envelope, exact native Booleans.
 region=cq.Solid.makeBox(100,60,18,V(-45,0,-10));local=bcommon(new,region);rows=[]
 for a,y,z in poses():
  t=pose(door,a,y,z,b);v=vol(bcommon(t,local));r=dict(angle_deg=a,rearward_mm=y,vertical_mm=z,plate_overlap_mm3=v);rows.append(r)
  if v>1e-6:print('COLLISION',r,flush=True)
 report=dict(params=asdict(p),plate_split_x_mm=q.split_x,plate_params=asdict(q),boss_overlap_mm3=boss_overlap,clip_keepouts=clips,actual_static=static,path_samples=rows,aperture_removed_mm3=right.Volume()-new.Volume(),native_valid=[left.isValid(),new.isValid()],status='native source service aperture candidate; physical battery/door/plate print and hidden M4 overlay integration pending')
 (out/'service-aperture-proof.json').write_text(json.dumps(report,indent=2));print('worst path',max(r['plate_overlap_mm3'] for r in rows),flush=True)
 cq.exporters.export(tool,str(out/'service-aperture-tool.step'))
 for i,s in enumerate([left,new]):cq.exporters.export(s,str(out/f'plate-{i}-M4-service.step'));s.translate((0,0,3)).exportStl(str(out/f'plate-{i}-M4-service-upright.stl'),.025,.1,relative=False)
 assert max([*static.values(),*[r['plate_overlap_mm3'] for r in rows]])<1e-5
if __name__=='__main__':main()
