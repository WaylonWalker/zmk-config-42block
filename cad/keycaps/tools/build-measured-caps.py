#!/usr/bin/env python3
"""Experimental reference-measured caps. Never overwrite the accepted baseline."""
from __future__ import annotations
import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path
from cap_parameters import load, validate
from build_smooth_caps import common_source

ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = ROOT / "cad/keycaps/reports/cap-reference-features.json"
DEFAULT_OUT = ROOT / "cad/generated/experiments/measured-caps"

def section(z, h, r):
    return dict(z_mm=z, half_width_mm=h, corner_radius_mm=r)

def parameters(kind, evidence):
    p = load()
    rows = evidence[kind]
    # The standard has a rounded underside lip. A finite 0.02 mm ring
    # at the tangent plane is a numerical approximation, not a fit claim.
    if kind == "standard":
        outer = [section(-2, 7.965, 3.083)]
        inner = [section(-2.2, 7.945, 3.063), section(-2, 7.945, 3.063)]
    else:
        outer = [section(-2, 9, 4)]
        inner = [section(-2.2, 7, 2), section(-2, 7, 2)]
    outer.extend(section(z, min(h,9), r) for z,h,r,_,_ in rows if z <= 4.79)
    # Use the standard upper blank for both kinds; the saddle cuts are
    # applied later. The final rounded rim still needs a true surface fit.
    outer.extend(section(z,h,r) for z,h,r,_,_ in evidence["standard"]
                 if 4.79 < z <= 5.5)
    outer.append(section(5.6215, 6.65, 4.6))
    inner.extend(section(z,min(h,7) if kind == "saddle" else h,r)
                 for z,_,_,h,r in rows if h is not None)
    # Extrapolated cavity taper above the last unambiguous closed section.
    inner.append(section(3.6215, 5.82, 3.70))
    p["outer_sections"], p["inner_sections"] = outer, inner
    p["stem"].update(boss_z_mm=-1.5, boss_height_mm=5.1,
                     socket_cut_bottom_mm=-1.51, socket_cut_top_mm=3.6)
    return validate(p)

def boss_source():
    # Measured quarter-circle fillets from original toroidal faces.
    levels = []
    for i in range(9):
        a = math.pi/2 * i/8
        levels.append((-1.3 - .2*math.cos(a), 2.5 + .2*math.sin(a)))
    for i in range(9):
        a = math.pi/2 * i/8
        levels.append((2.00808 + math.sin(a), 3.7 - math.cos(a)))
    levels.append((3.6,3.7))
    def contour(r):
        return "[" + ",".join(f"({r*math.cos(2*math.pi*j/128):.6f},{r*math.sin(2*math.pi*j/128):.6f})" for j in range(128)) + "]"
    return "_stem_boss = loft([" + ",".join(f"({z:.6f},{contour(r)})" for z,r in levels) + "],segs=128)"

def candidate(kind, evidence):
    lines = common_source(kind, parameters(kind,evidence)).splitlines()
    replaced = set()
    for i,line in enumerate(lines):
        if line.startswith("_stem_boss = "):
            lines[i] = boss_source()
            replaced.add("boss")
        elif line.startswith("_stem_cross = "):
            # The cavity ends on the same R32 sphere as the inner roof.
            lines[i] += " | cut(_inner_spherical_tool)"
            replaced.add("cross")
    if replaced != {"boss","cross"}:
        raise RuntimeError("baseline generator changed: expected stem operations")
    return "# EXPERIMENTAL: reference-measured candidate; not accepted for printing.\n" + "\n".join(lines) + "\n"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,default=DEFAULT_OUT)
    parser.add_argument("--evaluate",action="store_true",help="strictly evaluate and retain successful candidate exports")
    args=parser.parse_args()
    out=args.output_dir.resolve()
    if out == (ROOT / "cad/keycaps/native").resolve():
        parser.error("refusing to overwrite baseline native sources")
    out.mkdir(parents=True,exist_ok=True)
    evidence=json.loads(EVIDENCE.read_text())
    binary=shutil.which("sculta") if args.evaluate else None
    if args.evaluate and not binary:
        parser.error("Sculta must be installed for --evaluate")
    if binary:
        version=subprocess.run([binary,"--version"],capture_output=True,text=True,check=True).stdout.strip()
        if not version.startswith("sculta "+(ROOT/"cad/SCULTA_VERSION").read_text().strip()):
            parser.error("wrong Sculta version: "+version)
    report={"status":"EXPERIMENTAL_NOT_ACCEPTED","reference":str(EVIDENCE.relative_to(ROOT)),
            "limitations":["Rounded-square perimeter fits, not exact curves","Standard bottom tangent rim approximated with 0.02 mm ring","Upper rim and cavity taper approximate","MX entry fillet not reconstructed","No reference surface or physical fit acceptance"],"caps":{}}
    for kind in ("standard","saddle"):
        src=out/f"{kind}-measured.sculta"
        src.write_text(candidate(kind,evidence))
        (out/f"{kind}-parameters.json").write_text(json.dumps(parameters(kind,evidence),indent=2)+"\n")
        row={"strict_status":"NOT_RUN","accuracy":"NOT_AUDITED","physical_fit":"NOT_TESTED"}
        if binary:
            stl=out/f"{kind}-measured.stl"
            png=out/f"{kind}-measured-2048.png"
            stl.unlink(missing_ok=True)
            png.unlink(missing_ok=True)
            result=subprocess.run([binary,"eval","--strict","--unit","mm","--json",
                                   "--out",str(stl),"--render",str(png),"--view","iso","--size","2048",str(src)],
                                  capture_output=True,text=True)
            (out/f"{kind}-strict.log").write_text(result.stdout+"\n"+result.stderr)
            try:
                payload=json.loads(result.stdout)
            except json.JSONDecodeError:
                payload={}
            passed=result.returncode==0 and payload.get("ok") is True and not payload.get("boolean_approximate") and stl.is_file() and png.is_file()
            row["strict_status"]="PASS" if passed else "REJECTED"
            row["exit_code"]=result.returncode
            if not passed:
                stl.unlink(missing_ok=True)
                png.unlink(missing_ok=True)
            else:
                row["outputs"]=[stl.name,png.name]
        report["caps"][kind]=row
        print(kind+": "+row["strict_status"])
    (out/"candidate-report.json").write_text(json.dumps(report,indent=2)+"\n")
    # Strict rejections are experimental results, never promoted to baseline.
    return 0

if __name__=="__main__":
    raise SystemExit(main())
