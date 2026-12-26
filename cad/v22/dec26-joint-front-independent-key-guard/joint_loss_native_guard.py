"""Independent native source seat/clip/housing/upper cap material guard, on
actual assembly material-loss witness, not joint nominal cutter. Source ring
protects 1mm radial around exact native source well profiles. No original CAD."""
import argparse,json,sys
from pathlib import Path
import cadquery as cq
V=cq.Vector
def main():
 a=argparse.ArgumentParser();a.add_argument('--source-root',type=Path,required=True);a.add_argument('--loss',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();p=k.source_root/'dec25-swarm'/'case-full-42';sys.path[:0]=[str(p/'lower-v9a'),str(p)]
 from lower_integration_v9 import marker,layout,placing,load
 from seat_upper import Seat,extrude,round_wire
 from serial_ops import cut,intersect
 q=load(k.loss);assert q.isValid() and len(q.Solids())==1;d=Seat();box=lambda w,z0,z1:cq.Solid.makeBox(w,w,z1-z0,V(-w/2,-w/2,z0))
 ring=lambda w,r,z0,z1:cut(extrude(w+2,r+1,z0,z1),extrude(w,r,z0,z1))
 loft=lambda w0,w1,r0,r1:cq.Solid.makeLoft([round_wire(w0,r0,d.transition_bottom),round_wire(w1,r1,d.clip_bottom)],ruled=True)
 base=[('nominal_installed_switch_box',box(14,d.switch_bottom,d.housing_bottom)),('source_lower_switch_wall_ring',ring(d.switch_width,d.switch_radius,d.switch_bottom,d.transition_bottom)),('source_transition_shoulder_ring',cut(loft(d.switch_width+2,d.clip_width+2,d.switch_radius+1,d.clip_radius+1),loft(d.switch_width,d.clip_width,d.switch_radius,d.clip_radius))),('source_clip_capture_ring',ring(d.clip_width,d.clip_radius,d.clip_bottom,d.housing_bottom)),('source_housing_wall_ring',ring(d.housing_width,d.housing_radius,d.housing_bottom,d.cap_bottom)),('nominal_cap_air_box',box(d.cap_width,d.cap_bottom,d.cap_top)),('source_nominal_cap_wall_ring_22_minus_20',cut(box(22,d.cap_bottom,d.cap_top),box(20,d.cap_bottom,d.cap_top))),('protected_actual_thumb_upper_slab',box(22,3,3.15))]
 def overlap(t):
  aa,bb=q.BoundingBox(),t.BoundingBox()
  if any(getattr(aa,c+'max')<getattr(bb,c+'min')-1e-7 or getattr(bb,c+'max')<getattr(aa,c+'min')-1e-7 for c in ['x','y','z']):return 0.
  u=intersect(q,t);return u.Volume()
 rows=[]
 for side in ['left','right']:
  for i,c in enumerate(layout()):
   vals=[dict(guard='exact_source_marker',positive_net_loss_overlap_mm3=overlap(marker(c,side)))]+[dict(guard=n,positive_net_loss_overlap_mm3=overlap(placing(t,c,side))) for n,t in base]
   rows.append(dict(key=i+1,side=side,guards=vals))
   if i==20 or any(r['positive_net_loss_overlap_mm3']>1e-8 for r in vals):print(rows[-1],flush=True)
 result=dict(actual_net_loss_volume_mm3=q.Volume(),net_valid=True,rows=rows,guard_scope='exact source positive material-loss witness intersection; 1mm conservative source seat profile ring outside exact native fit features, nominal22 minus20 cap; protected seat slab z3..3.15')
 k.out.write_text(json.dumps(result,indent=2));print('max',max(y['positive_net_loss_overlap_mm3'] for x in rows for y in x['guards']),flush=True)
if __name__=='__main__':main()
