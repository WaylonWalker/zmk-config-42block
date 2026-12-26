"""Native upper-seat flat plate proof. The lower negative and full enclosure are not provided."""
import argparse, json, math
from dataclasses import replace
from pathlib import Path
import cadquery as cq
from seat_upper import Seat
from case_seat_proof import cut_seats
DEFAULT = dict(switch_width=14.5, clip_width=14.0, housing_width=16.5, cap_width=20.0)
def validate(raw):
    if not isinstance(raw,dict): raise ValueError("Expected object")
    hand = raw.get("hand","right")
    if hand not in ("left","right"): raise ValueError("Invalid hand")
    layout = raw.get("layout",{})
    keys = layout.get(hand)
    if not isinstance(keys,list) or not 1 <= len(keys) <= 42: raise ValueError("Select 1–42 keys")
    parsed = []
    for i,k in enumerate(keys):
        row = {}
        for name,limit in [("x",400),("y",400),("z",100),("rotation",360)]:
            value = float(k.get(name,0))
            if not math.isfinite(value) or abs(value)>limit: raise ValueError(f"Key {i+1}: {name} out of range")
            row[name] = value
        mirror = k.get("mirror_x",False)
        if not isinstance(mirror,bool): raise ValueError("mirror_x must be boolean")
        row["mirror_x"] = mirror
        parsed.append(row)
    tol = float(raw.get("seat_tolerance",0))
    if not math.isfinite(tol) or not -.2 <= tol <= .4: raise ValueError("Seat tolerance must be −0.20 to +0.40mm")
    return hand,parsed,tol
def generate(raw, path):
    hand, keys, tol = validate(raw)
    z = keys[0]["z"]
    if any(abs(k["z"]-z)>1e-5 for k in keys): raise ValueError("Flat plate generation requires a common Z value. The preview and layout export support independent Z.")
    p=replace(Seat(),switch_width=14.5+tol,clip_width=14+tol,
              switch_radius=.75+tol/2,clip_radius=.5+tol/2)
    # 15 mm margin around centers covers rotated 20mm cap clearance and leaves edge material.
    xmin=min(k['x'] for k in keys)-15;xmax=max(k['x'] for k in keys)+15
    ymin=min(k['y'] for k in keys)-15;ymax=max(k['y'] for k in keys)+15
    blank=cq.Solid.makeBox(xmax-xmin,ymax-ymin,p.cap_bottom-p.switch_bottom,cq.Vector(xmin,ymin,p.switch_bottom+z))
    result, cuts=cut_seats(blank,keys,p)
    # Every cut should independently remove the same amount from the uninterrupted flat blank.
    # Overlap check prevents misleading multiple incomplete seats.
    expected=cuts[0]["removed_mm3"]
    if any(abs(c["removed_mm3"]-expected)>max(.01,expected*.0001) for c in cuts):
        raise ValueError("Seat cuts overlap or reach a plate boundary. Increase key separation.")
    for ext in ("step","stl"):
        cq.exporters.export(result,str(path / ("plate."+ext)),tolerance=.05,angularTolerance=.12)
    report={"status":"VALID_NATIVE_FLAT_PLATE_PROOF","hand":hand,"keys":len(keys),"valid":result.isValid(),"solids":len(result.Solids()),"volume_mm3":result.Volume(),"cut_volume_mm3":expected,"seat_tolerance_mm":tol,"parameters":p.__dict__,"cuts":cuts,
            "scope":"Upper MX seat only; no lower socket, wire cavity, full enclosure or print certification."}
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("input");parser.add_argument("out")
    a=parser.parse_args();generate(json.loads(Path(a.input).read_text()),Path(a.out))
