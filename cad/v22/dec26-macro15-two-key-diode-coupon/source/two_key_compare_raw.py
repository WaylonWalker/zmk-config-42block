"""Independent actual native raw section comparison of local physical coupon.
Exact complex BRep comparison returned contradictory disconnected material;
this audit reports sampled signed occupancy, not exact geometric proof.
"""
from pathlib import Path
import argparse,json,cadquery as cq,numpy as np
from support_screen import load,mask_at
from matrix_native_witness import overlap,V
def main():
 a=argparse.ArgumentParser();a.add_argument('--actual',type=Path,required=True);a.add_argument('--coupon',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--half-x',type=float,default=9.2);x=a.parse_args();A=load(x.actual);B=load(x.coupon/'two-key-matrix-diode-fit-coupon.stl');xs=np.arange(-x.half_x+.05,x.half_x,.1);ys=np.arange(-17.2+.05,20.,.1);zs=np.arange(.1+0.00013,10.1,.2);rows=[]
 for z in zs:
  aa=mask_at(A,z,xs,ys);bb=mask_at(B,z,xs,ys);a0=int((aa&~bb).sum());b0=int((bb&~aa).sum());rows.append(dict(z_mm=float(z),actual_material_pixels=int(aa.sum()),coupon_material_pixels=int(bb.sum()),missing_pixels=a0,added_pixels=b0))
 report=dict(scope='sampled actual source-native mesh local material, not exact BRep replacement; original exact boolean comparator was contradictory',sample_xy_mm=.1,sample_z_mm=.2,bounds_mm=[-x.half_x,x.half_x,-17.2,20.,0.,10.1],actual_missing_voxel_mm3=sum(z['missing_pixels']for z in rows)*.002,actual_added_voxel_mm3=sum(z['added_pixels']for z in rows)*.002,total_actual_material_voxel_mm3=sum(z['actual_material_pixels']for z in rows)*.002,total_coupon_material_voxel_mm3=sum(z['coupon_material_pixels']for z in rows)*.002,rows=rows)
 b=cq.importers.importStep(str(x.coupon/'two-key-matrix-diode-fit-coupon.step')).val();assert b.isValid()
 col=cq.Solid.makeCylinder(.4,50,V(-6.9,-23,1.3),V(0,1,0));rows=[cq.Solid.makeCylinder(.4,24,V(-12,y,.45),V(1,0,0))for y in(6,25)];report['actual_full_column_guard_case_mm3']=overlap(b,col);report['actual_both_row_guard_case_mm3']=[overlap(b,g)for g in rows];report['actual_both_crossing_wires_mm3']=[overlap(col,g)for g in rows];assert max(report['actual_full_column_guard_case_mm3'],*report['actual_both_row_guard_case_mm3'],*report['actual_both_crossing_wires_mm3'])<1e-5
 x.output.write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items()if k!='rows'},flush=True)
if __name__=='__main__':main()
