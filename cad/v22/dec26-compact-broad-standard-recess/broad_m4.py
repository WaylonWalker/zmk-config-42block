"""Deliberate native M4×8 broad plate retaining redesign.
Preserve source outer plate/boss and all clip pockets; new cap-head aperture,
shaft and tapered support-friendly case receiving boss socket/pilot. Example
M4 hardware envelope matches seam source, actual insert specification pending.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import cadquery as cq,json,math
from plate_boss import Plate,Boss,plate_stock,positive,split,centers,valid,revolve,V
from clip_pockets import add_clips
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common,BRepAlgoAPI_Fuse
@dataclass(frozen=True)
class M4:
    screw_length:float=8.
    head_radius:float=3.5
    head_height:float=4.
    shank_radius:float=2.
    head_clearance_radius:float=3.75
    entry_chamfer:float=.4
    shaft_clearance_radius:float=2.25
    insert_od:float=6.3
    insert_length:float=4.
    pilot_radius:float=2.8
    pilot_depth:float=5.2
    radial_wall:float=1.
    boss_clearance:float=.25
    axial_boss_clearance:float=.2
    slope:float=.84
    roof_tip_r:float=.05
    @property
    def socket_radius(self):return Boss().outside_r+self.boss_clearance
    @property
    def top_socket_radius(self):return Boss().top_r+self.boss_clearance
    @property
    def taper_begin(self):return Boss().height+self.axial_boss_clearance
    @property
    def insert_face(self):return self.taper_begin+(self.top_socket_radius-self.pilot_radius)/self.slope
    @property
    def screw_seat(self):return self.insert_face+self.insert_length-self.screw_length
    @property
    def head_face(self):return self.screw_seat-self.head_height
    @property
    def pilot_top(self):return self.insert_face+self.pilot_depth
    @property
    def roof_top(self):return self.pilot_top+(self.pilot_radius-self.roof_tip_r)/self.slope
    @property
    def guard_r(self):return self.insert_od/2+self.radial_wall

def bcut(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def bcommon(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Common(),parallel=False)
def bfuse(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Fuse(),parallel=False)
def vol(t):return t.Volume() if t.Solids() else 0.
def safe(q):
 try:
  p=q.clean()
  if p.isValid() and len(p.Solids())==len(q.Solids()):return p
 except Exception:pass
 return q

def bore(p=M4()):
 # Owner-confirmed common standard recess. Exact cylindrical head bore Ø7.5,
 # .4×45° entry Ø8.3 at visible z−3. Flat seat and Ø4.5 shaft unchanged.
 from plate_m4_recess import PlateRecess,plate_m4_recess
 return plate_m4_recess(PlateRecess(plate_bottom=-3.,seat_z=p.screw_seat,boss_top=6.,head_bore_d=2*p.head_clearance_radius,entry_chamfer=p.entry_chamfer,shaft_bore_d=2*p.shaft_clearance_radius))

def socket(p=M4()):
 # Source boss positive envelope + radial/axial clearance, followed by
 # support-friendly 40deg transition to short M4 insert bore and apex roof.
 r=p.socket_radius;R=p.top_socket_radius;t=p.taper_begin
 pts=[(0,-.2),(r+.70,-.2),(r+.70,0),(r,.70),(r,3.8),(R,5.5),(R,t),(p.pilot_radius,p.insert_face),(p.pilot_radius,p.pilot_top),(p.roof_tip_r,p.roof_top),(0,p.roof_top)]
 return revolve(pts,{})
def screw(p=M4()):
 return valid(cq.Solid.makeCylinder(p.head_radius,p.head_height,V(0,0,p.head_face)).fuse(cq.Solid.makeCylinder(p.shank_radius,p.screw_length,V(0,0,p.screw_seat))).clean())
def guard(p=M4()):return cq.Solid.makeCylinder(p.guard_r,p.insert_length,V(0,0,p.insert_face))
def insert(p=M4()):return cq.Solid.makeCylinder(p.insert_od/2,p.insert_length,V(0,0,p.insert_face)).cut(cq.Solid.makeCylinder(p.shank_radius,p.insert_length,V(0,0,p.insert_face)))
def plate_parts(p=M4(),b=Boss(),q=Plate()):
 assert p.screw_seat<3.8 and p.head_face>-3 and p.screw_seat+p.screw_length-p.insert_face>=p.insert_length-1e-6
 s=plate_stock(q);pos=positive(b);neg=bore(p)
 for x,y in centers(q):
  s=valid(safe(bfuse(s,pos.translate((x,y,0)))));s=valid(safe(bcut(s,neg.translate((x,y,0)))))
 return add_clips(split(s,q),q)

def load(path):return valid(cq.importers.importStep(path).solids().val())
def local(s,x,y,p=M4()):
 q=cq.Solid.makeBox(18,18,26,V(x-9,y-9,-1));return bcommon(s,q)
def main():
 out=Path('out');out.mkdir(exist_ok=True);p=M4();q=Plate();bp=Boss();pos=positive(bp);sock=socket(p);sc=screw(p);g=guard(p);iv=insert(p)
 plates=plate_parts(p,bp,q)
 for i,s in enumerate(plates):
  cq.exporters.export(s,str(out/f'plate-{i}-M4.step'));s.translate((0,0,3)).exportStl(str(out/f'plate-{i}-M4-upright.stl'),.025,.1,relative=False)
 # Actual current stable native case source outputs, no source reference import.
 root=Path('..');sidepaths={h:root/'porta-geometry/rim-chamfer-proof'/f'{h}-rim-chamfer-v1.step' for h in ['left','right']}
 paths={**sidepaths,'center':root/'center-seam-negatives/out/center-native-equivalent-rim-review.step'}
 cs={h:load(str(path)) for h,path in paths.items()}
 # Existing original center socket is a deliberate independent authored native cutter.
 # Restore only this old cutter volume within native source stock; prove it does
 # not intersect other center hardware voids before making the M4 socket.
 raw=load(str(root/'porta-geometry/seam-proof/center-stock.step'));old=load(str(root/'center-battery/out-latch/original-front-insert-benchmark.step'))
 restore=bcommon(raw,old);other=[load(str(root/'center-battery/out-latch/reset-unblended.step')),load(str(root/'center-power/out/power-tool-positioned.step')),load(str(root/'center-roof-orientation/out/battery-transverse.step')).rotate((0,0,0),(0,0,1),-90).translate((0,25,1))]
 clashes=[vol(bcommon(restore,b)) for b in other];print('center isolated old cutter restore',restore.Volume(),clashes,flush=True);assert max(clashes)<1e-5
 cs['center']=valid(safe(bfuse(cs['center'],restore)))
 rows=[]
 for x,y in centers(q):
  hand='center' if x==0 else 'right' if x>0 else 'left';i=0 if x<q.split_x else 1
  body=cs[hand];b=local(body,x,y,p);T=lambda a:a.translate((x,y,0));gp=T(g);tp=T(sock);st=T(sc);ins=T(iv)
  guardmiss=vol(bcut(gp,b));tool_inter=vol(bcommon(tp,b));before_plate_overlap=vol(bcommon(plates[i],b))
  # Before committing actual body cut, ensure blind roof and insert guard are within actual case.
  roof=cq.Solid.makeCylinder(p.pilot_radius,.15,V(x,y,p.roof_top-.15));roof_missing=vol(bcut(roof,b))
  row=dict(hand=hand,position=[x,y],insert_guard_missing_mm3=guardmiss,socket_removed_material_local_mm3=tool_inter,roof_guard_missing_mm3=roof_missing,before_plate_overlap_mm3=before_plate_overlap)
  print('local prefit',row,flush=True);assert guardmiss<1e-5 and roof_missing<1e-5
  after=valid(safe(bcut(body,tp)));al=local(after,x,y,p)
  pd=vol(bcommon(plates[i],al));sd=vol(bcommon(st,al))+vol(bcommon(st,plates[i]));
  # Heatset outer cylinder intentionally displaces material; evaluate actual wall guard outside pilot separately.
  annulus=bcut(gp,T(cq.Solid.makeCylinder(p.pilot_radius,p.insert_length,V(0,0,p.insert_face))))
  wallmiss=vol(bcut(annulus,al));
  row.update(after_plate_overlap_mm3=pd,screw_material_overlap_mm3=sd,insert_wall_material_missing_mm3=wallmiss,nominal_insert_engagement_mm=p.insert_length,head_recess_mm=p.head_face+3,case_valid=after.isValid());print('actual full case cut result',row,flush=True)
  assert max(pd,sd,wallmiss)<1e-5;cs[hand]=after;rows.append(row);(out/'m4-fit-progress.json').write_text(json.dumps(rows,indent=2))
 for h,s in cs.items():cq.exporters.export(s,str(out/(h+'-M4-socket-case.step')));s.exportStl(str(out/(h+'-M4-socket-case-RAW.stl')),.025,.1,relative=False)
 (out/'m4-fit-report.json').write_text(json.dumps(dict(params=asdict(p),insert_face=p.insert_face,screw_seat=p.screw_seat,roof_top=p.roof_top,center_restore_other_hardware_overlap_mm3=clashes,rows=rows,scope='actual source-native current stable side/center bodies; latest row routing and seam M4 overlays need independent later integration; physical heatset/print not verified'),indent=2))
if __name__=='__main__':main()
