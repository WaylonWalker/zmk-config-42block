from narrow_merged import *
from hardware_parity import vol
import argparse,os
a=argparse.ArgumentParser();a.add_argument('--native-checkpoint-dir',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a=a.parse_args();d=a.native_checkpoint_dir.resolve();o=a.output.resolve()
from center_tools import reset_tool
p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);S=Slack()
cold=place(reset_tool(positioned=False),L.reset_x,L.reset_y+S.reset_shift_y,90,0)
warm=cq.importers.importStep(str(d/'horizontal-slack/reset.step')).val().translate((0,S.reset_shift_y,0))
x=cut(cold,warm);y=cut(warm,cold)
r=dict(cold_minus_warm_mm3=vol(x),warm_minus_cold_mm3=vol(y),valid_differences=x.isValid() and y.isValid(),cold_bounds_mm=bbox(cold),warm_bounds_mm=bbox(warm));print(r,flush=True)
assert r['valid_differences'] and max(abs(r['cold_minus_warm_mm3']),abs(r['warm_minus_cold_mm3']))<1e-5
o.write_text(json.dumps(r,indent=2))
