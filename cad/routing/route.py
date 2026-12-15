#!/usr/bin/env python3
import argparse,json,sys
from pathlib import Path
from routing.router import solve
from routing.export import emit, audit_sweeps
p=argparse.ArgumentParser(); p.add_argument('config',type=Path); p.add_argument('--out',type=Path,default=Path('generated')); a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
try:
    cfg=json.loads(a.config.read_text()); result=solve(cfg,a.config.parent); result["sweep_audit"]=audit_sweeps(cfg,result,a.config.parent)
except (ValueError,RuntimeError) as e:
    print('ROUTING FAILED:',e,file=sys.stderr); sys.exit(1)
(a.out/'report.json').write_text(json.dumps(result,indent=2)+'\n'); (a.out/'traces.sculta').write_text(emit(cfg,result,True)); (a.out/'coupon.sculta').write_text(emit(cfg,result))
for r in result['routes']: print(f"{r['id']}: {r['length']:.2f} mm, min nominal wall >= {r['certificate']['min_wall_lower_bound']:.3f} mm, {r['certificate']['segments']} segments, max turn {r['max_turn_deg']:.1f}°")

print(f"Miter-aware wall lower bound: {result['sweep_audit']['minimum_wall_mm']:.3f} mm")
