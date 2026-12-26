"""Independent native material conservation after broad M4 socket cuts.
Adaptive integration of actual original native body and revised native shape;
compare exact source tool common in each local crop. No mesh modifications.
"""
import argparse,json
from pathlib import Path
import cadquery as cq
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from broad_m4 import M4,vol,bcommon,bcut,socket
from plate_boss import Plate,centers,valid,V

def load(p):return valid(cq.importers.importStep(str(p)).solids().val())
def mass(s):
 if not s.Solids():return 0.
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,g,1e-8,True,False);return g.Mass()
def main():
 a=argparse.ArgumentParser();a.add_argument('--part',choices=['left','right','center'],required=True);a.add_argument('--base',type=Path,required=True);a.add_argument('--modified',type=Path,required=True);a.add_argument('--out',type=Path,required=True);k=a.parse_args();s,t=load(k.base),load(k.modified);p=M4();q=Plate(thickness=2,split_x=-38.005);rows=[]
 for x,y in centers(q):
  h='center' if x==0 else 'right' if x>0 else 'left'
  if h!=k.part:continue
  roi=cq.Solid.makeBox(18,18,28,V(x-9,y-9,-1));tool=socket(p).translate((x,y,0));old=bcommon(s,roi);new=bcommon(t,roi);common_shape=bcommon(old,tool);common=mass(common_shape);removed=mass(old)-mass(new);residual=mass(bcommon(new,tool));loss=bcut(old,new);added=bcut(new,old);undesired=mass(bcut(loss,common_shape));unremoved=mass(bcut(common_shape,loss));row=dict(station=[x,y],native_local_removed_mm3=removed,native_local_source_tool_common_mm3=common,residual_tool_positive_mm3=residual,mass_conservation_error_mm3=removed-common,exact_actual_material_loss_mm3=mass(loss),exact_added_material_mm3=mass(added),exact_actual_loss_outside_intended_tool_mm3=undesired,exact_intended_loss_not_removed_mm3=unremoved);rows.append(row);print(row,flush=True);assert max(residual,mass(added),undesired,unremoved)<1e-7,row
 full_before,full_after=mass(s),mass(t);n=sum(x['native_local_source_tool_common_mm3']for x in rows);r=dict(rows=rows,adaptive_global_before_mm3=full_before,adaptive_global_after_mm3=full_after,adaptive_global_delta_mm3=full_before-full_after,local_source_tool_sum_mm3=n,adaptive_global_minus_local_mm3=full_before-full_after-n,scope='exact native local source tool positive removal and residual; adaptive global integration numerical, no geometry/mesh edits');print(r,flush=True);assert abs(r['adaptive_global_minus_local_mm3'])<1e-3;r['global_adaptive_tolerance_mm3']=.001;k.out.write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
