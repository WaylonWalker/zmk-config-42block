"""Actual native fixture TMK-9090 R01 reserved by catalog; not product release."""
import argparse,json
from pathlib import Path
import cadquery as cq
from part_label import LabelSpec,Guard,IDENTITY,apply_label,export_verified,flat_outline
V=cq.Vector
def native_coupon():
    # Top face label zone central, native screw witness holes and wire groove
    # reserved to side. Purpose: prove safe label protocol in real CAD.
    body=cq.Solid.makeBox(84,28,4,V(-42,-14,0))
    hole_a=cq.Solid.makeCylinder(2,4,V(-37,0,0));hole_b=cq.Solid.makeCylinder(2,4,V(37,0,0))
    wire=cq.Solid.makeBox(40,3,1,V(-20,-14,3))
    original=body.cut(hole_a,hole_b,wire).clean()
    top=max([f for f in original.Faces() if f.geomType()=='PLANE' and f.normalAt().z>.999],key=lambda f:f.Area())
    # Safe native label prism includes the intended engraving and cutter
    # overshoot, with ≥1mm geometric land at edge.
    safe=cq.Solid.makeBox(64,19,1.2,V(-32,-9.5,3.4))
    guards={
        'marker':Guard(not_applicable_reason='Generic fixture has no mathematical switch marker.'),
        'seat':Guard(not_applicable_reason='Generic fixture has no switch clip or PCB seat.'),
        'mate':Guard(not_applicable_reason='Generic fixture has no mating case interface.'),
        'fastener':Guard(cq.Compound.makeCompound([cq.Solid.makeCylinder(4,5,V(-37,0,-.5)),cq.Solid.makeCylinder(4,5,V(37,0,-.5))])),
        'wire':Guard(cq.Solid.makeBox(44,5,4,V(-22,-14,0))),
        'route':Guard(not_applicable_reason='Generic fixture has no electrical matrix route other than explicit wire guard.')
    }
    return original,top,safe,guards
def main():
    a=argparse.ArgumentParser();a.add_argument('--font',type=Path,required=True);a.add_argument('--validator',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--spec',type=Path,default=Path(__file__).with_name('generic-label-spec.json'));u=a.parse_args()
    original,face,safe,guards=native_coupon()
    # Label has no real fit profile: generic protocol calibration fixture
    # deliberately does not invent a hardware fit clearance.
    s=LabelSpec(**json.loads(u.spec.read_text()))
    labeled,r=apply_label(original,s,face,safe,guards,u.font)
    r=export_verified(labeled,original,r,u.out,u.validator)
    print(json.dumps({k:r[k]for k in ('part_number','revision','printed_lines','status','removed_mm3','added_mm3','directed_change_difference_mm3','step_roundtrip_directed_difference_mm3')},indent=2))
if __name__=='__main__':main()
