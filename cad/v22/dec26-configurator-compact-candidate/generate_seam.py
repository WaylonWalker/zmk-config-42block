"""Generate native three-piece stock split via original Sketch7/8/Sweep1 source.
No original model import; no keys, covers, mounting holes, or hardware features yet.
"""
import argparse,json,math,subprocess,sys
from dataclasses import asdict,replace
from pathlib import Path
import cadquery as cq
from case_outer import Outer,build
from seam_native import Seam,tool,wire
from orientation_check import audit as orientation
def generate(raw,path):
    gap=float(raw.get("seam_gap",.1))
    if not math.isfinite(gap) or not .1<=gap<=.4:raise ValueError("Seam gap must be within experimental 0.10–0.40 mm range (.1 and .4 endpoints independently verified)")
    outer=raw.get("outer",{})
    width=float(outer.get("half_width",180));radius=float(outer.get("wrist_revolve_radius",60))
    if not math.isfinite(width) or not math.isfinite(radius) or not 179<=width<=182 or not 58<=radius<=64:raise ValueError("Stock controls outside limited experimental range")
    p=replace(Outer(),half_width=width,wrist_revolve_radius=radius)
    stock,stages=build(p)
    w,edges,joins=wire();cutter=tool(Seam(gap=gap));split=stock.cut(cutter,cutter.mirror("YZ")).clean()
    parts=sorted(split.Solids(),key=lambda s:s.Center().x)
    assert split.isValid() and len(parts)==3 and all(s.isValid() and s.Volume()>0 for s in parts),"Native split did not return three valid solids"
    fields=("zero_area_triangles","duplicate_triangles","boundary_edges","nonmanifold_edges","inconsistent_winding_edges","directed_strict_intersections")
    reports=[]
    for label,part in zip(("left","center","right"),parts):
        step=path/(label+"-stock.step");stl=path/(label+"-stock.stl")
        cq.exporters.export(part,str(step));cq.exporters.export(part,str(stl),tolerance=.03,angularTolerance=.15)
        meshfile=path/(label+"-mesh.json")
        proc=subprocess.run([sys.executable,str(Path(__file__).with_name("check_stl.py")),str(stl),str(meshfile)],capture_output=True,text=True,timeout=180)
        if proc.returncode:raise RuntimeError("Raw STL audit failed for "+label+": "+proc.stderr[-1000:])
        mesh=json.loads(meshfile.read_text());passed=all(mesh.get(f)==0 for f in fields) and mesh["components"]==1
        reloaded=cq.importers.importStep(str(step)).solids().vals();assert len(reloaded)==1 and reloaded[0].isValid()
        reports.append({"label":label,"valid":part.isValid(),"volume_mm3":part.Volume(),"step_reload_valid":True,
                        "mesh_audit_passed":passed,"mesh":mesh,"print_orientation":orientation(stl)})
    compound=cq.Compound.makeCompound(parts)
    cq.exporters.export(compound,str(path/"plate.step"))
    cq.exporters.export(compound,str(path/"plate.stl"),tolerance=.03,angularTolerance=.15)
    report={"status":"NATIVE_THREE_PIECE_UNCUT_STOCK","mode":"seam","valid":split.isValid(),"solids":3,"keys":0,"volume_mm3":sum(s.Volume() for s in parts),
            "scope":"Three source-native seam-split stock pieces, UNCUT. No keys, covers, M4 holes, controller, wiring, or physical fit/support-free certification. Combined STEP/STL are assembly inspection only; individual part outputs remain in actual assembled coordinates.",
            "seam_gap_mm":gap,"seam_path_length_mm":w.Length(),"seam_sketch_entities":len(edges),"maximum_join_gap_mm":max(joins),
            "unsplit_volume_mm3":stock.Volume(),"compound_split_volume_mm3":split.Volume(),"removed_gap_mm3":stock.Volume()-split.Volume(),
            "volume_integration_delta_sum_vs_compound_mm3":sum(s.Volume() for s in parts)-split.Volume(),
            "outer_parameters":asdict(p),"outer_features":stages,"mesh_audit_passed":all(r["mesh_audit_passed"] for r in reports),"parts":reports}
    if not report["mesh_audit_passed"]:report["scope"]+=" RAW MESH AUDIT FAILED; inspection only."
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");args=a.parse_args()
    generate(json.loads(Path(args.input).read_text()),Path(args.out))
