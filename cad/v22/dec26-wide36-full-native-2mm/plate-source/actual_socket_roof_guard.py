"""Independent positive roof thickness and radial insert wall check on actual
full wide36 socket-modified native case. Roof thickness guard is explicitly
ABOVE source conical apex, not a subtractively corrected clearance test.
"""
import argparse,json
from pathlib import Path
import cadquery as cq
from broad_m4 import M4,vol,bcut,bcommon,guard
from plate_boss import Plate,centers,valid,V

def main():
 a=argparse.ArgumentParser();a.add_argument('--part',choices=['left','right','center'],required=True);a.add_argument('--native-case',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();s=valid(cq.importers.importStep(str(k.native_case)).solids().val());p=M4();q=Plate(thickness=2,split_x=-38.005);rows=[]
 for x,y in centers(q):
  h='center' if x==0 else 'right' if x>0 else 'left'
  if h!=k.part:continue
  roi=cq.Solid.makeBox(18,18,28,V(x-9,y-9,-1));b=bcommon(s,roi);radial= cq.Solid.makeCylinder(p.guard_r,p.insert_length,V(x,y,p.insert_face));outer_insert=cq.Solid.makeCylinder(p.insert_od/2,p.insert_length,V(x,y,p.insert_face));wall=bcut(radial,outer_insert);missing=vol(bcut(wall,b));assert missing<1e-7
  tests=[]
  for depth in [.15,.8,1.,1.5,2.,3.,4.]:
   cap=cq.Solid.makeCylinder(p.pilot_radius,depth,V(x,y,p.roof_top));v=vol(bcut(cap,b));tests.append(dict(roof_positive_thickness_mm=depth,missing_mm3=v))
  assert tests[1]['missing_mm3']<1e-7 and tests[2]['missing_mm3']<1e-7,tests;rows.append(dict(station=[x,y],true_apex_z_mm=p.roof_top,positive_roof_disk_radius_mm=p.pilot_radius,insert_OD_mm=p.insert_od,protected_lateral_wall_radial_mm=p.guard_r-p.insert_od/2,radial_wall_missing_mm3=missing,guaranteed_sampled_roof_thickness_mm=max(x['roof_positive_thickness_mm']for x in tests if x['missing_mm3']<1e-7),positive_roof_tests=tests));print(rows[-1],flush=True)
 k.out.write_text(json.dumps(dict(rows=rows,scope='actual positive cylindrical roof material above true conical socket apex; actual positive 1mm radial wall outside nominal OD6.3 insert footprint. No strength/heatset/slicer guarantee'),indent=2))
if __name__=='__main__':main()
