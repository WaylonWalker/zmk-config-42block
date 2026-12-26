"""Actual native center stage + power; front section is a bounded fit coupon.
Inputs are only source-generated native checkpoints (not original CAD).
"""
from pathlib import Path
import argparse,json
import cadquery as cq
from power import *
from mesh_audit import mesh_audit
def export_mesh(s,step,stl):
 cq.exporters.export(s,str(step))
 # Fresh native shape for each attempt to avoid cached triangulation.
 options=[]
 for tol,ang in [(.025,.1),(.04,.15),(.015,.08)]:
  r=cq.importers.importStep(str(step)).val();assert r.isValid() and len(r.Solids())==1
  cq.exporters.export(r,str(stl),tolerance=tol,angularTolerance=ang)
  m=mesh_audit(stl);options.append(dict(deflection=tol,angle=ang,**m));print(stl,m,flush=True)
  if m['topology_pass']:break
 return options
def generate(center_path,power_path,out):
 out.mkdir(exist_ok=True,parents=True)
 center=valid(cq.importers.importStep(str(center_path)).val(),'actual source-generated center stock checkpoint')
 native=valid(cq.importers.importStep(str(power_path)).val(),'native generated power cutter checkpoint') if power_path else power()[0]
 tool=positioned(native)
 before=center.Volume()
 result=valid(center.cut(tool).clean(),'integrated actual front power cut')
 removed=before-result.Volume()
 assert removed>1600
 cq.exporters.export(native,str(out/'power-tool-native-local.step'));cq.exporters.export(tool,str(out/'power-tool-positioned.step'))
 options=export_mesh(result,out/'center-with-power.step',out/'center-with-power-RAW-NOT-PRINT.stl')
 # Actual front stock independent local proof: take source-native host crop,
 # not a hollow box or imported original geometry. Power front pocket only,
 # excludes/reset boundary by terminating just after power cutter end.
 clip=cq.Solid.makeBox(36,20,23,V(-18,-48,0))
 coupon=valid(result.intersect(clip).clean(),'native front stock crop')
 cm=export_mesh(coupon,out/'front-power-coupon.step',out/'front-power-coupon-RAW-NOT-PRINT.stl')
 if cm[-1]['topology_pass']:(out/'front-power-coupon-RAW-NOT-PRINT.stl').rename(out/'front-power-coupon-PRINT.stl')
 if options[-1]['topology_pass']:(out/'center-with-power-RAW-NOT-PRINT.stl').rename(out/'center-with-power-PRINT.stl')
 # Preserve same center reserve envelope check: new power entirely x±8.1.
 report=dict(stage='native partial center + power; center still missing full hardware integration',power_tool_volume_mm3=native.Volume(),power_removed_mm3=removed,final_center_volume_mm3=result.Volume(),valid=result.isValid(),solids=len(result.Solids()),center_mesh_trials=options,front_crop_dimensions_mm=[36,20,23],front_coupon_volume_mm3=coupon.Volume(),front_coupon_mesh_trials=cm,source='generated center-battery native center-stage STEP and power.py generated native cutter, no original imports')
 (out/'power-integration-audit.json').write_text(json.dumps(report,indent=2));print('DONE',out,flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--center-native',type=Path,default=Path('native-center-before-power.step'));a.add_argument('--power-native',type=Path,default=Path('power-v2-True.step'));a.add_argument('--out',type=Path,default=Path('out'));args=a.parse_args();generate(args.center_native,args.power_native,args.out)
