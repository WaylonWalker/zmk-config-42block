"""Genuine near-square 3×3 concept stock and keyfield, no donor case.
The exact source-generated V9a lower negative is independently cut. Wireless
variant raises entire native key plane above measured non-compression pack.
Only layout/packing stage: wiring/socket insertion, compact connector sled,
plate and support checks remain explicit subsequent work."""
from pathlib import Path
from dataclasses import dataclass,asdict
import sys,json,math,cadquery as cq
from PIL import Image
sys.path[:0]=['.'];from narrow_merged import *
from raw_mesh_audit_vector import audit
R=Path('..');O=R/'macro9/compact-native';O.mkdir(exist_ok=True);B=Path('power-harness/reference13');C=R/'center-battery-m4-successor/out-measured-battery';V=cq.Vector
@dataclass(frozen=True)
class Compact:
 name:str; width:float=92.;depth:float=84.; key_x:float=9.;key_y:float=0.;pitch:float=19.;base_h:float=18.;raise_keys:float=0.;battery:bool=False
 @property
 def height(self):return self.base_h+self.raise_keys
 @property
 def keys(self):return [(self.key_x+(i-1)*self.pitch,self.key_y+(j-1)*self.pitch)for j in range(3)for i in range(3)]
def box(x0,y0,z0,w,d,h):return cq.Solid.makeBox(w,d,h,V(x0,y0,z0))
def ld(p):return cq.importers.importStep(str(p)).val()
def packcenter(q,x,y,z):
 b=q.BoundingBox();return q.translate((x-(b.xmin+b.xmax)/2,y-(b.ymin+b.ymax)/2,z-b.zmin))
def blank(p):return rounded(p.width,p.depth,5,0,p.height,0,0)
def export(q,p):
 cq.exporters.export(q,str(p.with_suffix('.step')));q.exportStl(str(p.with_suffix('.stl')),.025,.1)
def run(p):
 d=O/p.name;d.mkdir(exist_ok=True);s=blank(p);neg=ld(R/'negative-refinement/v9-final-checkpoint/negative-0.05.step');well=rounded(60,60,3,10.1+p.raise_keys,p.height-10.1-p.raise_keys+1,p.key_x,p.key_y);body=valid(cut(s,well),'native 60x60 recessed keyfield');export(body,d/'silhouette-keywell')
 qneg=[neg.translate((x,y,p.raise_keys))for x,y in p.keys];kall=cq.Compound.makeCompound(qneg)
 # Board positive reference13 rigid move x +3 to centered x−33; front USB
 # old source wall −91 translated +49 to new source front −42.
 pp={k:ld(B/f'ref13-macro-{k}.step').translate((3,49,0))for k in ['pcb','gold','metal','chip','cream']}
 pcb=cq.Compound.makeCompound(list(pp.values()));export(pcb,d/'reference13-board')
 # Explicit candidate envelope for new strip sled, not actual validated holder.
 # Reference13 PCB held at source z2.6..4.2 and proposed female tails <=12.55.
 bay=box(-44,-42,-.1,22,39,14.1);export(bay,d/'proposed-sled-bay-envelope')
 BAY=bay.BoundingBox();btol=1e-6;bounds={k:bbox(q)for k,q in pp.items()};inside={k:(v[0]>=BAY.xmin-btol and v[1]<=BAY.xmax+btol and v[2]>=BAY.ymin-btol and v[3]<=BAY.ymax+btol and v[4]>=BAY.zmin-btol and v[5]<=BAY.zmax+btol)for k,v in bounds.items()};rep={'scope':'near-square source-stock/keyfield + actual positive pack and official-reference PCB envelope layout; not actual compact sled or electrical/print fit','params':asdict(p),'assembled_external_mm':[p.width,p.depth,p.height+2],'key_xy':p.keys,'actual_key_field_mm':[60,60],'new_sled_guard_bounds_mm':bbox(bay),'reference13_board_positive_bounds_mm':bounds,'reference13_board_groups_bbox_fully_inside_sled_envelope':inside,'source_key_negative_sled_guard_overlap_mm3':[overlap(bay,q)for q in qneg],'key_well_sled_guard_overlap_mm3':overlap(well,bay),'positive_pack':False}
 if p.battery:
  pack=packcenter(ld(C/'pack-local.step'),p.key_x,0,.4);guard=packcenter(ld(C/'clearance-local.step'),p.key_x,0,.4);terminal=ld(C/'terminal_guard-local.step');delta=pack.Center()-ld(C/'pack-local.step').Center();terminal=terminal.translate(delta)
  # Separate non-compression chamber below sockets. An insulating removable
  # shield is needed at upper surface; current positive guard only, not final.
  cav=box(-8,-24,-.1,34,48,9.0);export(pack,d/'measured-EEMB');export(guard,d/'measured-EEMB-noncompression-guard');export(terminal,d/'measured-EEMB-terminal-guard');export(cav,d/'proposed-pack-chamber-envelope')
  rep.update(positive_pack=True,pack_bbox=bbox(pack),noncompression_guard_bbox=bbox(guard),terminal_guard_bbox=bbox(terminal),pack_guard_sled_guard_overlap_mm3=overlap(guard,bay),terminal_guard_sled_guard_overlap_mm3=overlap(terminal,bay),pack_guard_key_negative_overlap_mm3=[overlap(guard,q)for q in qneg],terminal_guard_key_negative_overlap_mm3=[overlap(terminal,q)for q in qneg],pack_chamber_key_negative_overlap_mm3=[overlap(cav,q)for q in qneg],pack_guard_outside_candidate_cavity_mm3=cut(guard,cav).Volume(),terminal_guard_outside_candidate_cavity_mm3=cut(terminal,cav).Volume(),warning='battery below keyfield, no pouch compression; actual socket insertion through lower support structure and removable electrically insulating shield must be demonstrated. 34mm battery chamber ceiling needs native support audit; do not claim support-free yet.')
 # Export current layout proof in advance of nine lower cuts. Source stock,
 # actual well, explicit positive board/pack envelope artifacts.
 (d/'layout-preflight.json').write_text(json.dumps(rep,indent=2));print(p.name,rep,flush=True)
 if p.battery:
  rep['decision']='REJECTED: full translated lower cutter intersects measured pack; use separate upper/lower module successor';(d/'layout-preflight.json').write_text(json.dumps(rep,indent=2));return
 for j in range(3):
  body=valid(cut(body,*qneg[j*3:j*3+3]),'native nine lower switch cuts');print(p.name,'native row',j+1,flush=True)
 export(body,d/'nine-key-native-layout');m=audit(d/'nine-key-native-layout.stl');rep['nine_key_raw']=m
 marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,p.raise_keys+2.2))for x,y in p.keys];vs=sorted(q.Volume()for q in intersect(body,cq.Compound.makeCompound(marks)).Solids());rep['marker_volumes_mm3']=vs;assert len(vs)==9 and max(abs(v-math.pi*.025**2*.5)for v in vs)<1e-10
 (d/'layout-preflight.json').write_text(json.dumps(rep,indent=2));print('native complete',p.name,m,flush=True)
run(Compact('usb-only-side-sled'))
# Rejected monolithic full translated cutter experiment deliberately not rebuilt by default.
if '--rejected-wireless-diagnostic' in sys.argv:
 run(Compact('wireless-measured-pack-stacked',raise_keys=10,battery=True))
