from center_propagation import *
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
old=load(O/'center-all-crossovers.step');new=load(O/'center-native-equivalent-rim-review.step')
def vol(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,g,1e-8);return g.Mass()
report=dict(status='native source-equivalent reparameterization; actual original benchmark retained',old_adaptive_volume_mm3=vol(old),new_adaptive_volume_mm3=vol(new));print(report,flush=True)
# Compare true old/new shaped solid, not volume only. Coincident mixed surfaces
# may cause OCC invalid residual; keep explicit status and independent local exact proof.
a=cut(old,new);b=cut(new,old);report.update(old_minus_new_mm3=vol(a),new_minus_old_mm3=vol(b),both_differences_valid=a.isValid() and b.isValid());print(report,flush=True)
(O/'final-native-equivalence.json').write_text(json.dumps(report,indent=2))
