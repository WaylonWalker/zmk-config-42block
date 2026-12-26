"""Actual native right palm keycut checkpoint + native holder negative.
Input is source-generated CAD, never an original right solid.
"""
import argparse,json
from pathlib import Path
from holder import *
from mesh_audit import mesh_audit
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
def serial_cut(a,b):return a._bool_op((a,),(b,),BRepAlgoAPI_Cut(),parallel=False)
def export_mesh(s,out,name,options=((.025,.1),(.04,.15),(.015,.08))):
 step=out/(name+'.step');cq.exporters.export(s,str(step));rows=[]
 for t,g in options:
  r=cq.importers.importStep(str(step)).val();assert r.isValid() and len(r.Solids())==1
  path=out/(name+'-RAW-NOT-PRINT.stl');cq.exporters.export(r,str(path),tolerance=t,angularTolerance=g)
  a=mesh_audit(path);rows.append(dict(deflection=t,angle=g,**a));print(name,a,flush=True)
  if a['topology_pass']:
   path.rename(out/(name+'-RAW-CLEAN-REVIEW.stl'));break
 return rows
def integrate(right_path,stock_path,holder_path,out,full_mesh=False):
 out.mkdir(exist_ok=True,parents=True)
 stock=valid(cq.importers.importStep(str(stock_path)).val(),'native right rounded stock')
 right=valid(cq.importers.importStep(str(right_path)).val(),'native right keys BRep')
 tool=positioned(valid(cq.importers.importStep(str(holder_path)).val(),'native holder tool'))
 # Actual key envelope overlap screen via difference in cut volumes.
 print('native operands loaded',flush=True)
 vstock=stock.Volume();vright=right.Volume()
 sr=valid(serial_cut(stock,tool).clean(),'stock controller cavity');print('stock cut valid',flush=True)
 rr=valid(serial_cut(right,tool).clean(),'right integration')
 removed_stock=vstock-sr.Volume();removed_right=vright-rr.Volume()
 print('stock removed',removed_stock,'keycut removed',removed_right,'difference',removed_stock-removed_right,flush=True)
 # Bounded real rounded palm crop, including case curvature and actual holder cavity.
 clip=cq.Solid.makeBox(70,43,23,V(110,-82,0))
 coupon=valid(rr.intersect(clip).clean(),'actual palm controller crop')
 report=dict(status='native right controller integration validation, not full print release',placement_mm=[180,-60,0],stock_tool_cut_mm3=removed_stock,keycut_tool_cut_mm3=removed_right,existing_keycut_overlap_estimate_mm3=removed_stock-removed_right,right_final_volume_mm3=rr.Volume(),right_valid=rr.isValid(),right_solids=len(rr.Solids()),coupon_volume_mm3=coupon.Volume(),holder_path=str(holder_path),right_native_path=str(right_path),stock_native_path=str(stock_path))
 cq.exporters.export(tool,str(out/'controller-positioned.step'))
 cq.exporters.export(rr,str(out/'right-controller-integrated.step'))
 # Full right mesh optional, known pre-existing deep keycut gate. Local
 # actual palm proof receives independent direct raw topology attempts.
 report['palm_coupon_raw_mesh']=export_mesh(coupon,out,'palm-controller-coupon')
 if full_mesh:report['right_raw_mesh']=export_mesh(rr,out,'right-controller-integrated',options=((.04,.18),))
 (out/'integration-audit.json').write_text(json.dumps(report,indent=2));print('DONE',flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--right-native',type=Path,default=Path('../porta-geometry/lower-v9a-proof/right-lower-21.step'));a.add_argument('--stock-native',type=Path,default=Path('../porta-geometry/seam-proof/right-stock.step'));a.add_argument('--holder-native',type=Path,default=Path('holder-v3-True.step'));a.add_argument('--out',type=Path,default=Path('out-v3'));a.add_argument('--full-mesh',action='store_true');args=a.parse_args();integrate(args.right_native,args.stock_native,args.holder_native,args.out,args.full_mesh)
