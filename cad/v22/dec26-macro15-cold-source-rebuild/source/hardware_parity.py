"""Audit fresh authored tools against same-source native predecessor checkpoints.
No original owner geometry. Cache speedups are not input to cold generation."""
from narrow_merged import *
import argparse,os
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
def vol(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,g,1e-8);return float(g.Mass())
def main():
 a=argparse.ArgumentParser();a.add_argument('--native-checkpoint-dir',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a=a.parse_args()
 target=a.output.resolve();d=a.native_checkpoint_dir.resolve();fresh=native_hardware()
 here=Path.cwd();os.chdir(d)
 try: warm=native_hardware(use_checkpoint=True)
 finally: os.chdir(here)
 assert list(fresh)==list(warm)
 result={}
 for name,x in fresh.items():
  y=warm[name];assert x.isValid() and y.isValid()
  x0,y0=vol(x),vol(y);old_new=cut(y,x);new_old=cut(x,y)
  r=dict(cold_volume_mm3=x0,warm_volume_mm3=y0,cold_minus_warm_mm3=vol(new_old),warm_minus_cold_mm3=vol(old_new),cold_bounds_mm=bbox(x),warm_bounds_mm=bbox(y),valid_differences=old_new.isValid() and new_old.isValid())
  result[name]=r;print(name,r,flush=True)
 target.parent.mkdir(exist_ok=True,parents=True);target.write_text(json.dumps(result,indent=2))
 assert all(r['valid_differences'] and max(abs(r['cold_minus_warm_mm3']),abs(r['warm_minus_cold_mm3']))<1e-5 for r in result.values()),result
if __name__=='__main__':main()
