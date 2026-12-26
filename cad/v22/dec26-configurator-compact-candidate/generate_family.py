"""Actual native preset stock / three-piece split proof. Variant key counts
are planned source layouts only: no repeated switch, hardware or routing claim.
"""
import argparse,json,math,subprocess,sys
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from family import PRESETS,SPLIT_PRESETS,family_spec,build_stock,build_seam,build_assembly_stock,Electronics
from seam_native import Seam
from orientation_check import audit as orientation
FIELDS=("zero_area_triangles","duplicate_triangles","boundary_edges","nonmanifold_edges","inconsistent_winding_edges","directed_strict_intersections")
def validate(raw):
    name=raw.get("family","original42");stage=raw.get("family_stage","seam")
    if stage=="independent" and name in ("wide36","narrow36"):name="split36"
    if name not in (SPLIT_PRESETS if stage=="independent" else PRESETS):raise ValueError("Unknown family for the selected assembly mode")
    if stage not in ("stock","seam","independent"):raise ValueError("Only native uncut stock, joined seam stock and true independent closed stock are available in family mode")
    base=(SPLIT_PRESETS if stage=="independent" else PRESETS)[name]
    offset=0. if stage=="independent" else float(raw.get("outward_offset_mm",base.outward_offset_mm))
    if not math.isfinite(offset) or (name=="wide36" and offset not in (6,9.5,12)) or (name!="wide36" and offset!=0):raise ValueError("Wide36 outward offset must be one of source-proven 6, 9.5 or 12mm per hand; other families preserve original offset")
    return name,stage,replace(base,outward_offset_mm=offset)
def audit_part(label,part,path):
    assert part.isValid() and len(part.Solids())==1 and part.Volume()>0
    sp=path/(label+"-stock.step");stl=path/(label+"-stock.stl")
    cq.exporters.export(part,str(sp));cq.exporters.export(part,str(stl),tolerance=.03,angularTolerance=.15)
    reload=cq.importers.importStep(str(sp)).solids().vals();assert len(reload)==1 and reload[0].isValid()
    meshfile=path/(label+"-mesh.json")
    proc=subprocess.run([sys.executable,str(Path(__file__).with_name("check_stl.py")),str(stl),str(meshfile)],capture_output=True,text=True,timeout=180)
    if proc.returncode:raise RuntimeError("Raw mesh audit failed: "+proc.stderr[-1000:])
    mesh=json.loads(meshfile.read_text());passed=all(mesh.get(f)==0 for f in FIELDS) and mesh["components"]==1
    return {"label":label,"valid":True,"step_reload_valid":True,"volume_mm3":part.Volume(),"mesh_audit_passed":passed,"mesh":mesh,"print_orientation":orientation(stl)}
def generate(raw,path):
    name,stage,family=validate(raw);spec=family_spec(family,electronics=Electronics(mode="split" if stage=="independent" else "joined"));stock,features=(None,None) if stage=="independent" else build_stock(family)
    if stock is not None:assert stock.isValid() and len(stock.Solids())==1
    if stage=="independent":
        generated,meta=build_assembly_stock(family,electronics=Electronics(mode="split"))
        labels=("left","right");parts=[generated[label] for label in labels]
        assert len(parts)==2 and all(p.isValid() and len(p.Solids())==1 for p in parts)
        split=cq.Compound.makeCompound(parts);assert split.isValid()
    elif stage=="seam":
        # Nominal proven source gap .10 only; no untested variant gap adjustments.
        t=build_seam(family,sp=Seam(gap=.1));split=stock.cut(t,t.mirror('YZ')).clean()
        parts=sorted(split.Solids(),key=lambda s:s.Center().x);assert split.isValid() and len(parts)==3 and all(s.isValid() for s in parts)
        labels=("left","center","right")
    else:
        parts=[stock];split=stock;labels=("whole",)
    reports=[audit_part(label,part,path) for label,part in zip(labels,parts)]
    assembly=cq.Compound.makeCompound(parts) if stage in ("seam","independent") else stock
    cq.exporters.export(assembly,str(path/"plate.step"));cq.exporters.export(assembly,str(path/"plate.stl"),tolerance=.03,angularTolerance=.15)
    passed=all(r["mesh_audit_passed"] for r in reports)
    report={"status":{"seam":"NATIVE_FAMILY_SPLIT_STOCK","stock":"NATIVE_FAMILY_STOCK","independent":"NATIVE_FAMILY_INDEPENDENT_CLOSED_STOCK"}[stage],
      "mode":{"seam":"family-seam","stock":"family-stock","independent":"family-independent"}[stage],"family":name,"family_stage":stage,"valid":True,"solids":len(parts),"keys":0,
      "planned_key_count":spec["key_count"],"volume_mm3":sum(s.Volume() for s in parts),"parts":reports,"mesh_audit_passed":passed,
      "outward_offset_mm":family.outward_offset_mm,"shoulder_posture_note":spec["shoulder_posture_note"],"stock_width_mm":spec["stock_width_mm"],"stock_depth_mm":spec["stock_depth_mm"],"layout_parameters":spec["layout_parameters"],
      "stock_parameters":spec["stock_parameters"],"native_stock_features":features,"source_layout":spec["keys"],
      "scope":f"Actual source-native {name} {stage} stock, {spec['key_count']} planned source positions. UNCUT stock, no rounded cap wells, individual switch cuts, full lower negatives, wiring, M4 hardware, controller, covers or physical/support-free certification."}
    if stage=="independent":report.update(assembly_mode="split",native_stock_features=meta['native_closed_inside_edge']['stages'],half_width_mm=spec['split_contract']['half_width_mm'],nominal_coordinate_span_mm=spec['stock_width_mm'],closed_stock_meta=meta,split_contract=spec["split_contract"],scope=f"Actual TWO native closed standalone stock halves for {name}, {spec['key_count']} planned source positions. Source-generated new inside edges/walls, not center deletion. Finger yaw normalized to 0° by a rigid inverse transform preserving all relative thumb angles and distances; 8mm conservative margin from complete native cutter envelope; new shaped inside contour and native R8 finger-region corners. Desk arrangement is adjustable; stock coordinate spacing is not a physical constraint. Uncut stock; no switch holes, controller, USB connectors, M4, wiring, electronics or physical/support-free certificate.")
    if stage=="seam":report.update(seam_gap_mm=.1,removed_gap_mm3=stock.Volume()-split.Volume(),variant_seam_rule=spec["variant_seam_rule"])
    if stage!="independent" and name=="wide36" and abs(family.outward_offset_mm-9.5)>1e-8:report["scope"]+=" Edited discrete shoulder offset: independently source-proven stock/seam/well and representative cut only; current build validates native stock/seam, not full variant switch cut or fit."
    if not passed:report["scope"]+=" RAW STL AUDIT FAILED; inspection only."
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");a=a.parse_args()
    generate(json.loads(Path(a.input).read_text()),Path(a.out))
