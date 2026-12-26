"""Use the actual native macropad module to regenerate the dedicated example mesh."""
from pathlib import Path
import argparse,json
import cadquery as cq
from macropad import Pad,export
def generate(raw,path):
    export(Pad(rows=2,columns=3,seat_allowance=float(raw.get("seat_tolerance",0))),path)
    detailed=json.loads((path/"validation.json").read_text())
    # Assembled mesh only for CAD preview and studio, print parts retained separately.
    assembly=cq.importers.importStep(str(path/"assembly.step"))
    cq.exporters.export(assembly,str(path/"plate.stl"),tolerance=.03,angularTolerance=.1)
    (path/"plate.step").write_bytes((path/"assembly.step").read_bytes())
    report={"status":"VALID_NATIVE_MACROPAD_EXAMPLE","valid":detailed["case"]["valid"] and detailed["cover"]["valid"],"solids":2,"keys":6,
        "volume_mm3":detailed["case"]["volume_mm3"]+detailed["cover"]["volume_mm3"],
        "scope":"Actual assembled 2×3 handwired sample, with dedicated printable case and cover files; physical MX and screw fit still untested. This example is generated from its own fixed grid, not from the editable layout.",
        "details":detailed,"example":True}
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");args=a.parse_args()
    generate(json.loads(Path(args.input).read_text()),Path(args.out))
