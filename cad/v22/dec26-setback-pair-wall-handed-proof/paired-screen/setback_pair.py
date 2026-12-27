"""Nominal two internal setback station mutual interference and underside cover outline check.
Source native features only; not an integrated case or relief of secondary Y."""
from pathlib import Path
import argparse,sys,json,math
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--repo',type=Path,required=True);A.add_argument('--coupon',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args()
r=a.repo.resolve()/'cad/v22';c=a.coupon.resolve();d=a.out.resolve()
base=r/'dec26-joined-family-full-source-ci';sys.path[:0]=[str(c/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(base),str(r/'dec26-broad-original')]
from reusable_joint import native_feature_tools,place
from determinate import box
from plate_boss import Plate,plate_stock,centers,positive,Boss
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def ov(a,b):
 x,y=a.BoundingBox(),b.BoundingBox()
 if x.xmin>=y.xmax or x.xmax<=y.xmin or x.ymin>=y.ymax or x.ymax<=y.ymin or x.zmin>=y.zmax or x.zmax<=y.zmin:return 0.
 try:
  t=a.intersect(b)
  if not t.isValid():return {'error':'invalid common'}
  return vol(t)
 except Exception as e:return {'error':repr(e)}
def bbox(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def distance(a,b):
 try:return a.distance(b)
 except Exception as e:return {'error':repr(e)}
rs=json.loads((d/'internal-setback-mandatory-map.json').read_text())
ss=sorted([x for x in rs['stations'] if x.get('conditional_survivor')],key=lambda x:x['xy_mm'][1]);assert len(ss)==2
names=['center_positive','side_positive','center_receiver_cut','access_cut','shaft_cut','insert_pilot_cut','insert_positive_guard','bearing_positive_guard','roof_guard','screw_positive','driver_access','insert_tool_access']
F=[]
for i,s in enumerate(ss):
 f=native_feature_tools(secondary_yaw=bool(i));x,y=s['xy_mm'];a=s['yaw'];F.append({n:place(f[n],x,y,a)for n in names})
report=[]
for x in names:
 for y in names:
  q,t=F[0][x],F[1][y]
  # All cross station volume collisions recorded. Free/free overlap not
  # automatically physical issue; driver rods may be sequential.
  v=ov(q,t)
  if isinstance(v,dict) or v>1e-7:report.append({'front':x,'rear':y,'common_mm3':v})
plate=plate_stock(Plate(thickness=2.))
battery_reserved=box(-29.5,39.75,5,43.5,-2.1,0.1)
battery_full=box(-29.5,39.75,5,43.5,-9,16)
bosses=[positive(Boss(base_thickness=2.)).translate((x,y,0)) for x,y in centers(Plate(thickness=2.))]
mouth=[]
for i,f in enumerate(F):
 m=f['access_cut'].intersect(box(-250,250,-200,200,-.05,0));v=vol(m);q=ov(m,plate)
 mouth.append(dict(station=i,access_mouth_bbox=bbox(m),mouth_volume_mm3=v,source2mm_plate_coverage_pct=(100*q/v if isinstance(q,float) and v else q),mouth_battery_reserved_overlap_mm3=ov(m,battery_reserved),seated_screw_cover_overlap_mm3=ov(f['screw_positive'],plate),seated_screw_battery_reserved_overlap_mm3=ov(f['screw_positive'],battery_reserved),boss_overlaps=[ov(m,b)for b in bosses],seated_screw_battery_full_mm3=ov(f['screw_positive'],battery_full),driver_battery_full_mm3=ov(f['driver_access'],battery_full),heater_battery_full_mm3=ov(f['insert_tool_access'],battery_full),driver_removed_cover_required=True))
r={'scope':'nominal native pair interaction, original source 2mm plate outline/boss and battery conservative area only, no final cover aperture/retention release; same frozen local dimensions, shifted internal datum and opposing yaw; secondary hard guide remains in this screen and still needs longitudinal float; driver must access when cover removed','station_xy_mm':[s['xy_mm']for s in ss],'separation_mm':math.dist(ss[0]['xy_mm'],ss[1]['xy_mm']),'cross_station_hits':report,'positive_tongue_min_distance_mm':distance(F[0]['side_positive'],F[1]['side_positive']),'receiver_min_distance_mm':distance(F[0]['center_receiver_cut'],F[1]['center_receiver_cut']),'driver_to_driver_distance_mm':distance(F[0]['driver_access'],F[1]['driver_access']),'screw_min_distance_mm':distance(F[0]['screw_positive'],F[1]['screw_positive']),'cover':mouth}
(d/'setback-pair-interaction.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
