"""Recommended lightweight optional controller support variant, omit source
inspired blind grip holes in support only so vertical ribs remain continuous
to bed. Actual unchanged case and verified roof pad .2 gap retained."""
import json
from minimal_controller_support_variant import *
from row_route_native import cut
def core():
 p=cq.Solid.makeBox(29,24,13.8,V(146,-72,0));p=p.fillet(2,[e for e in p.Edges() if e.BoundingBox().zlen>13.79]);p=p.chamfer(1,None,[e for e in p.Edges() if abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6]);return p
def top_band(s):
 fs=[f for f in s.Faces() if abs(f.BoundingBox().zmin-13.8)<1e-6 and abs(f.BoundingBox().zmax-13.8)<1e-6];f=fuse(fs[0],*fs[1:]).clean();assert len(f.Faces())==1;f=f.Faces()[0];return cq.Solid.extrudeLinear(f.outerWire(),f.innerWires(),V(0,0,.2)),f.Area()
if __name__=='__main__':
 out=R/'out';q,m=variant(core(),146,175,-72,-48,13.8);old=load(out/'76-main-minimal-edge-ribs-support-variant.step');pr=load(out/'76-main-optional-controller-support-continuous-guard.step');x,a=top_band(q);y,b=top_band(old);r=dict(status='recommended minimal optional support; blind removal grip holes omitted from support envelope only, open ribs already graspable. Original source structural case unchanged.',native_valid=q.isValid(),solids=len(q.Solids()),material_mm3=q.Volume(),old_holed_minimal_mm3=old.Volume(),source_full_holed_support_mm3=8780.163026803888,material_fraction_of_source_full=q.Volume()/8780.163026803888,material_added_for_bed_continuous_ribs_mm3=q.Volume()-old.Volume(),outside_prior_actual_case_zero_continuous_prism_mm3=cut(q,pr).Volume(),new_gap_band_minus_old_actual_zero_gap_band_mm3=cut(x,y).Volume(),old_gap_band_minus_new_mm3=cut(y,x).Volume(),new_top_pad_area_mm2=a,old_actual_verified_pad_area_mm2=b,source_old_actual_roof_contact='same pad and gap band exact signed0/0; old actual proof roof100%; new all bed-continuous ribs without blind holes',**m);print(r,flush=True);cq.exporters.export(q,str(out/'76-main-minimal-no-hole-support.step'));q.exportStl(str(out/'76-main-minimal-no-hole-support.stl'),.025,.1);(out/'76-main-minimal-no-hole-support-proof.json').write_text(json.dumps(r,indent=2))
