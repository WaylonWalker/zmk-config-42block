"""Fresh source-only Macro15 vs our prior native source-generated checkpoint.
Use exact adaptive signed native mass and Boolean difference; no owner original
geometry and no mesh alteration. A failed Boolean must be reported, not accepted.
"""
from pathlib import Path
import argparse,json
import cadquery as cq
from serial_ops import cut
from raw_mesh_audit_vector import audit
from hardware_parity import vol
def main():
 a=argparse.ArgumentParser();a.add_argument('--warm',type=Path,required=True);a.add_argument('--cold',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a=a.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 raw={};rep={}
 for name in ('battery-door','bottom-cover','case'):
  cold=a.cold/(name+'.step');warm=(a.warm/'native-flat-pilot-tip/case-native-flat-pilot-tip.step' if name=='case' else a.warm/(name+'.step'))
  r=audit(a.cold/(name+'-RAW-REVIEW.stl'));raw[name]=r;print('raw',name,r,flush=True);assert r['topology_pass']
  (a.out/'independent-raw.json').write_text(json.dumps(raw,indent=2))
  x=cq.importers.importStep(str(cold)).val();y=cq.importers.importStep(str(warm)).val();assert x.isValid() and y.isValid() and len(x.Solids())==len(y.Solids())==1
  r=dict(cold_adaptive_mm3=vol(x),warm_adaptive_mm3=vol(y));print('volume',name,r,flush=True)
  d=cut(x,y);r.update(cold_minus_warm_valid=d.isValid(),cold_minus_warm_mm3=vol(d));print('directed',name,r,flush=True);del d
  d=cut(y,x);r.update(warm_minus_cold_valid=d.isValid(),warm_minus_cold_mm3=vol(d));del d
  rep[name]=r;(a.out/'whole-native-equivalence.json').write_text(json.dumps(rep,indent=2)); print('complete',name,r,flush=True)
  del x,y
 assert all(r['cold_minus_warm_valid'] and r['warm_minus_cold_valid'] and max(abs(r['cold_minus_warm_mm3']),abs(r['warm_minus_cold_mm3']))<1e-5 for r in rep.values())
if __name__=='__main__':main()
