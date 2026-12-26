"""Genuine 3x3 source-native shallow solid macropad sibling; EDITABLE nine-key
layout and radiused tapered upper stock. Front verified Macro15 hardware
placements retained (same actual pack/controller/door/switch/reset and M4).
No original/15-key case solid imported, every switch cut from fresh native
stock using source-generated V9a negative. Run from sibling macro15 dir.
"""
from pathlib import Path
import sys,math,json,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
from battery import rim_outline
from door_m4 import door_blank
from native_clean_ledge import tools as clean_ledge_tools
from natural_manifold_asymmetric import manifold
O=Path('../macro9/tapered-native');O.mkdir(parents=True,exist_ok=True);D=Path('narrow-merged/complete');P=Path('narrow-merged/original-plate-recess-successor');R=Path('..');V=cq.Vector
@dataclass(frozen=True)
class Nine:
 left:float=-57;right:float=54;front:float=-91;back:float=57;upper_half:float=41.;taper_begin:float=-24.;taper_end:float=-9.;corner:float=5.;height:float=18.;cap_floor:float=10.1;pitch:float=19.;rows:int=3;cols:int=3;row_center:float=11.;row_side_x:float=-35.5;trunk_x0:float=-49.5;trunk_x1:float=46.5;rear_mount_x:float=28.;front_right_mount_x:float=45.
 def key_points(self):return [(self.pitch*(i-(self.cols-1)/2),self.row_center+self.pitch*(j-(self.rows-1)/2))for j in range(self.rows)for i in range(self.cols)]
 def points(self):return [(self.left,self.front),(self.right,self.front),(self.right,self.taper_begin),(self.upper_half,self.taper_end),(self.upper_half,self.back),(-self.upper_half,self.back),(-self.upper_half,self.taper_end),(self.left,self.taper_begin)]
 def mounts(self):return [(-self.rear_mount_x,49.5),(self.rear_mount_x,49.5),(10,-83.5),(self.front_right_mount_x,-83.5)]
 def route(self):return replace(Narrow(),stock_left=self.left,stock_right=self.right,stock_width=self.right-self.left,row_side_x=self.row_side_x,x0=self.trunk_x0,x1=self.trunk_x1,rear_screw_x=self.rear_mount_x,front_right_screw_x=self.front_right_mount_x)
def blank9(p=Nine(),z=0,h=None,top=True):
 if h is None:h=p.height
 # True native explicit outline sketch, fillet each convex/concave corner.
 f=cq.Sketch().polygon(p.points())._faces.Faces()[0]
 for xy in p.points():
  v=min(f.Vertices(),key=lambda v:(v.Center()-V(*xy,0)).Length);assert (v.Center()-V(*xy,0)).Length<1e-5
  f=f.fillet2D(p.corner,[v]);assert f.isValid()
 s=valid(cq.Solid.extrudeLinear(f.outerWire().translate((0,0,z)),[],V(0,0,h)),'native tapered 3x3 fresh stock')
 if top:
  es=[e for e in s.Edges()if abs(e.BoundingBox().zmin-(z+h))<1e-6 and abs(e.BoundingBox().zmax-(z+h))<1e-6];s=valid(s.chamfer(1.2,None,es),'native upper 1.2 chamfer')
 return s
def ld(p):return cq.importers.importStep(str(p)).val()
p=Nine();n=p.route();h=Hardware();bp=Battery();L=Layout(width=p.right-p.left);S=Slack();by=L.battery_y+S.battery_shift_y;ry=L.reset_y+S.reset_shift_y
base=blank9(p);body=base;keys=p.key_points();neg=ld(R/'negative-refinement/v9-final-checkpoint/negative-0.05.step');well=rounded((p.cols-1)*p.pitch+22,(p.rows-1)*p.pitch+22,3,p.cap_floor,p.height-p.cap_floor+1,0,p.row_center)
rep={'scope':'actual source-native 3x3 solid stock case, preserved front proven hardware positions; separate sibling not 15-key geometry scaled','params':asdict(p),'actual_stock_max_envelope_mm':[p.right-p.left,p.back-p.front,p.height+2],'upper_width_mm':2*p.upper_half,'keys_xy':keys,'key_well_mm':[60,60],'stock_area_mm2':base.Volume()/p.height,'stock_area_reduction_vs_macro15_rect_percent':100*(1-base.Volume()/p.height/(116*148)),'stages':[]}
def remove(name,*tt):
 global body
 v=body.Volume()
 try:body=valid(cut(body,*tt),name);m='multi/native'
 except Exception as e:
  print('fallback',name,repr(e),flush=True)
  for t in tt:body=valid(cut(body,t),name+' serial')
  m='serial/native'
 r={'feature':name,'removed_mm3':v-body.Volume(),'method':m};rep['stages'].append(r);print(r,flush=True)
remove('native recessed 60x60 rounded keywell',well)
for j in range(3):remove(f'native V9a switch negatives row {j+1}',*[neg.translate((x,y,0))for x,y in keys[j*3:j*3+3]])
cq.exporters.export(body,str(O/'nine-native-keys.step'));body.exportStl(str(O/'nine-native-keys.stl'),.025,.1);print('actual native nine keys raw',audit(O/'nine-native-keys.stl'),flush=True)
shared,_=narrow_shared(n);remove('native scaled routing positions, same shared horizontal storage and deep side trunk',shared)
hw=native_hardware(n)
for k,q in hw.items():remove('actual native Macro15 front source '+k,q)
cq.exporters.export(body,str(O/'nine-keys-native-hardware-stage.step'));print('actual source hardware stage saved',flush=True)
# Three columns and three row native circular source routes with editable endpoints.
cols=[col_guide(x,n)for x in (-19,0,19)];rows=[];branches=[];mouths=[]
for y in (-8,11,30):
 off=12 if y==30 else n.row_y_offset;yy=y+off
 rows.append(tube((n.row_side_x-.5,yy,n.row_trace_z),(27.5,yy,n.row_trace_z),n.row_trace_radius));mouths.append(roof_prism(n.row_side_x-.5,27.5,yy,0,1.6,1.25))
 for x in (-19,0,19):
  branches.append(tube((x+6.9,y+6,n.row_branch_z),(x+6.9,y+off+.6,n.row_branch_z),n.row_trace_radius));mouths.append(roof_prism(y+6,y+off+.6,0,0,1.6,1.25).rotate((0,0,0),(0,0,1),90).translate((x+6.9,0,0)))
remove('native three full column guides',*cols);remove('native three row traces',*rows)
for j in range(3):remove(f'native three switch row branches {j+1}',*branches[j*3:j*3+3])
remove('native lower-only row mouth access',*mouths);remove('native front source reset/service raceway',*service(n));remove('native source battery throat',ld(D/'battery-wire-throat-verified-native.step'))
remove('native source broad nRF collector',manifold());remove('native clean-ledge source tools',*clean_ledge_tools())
remove('native verified Macro15 front power routes',*[ld(Path('power-harness/v2')/(k+'-native-tool.step'))for k in ['reset-bypass','battery-positive-exit','switch-rise']])
# Actual mount stock before cutting same shared native pilot/boss profile.
rep['M4_guard_pre_cut']=[]
for i,(x,y)in enumerate(p.mounts()):
 g=cylinder(6,12,x,y,0);lost=cut(g,body).Volume();rep['M4_guard_pre_cut'].append({'xy':[x,y],'guard_material_missing_mm3':lost});print('M4 guard',x,y,lost,flush=True)
 assert lost<1e-5,('M4 mounting guard',x,y,lost)
 remove('native common M4 pilot '+str(i+1),new_rear_tool(bp,h).translate((x,y-bp.screw_y,0)))
mark=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys];m=intersect(body,cq.Compound.makeCompound(mark));mv=sorted(s.Volume()for s in m.Solids());assert len(mv)==9 and max(abs(v-math.pi*.025**2*.5)for v in mv)<1e-10;rep['marker_volumes']=mv
# Native 2mm separate cover using exact same flange/latch outline and all M4
# owner-authorized shared Ø7.5 cylindrical plus .4 entry geometry.
cover=blank9(p,-2,2,False);dtool=place(cq.Solid.extrudeLinear(rim_outline(bp,bp.seat_clearance,-3),[],V(0,0,4)),12,by,-90,0);cover=valid(cut(cover,dtool,cylinder(6.4,2.2,L.reset_x,ry,-2.1)),'source separate cover service openings')
for x,y in p.mounts():
 cover=valid(fuse(cover,cylinder(h.boss_radius,h.boss_top,x,y,0)).clean(),'native common M4 boss');cover=valid(cut(cover,plate_m4_recess(PlateRecess(h.cover_bottom,h.seat_z,h.boss_top),(x,y))),'native shared M4 recess')
# Identical independently native-generated source battery door checkpoint (not 15-key body).
doorpart=ld(P/'battery-door.step')
rep['actual_mating']={'body_cover':overlap(body,cover),'body_door':overlap(body,doorpart),'cover_door':overlap(cover,doorpart)};assert max(rep['actual_mating'].values())<1e-5
for name,q in [('case',body),('bottom-cover',cover),('battery-door',doorpart)]:
 cq.exporters.export(q,str(O/(name+'.step')));f=O/(name+'-RAW-REVIEW.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1);r=audit(f);rep[name+'_raw']=r;print(name,r,flush=True)
(O/'actual-macro9-audit.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
cq.exporters.export(cq.Compound.makeCompound([body,cover,doorpart]),str(O/'assembly.step'))
