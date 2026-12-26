"""Generate genuine rounded native cap-stage proof on the exact source seam stock.
All operative geometry is native source; no STEP/STL inputs. Original nominal
layout only because source Sketch3 overflow reconstruction is constrained to it.
"""
import argparse,json,math,subprocess,sys
from pathlib import Path
from dataclasses import replace,asdict
import cadquery as cq
from case_outer import Outer,build as build_stock
from seam_native import Seam,tool as seam_tool
from layout_exact import build as exact_layout
from seat_upper import Seat
from case_seat_proof import cut_seats
from cap_well_round import Well,tool as rounded_tool
from orientation_check import audit as orientation

def validate(raw):
    vals=dict(gap=float(raw.get("seam_gap",.1)),vertical_radius=float(raw.get("vertical_radius",4)),thumb_radius=float(raw.get("thumb_radius",80)))
    if not all(math.isfinite(v) for v in vals.values()):raise ValueError("Nonfinite native parameters")
    if not .1<=vals["gap"]<=.4 or not 3.9<=vals["vertical_radius"]<=4 or not 78<=vals["thumb_radius"]<=80:
        raise ValueError("Experimental ranges: seam 0.10–0.40mm, vertical R3.9–4.0, shallow thumb R78–80")
    hand=raw.get("hand","right")
    if hand not in ("left","right"):raise ValueError("Invalid hand")
    both=raw.get("both_hands",False)
    if not isinstance(both,bool):raise ValueError("both_hands must be boolean")
    return vals,hand,both

def audit_part(label,part,path,*,stem=None):
    assert part.isValid() and len(part.Solids())==1
    stem=stem if stem is not None else label+"-stock"
    sp=path/(stem+".step");stl=path/(stem+".stl")
    cq.exporters.export(part,str(sp));cq.exporters.export(part,str(stl),tolerance=.03,angularTolerance=.15)
    rr=cq.importers.importStep(str(sp)).solids().vals();assert len(rr)==1 and rr[0].isValid()
    meshfile=path/(label+"-mesh.json")
    proc=subprocess.run([sys.executable,str(Path(__file__).with_name("check_stl.py")),str(stl),str(meshfile)],capture_output=True,text=True,timeout=180)
    if proc.returncode:raise RuntimeError("Mesh audit failed: "+proc.stderr[-1200:])
    mesh=json.loads(meshfile.read_text())
    fields=("zero_area_triangles","duplicate_triangles","boundary_edges","nonmanifold_edges","inconsistent_winding_edges","directed_strict_intersections")
    passed=all(mesh.get(f)==0 for f in fields) and mesh["components"]==1
    return {"label":label,"valid":True,"step_reload_valid":True,"volume_mm3":part.Volume(),"mesh":mesh,"mesh_audit_passed":passed,"print_orientation":orientation(stl)}

def generate(raw,path):
    vals,hand,both=validate(raw)
    # Fixed original nominal outer stock/layout. The rounded profile's source
    # constraints are intentionally not used for arbitrary manual layouts.
    stock,features=build_stock(Outer());t=seam_tool(Seam(gap=vals["gap"]))
    split=stock.cut(t,t.mirror("YZ")).clean()
    parts=dict(zip(("left","center","right"),sorted(split.Solids(),key=lambda s:s.Center().x)))
    assert split.isValid() and len(parts)==3 and all(s.isValid() for s in parts.values())
    p=Well(vertical_fillet=vals["vertical_radius"],shallow_thumb_fillet=vals["thumb_radius"]);cap,profile=rounded_tool(p)
    lower_box=cq.Solid.makeBox(400,250,p.floor+1,cq.Vector(-200,-125,-1))
    upper_box=cq.Solid.makeBox(400,250,30-p.floor,cq.Vector(-200,-125,p.floor))
    guard=cq.Solid.makeBox(400,250,p.floor+.9,cq.Vector(-200,-125,-1))
    right=exact_layout()
    converted={"right":right,"left":[dict(k,x=-k["x"],rotation=-k["rotation"]) for k in right]}
    built={};reports=[];cuts_by_hand={}
    labels=["left","center","right"] if both else [hand]
    for label in labels:
        s=parts[label]
        if label=="center":part=s
        else:
            # Intersect stock with the lower stage first, then cut actual seat
            # and clip/housing tools through exactly that region. Cap clearance
            # is constructed independently as an authentic rounded profile.
            # Doing small lower-stage solids avoids the earlier timeout from
            # repeatedly cutting the overlapping 20mm cap envelope in full stock.
            lower_stock=s.intersect(lower_box).clean()
            assert lower_stock.isValid() and len(lower_stock.Solids())==1
            lower,cuts=cut_seats(lower_stock,converted[label],Seat())
            top=s.intersect(upper_box).cut(cap if label=="right" else cap.mirror("YZ")).clean()
            assert top.isValid()
            part=lower.fuse(top).clean();assert part.isValid() and len(part.Solids())==1
            old=lower.intersect(guard);new=part.intersect(guard)
            added=new.cut(old).Volume();removed=old.cut(new).Volume();assert added<1e-5 and removed<1e-5,(added,removed)
            cuts_by_hand[label]={"cuts":cuts,"guard_top_z_mm":p.floor-.1,"lower_guard_added_mm3":added,"lower_guard_removed_mm3":removed}
        built[label]=part;reports.append(audit_part(label,part,path))
    assembly=cq.Compound.makeCompound(list(built.values())) if both else built[hand]
    cq.exporters.export(assembly,str(path/"plate.step"));cq.exporters.export(assembly,str(path/"plate.stl"),tolerance=.03,angularTolerance=.15)
    passed=all(r["mesh_audit_passed"] for r in reports)
    report={"status":"NATIVE_ROUNDED_SEAM_UPPER_PROOF","mode":"rounded-upper","valid":True,"solids":len(built),"keys":42 if both else 21,
            "volume_mm3":sum(v.Volume() for v in built.values()),"parts":reports,"mesh_audit_passed":passed,"seam_gap_mm":vals["gap"],
            "nominal_layout":True,"well_parameters":asdict(p),"rounded_profile":profile,"lower_seat_proofs":cuts_by_hand,
            "scope":"Actual source-native original nominal curved-seam and 21/42 upper-seat rounded cap-well proof; anti-spike and true R4/R80 tangent arc source profile. No lower socket/retainers, controller, wire paths, covers, M4 attachment features or support-free/physical-fit certification. Current manual layout edits are not applied by this constrained native original-layout route. Center remains uncut if both hands selected."}
    if not passed:report["scope"]+=" RAW STL AUDIT FAILED; inspection only."
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");args=a.parse_args()
    generate(json.loads(Path(args.input).read_text()),Path(args.out))
