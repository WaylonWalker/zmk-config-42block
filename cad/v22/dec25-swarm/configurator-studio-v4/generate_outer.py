"""Source-native Porta John stock and optional editable active-hand upper seat proof.
No original STEP, STL or reference geometry imported by the generator.
"""
import argparse,json,math,subprocess,sys
from pathlib import Path
from dataclasses import asdict,replace
import cadquery as cq
from case_outer import build,Outer
from seat_upper import Seat
from case_seat_proof import cut_seats
from generate import validate
from orientation_check import audit as orientation

def generate(raw,path):
    params=raw.get("outer",{})
    width=float(params.get("half_width",180))
    radius=float(params.get("wrist_revolve_radius",60))
    if not math.isfinite(width) or not math.isfinite(radius) or not 179<=width<=182 or not 58<=radius<=64:
        raise ValueError("Experimental stock controls limited to 179–182 mm half-width and 58–64 mm wrist radius")
    p=replace(Outer(),half_width=width,wrist_revolve_radius=radius)
    stock,stages=build(p);cuts=[];hand=None
    mode=raw.get("mode","outer")
    if mode=="outer-seats":
        hand,keys,tol=validate(raw)
        if raw.get("both_hands"):
            other="left" if hand=="right" else "right"
            _,more,_=validate(dict(raw,hand=other));keys=keys+more;hand="both"
        s=replace(Seat(),switch_width=14.5+tol,clip_width=14+tol,switch_radius=.75+tol/2,clip_radius=.5+tol/2)
        stock,cuts=cut_seats(stock,keys,s)
    assert stock.isValid() and len(stock.Solids())==1
    cq.exporters.export(stock,str(path/"plate.step"))
    cq.exporters.export(stock,str(path/"plate.stl"),tolerance=.03,angularTolerance=.15)
    # Audit actual raw exported mesh, never repair.
    proc=subprocess.run([sys.executable,str(Path(__file__).with_name("check_stl.py")),str(path/"plate.stl"),str(path/"mesh-check.json")],capture_output=True,text=True,timeout=180)
    if proc.returncode: raise RuntimeError("Raw STL audit failed: "+proc.stderr[-1000:])
    mesh=json.loads((path/"mesh-check.json").read_text())
    fields=("zero_area_triangles","duplicate_triangles","boundary_edges","nonmanifold_edges","inconsistent_winding_edges","directed_strict_intersections")
    passed=all(mesh.get(f)==0 for f in fields) and mesh["components"]==1
    # Invalid audit never blocks inspection of CAD, but is explicitly called out.
    scope=("UNCUT Porta John outer stock: no switch openings, seam, controller, wiring, cover or print certification."
        if mode=="outer" else "Upper seat integration proof at the current selected layout; no lower socket, seam, controller, wire routing, or full case certification.")
    if not passed: scope+=" RAW MESH AUDIT FAILED; inspection only."
    report={"status":"VALID_NATIVE_PORTA_STOCK" if mode=="outer" else "NATIVE_UPPER_SEATS_INTEGRATION_PROOF",
            "valid":stock.isValid(),"solids":len(stock.Solids()),"keys":len(cuts),"scope":scope,"volume_mm3":stock.Volume(),
            "outer_parameters":asdict(p),"outer_features":stages,"cuts":cuts,"hand":hand,"mesh_audit_passed":passed,"mesh":mesh,"mode":mode,"print_orientation":orientation(path/"plate.stl")}
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");args=a.parse_args()
    generate(json.loads(Path(args.input).read_text()),Path(args.out))
