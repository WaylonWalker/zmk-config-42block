"""Source-only five-station preflight to wide36 newly generated native stock,
exact all36 frozen V9a key negative and marker guards. Do not apply case socket
cuts until final full side/center body proof passes independently.
"""
import argparse,json,sys
from pathlib import Path
import cadquery as cq
from broad_m4 import M4,vol,bcut,bcommon,socket,guard,screw
from plate_boss import Plate,centers,valid,V
from m4_shcs import M4 as Actual,positive as screw_positive,pose

def ov(a,b):
 x,y=a.BoundingBox(),b.BoundingBox()
 if any(getattr(x,k+'max')<getattr(y,k+'min')-1e-7 or getattr(y,k+'max')<getattr(x,k+'min')-1e-7 for k in ['x','y','z']):return 0.
 return vol(bcommon(a,b))
def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def main():
 a=argparse.ArgumentParser();a.add_argument('--fresh-prep',type=Path,required=True);a.add_argument('--native-plate',type=Path,required=True);a.add_argument('--family-source',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();sys.path.insert(0,str(k.family_source.resolve()));from family import build_layout;from family_proof import placed
 keys=build_layout('wide36');mx=load(k.fresh_prep/'lower-native-full.step');plates=[load(k.native_plate/f'plate-{i}-world.step') for i in range(2)];stocks={h:load(k.fresh_prep/f'{h}-stock.step') for h in ['left','center','right']};p=M4();q=Plate(thickness=2.,split_x=-38.005);rows=[];ap=Actual();actual=screw_positive(ap,detailed=False)
 for x,y in centers(q):
  h='center' if x==0 else 'right' if x>0 else 'left';i=0 if x<q.split_x else 1;T=lambda z:z.translate((x,y,0));s=T(socket(p));gp=T(guard(p));roof=cq.Solid.makeCylinder(p.pilot_radius,.15,V(x,y,p.roof_top-.15));sc=pose(actual,(x,y,p.screw_seat),(0,0,1));br=ap.head_d/2-ap.head_seat_chamfer;be=T(cq.Solid.makeCylinder(br,.05,V(0,0,p.screw_seat)).cut(cq.Solid.makeCylinder(p.shaft_clearance_radius,.05,V(0,0,p.screw_seat))));barea=ov(plates[i],be)/.05
  hits=[]
  for side in ['right','left']:
   for j,c in enumerate(keys):
    t=placed(mx,c,side);w=placed(cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35)),c,side);r=dict(side=side,key=j+1,receiving_socket_negative_mm3=ov(s,t),insert_wall_negative_mm3=ov(gp,t),roof_guard_negative_mm3=ov(roof,t),source_marker_overlap_mm3=ov(s,w));
    if max(v for nm,v in r.items() if nm.endswith('mm3'))>1e-9:hits.append(r)
  b=stocks[h];row=dict(hand=h,x=x,y=y,insert_full_guard_outside_stock_mm3=vol(bcut(gp,b)),roof_guard_outside_stock_mm3=vol(bcut(roof,b)),actual_common_shcs_to_plate_mm3=ov(sc,plates[i]),actual_bearing_annulus_mm2=barea,expected_annulus_mm2=be.Volume()/.05,key_conflicts=hits);rows.append(row);print(json.dumps(row),flush=True)
 k.out.write_text(json.dumps(dict(rows=rows,keys=36,scope='fresh source prep stock and exact complete native MX key negatives; current full post-cut side/center still separately gated; no seam joint or physical assembly claim'),indent=2))
if __name__=='__main__':main()
