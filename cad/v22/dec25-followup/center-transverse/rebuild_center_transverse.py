"""Exact native roof/latch representation-only regeneration of latest center.
Input checkpoints all source-generated native geometry; no original references.
"""
from pathlib import Path
from battery import *
from center_tools import reset_tool
from latch import battery_with_latch
from roof_native import cavity_transverse
from latch_transverse import build as latch_transverse
from mesh_audit import mesh_audit
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
import json
def vol(s):
 gp=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,gp,1e-8);return gp.Mass()
def cmp(a,b):
 x=a.cut(b);y=b.cut(a)
 return dict(old_volume_mm3=vol(a),new_volume_mm3=vol(b),old_minus_new_mm3=vol(x),new_minus_old_mm3=vol(y),valid=x.isValid() and y.isValid())
def new_battery(p=Battery()):
    s=cavity_transverse(p)
    for t in [rim(p),insert_tool(replace(Insert(),center_y=p.screw_y)),latch_transverse(width=p.width-2,length=p.length)]:
       s=valid(s.fuse(t).clean(),'native transverse battery assembly')
    return s
def main():
 out=Path('out');out.mkdir(exist_ok=True)
 old=battery_with_latch();new=new_battery()
 toolcmp=cmp(old,new);print('whole battery comparison',toolcmp,flush=True)
 assert toolcmp['valid'] and abs(toolcmp['old_minus_new_mm3'])<.001 and abs(toolcmp['new_minus_old_mm3'])<.001
 cq.exporters.export(new,str(out/'battery-transverse.step'))
 cq.exporters.export(new,str(out/'battery-transverse.stl'),tolerance=.025,angularTolerance=.1)
 tm=mesh_audit(out/'battery-transverse.stl');print('battery mesh',tm,flush=True)
 stock=valid(cq.importers.importStep('native-center-stock.step').val(),'native stock')
 center=stock;cuts=[]
 parts=[('battery-transverse',positioned(new,Battery())),('reset-unblended',reset_tool(blend=False)),('original-front-insert',insert_tool()),('power-v2',cq.importers.importStep('power-tool-positioned.step').val())]
 for name,t in parts:
   before=center.Volume();center=valid(center.cut(t).clean(),name)
   cuts.append(dict(feature=name,removed=before-center.Volume(),remaining=center.Volume(),valid=True));print(cuts[-1],flush=True)
 step=out/'center-transverse.step';cq.exporters.export(center,str(step))
 old_center=valid(cq.importers.importStep('prior-native-center.step').val(),'prior center')
 delta=vol(center)-vol(old_center)
 print('center adaptive volume delta',delta,flush=True)
 options=[]
 for t,g in [(.025,.1),(.03,.15),(.015,.08),(.04,.2)]:
   rr=cq.importers.importStep(str(step)).val();assert rr.isValid() and len(rr.Solids())==1
   path=out/'center-transverse-RAW-NOT-PRINT.stl'
   cq.exporters.export(rr,str(path),tolerance=t,angularTolerance=g)
   m=mesh_audit(path);options.append(dict(deflection=t,angle=g,**m));print('center raw mesh',m,flush=True)
   if m['topology_pass']:break
 if m['topology_pass']:path.rename(out/'center-transverse-RAW-CLEAN-REVIEW.stl')
 report=dict(status='NATIVE EXACT MATERIAL REPARAMETERIZATION; review center, not print-certified complete hardware',battery_equivalence=toolcmp,battery_raw_mesh=tm,center_cuts=cuts,center_volume_mm3=vol(center),prior_center_volume_mm3=vol(old_center),center_delta_mm3=delta,raw_mesh_trials=options,limitations='physical model unchanged; reset/lower battery discrepancy remain; full seam/cover/wire integration unresolved; exhaustive crossing and support tests separate')
 (out/'transverse-audit.json').write_text(json.dumps(report,indent=2));print('DONE',flush=True)
if __name__=='__main__':main()
