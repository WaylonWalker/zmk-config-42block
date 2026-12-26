"""Call the source-native one-piece Porta John style solid sample generator."""
import argparse,json,sys,subprocess,math
from pathlib import Path
from orientation_check import audit as orientation
ROOT=Path(__file__).resolve().parent
def generate(raw,path):
    tol=float(raw.get("seat_tolerance",0))
    if not math.isfinite(tol) or not 0<=tol<=.3:
        raise ValueError("Solid full-negative prototype tolerance limited to 0–0.30 mm.")
    args=[sys.executable,str(ROOT/"solid_src"/"solid_macropad.py"),"--out",str(path),"--columns","3","--rows","1","--allowance",str(tol)]
    proc=subprocess.run(args,capture_output=True,text=True,timeout=240)
    (path/"solid-generator.log").write_text(proc.stdout+"\n"+proc.stderr)
    if proc.returncode:raise RuntimeError("Native solid sample generation failed: "+(proc.stdout+"\n"+proc.stderr)[-1500:])
    detailed=json.loads((path/"validation.json").read_text())
    assert detailed["valid"] and detailed["solids"]==1 and detailed["mesh"]["topology_pass"]
    (path/"plate.step").write_bytes((path/"case.step").read_bytes())
    (path/"plate.stl").write_bytes((path/"case-PRINT.stl").read_bytes())
    screen_proc=subprocess.run([sys.executable,str(ROOT/"solid_src"/"support_screen.py"),str(path/"plate.stl"),str(path/"support-screen.json")],capture_output=True,text=True,timeout=180)
    screen=json.loads((path/"support-screen.json").read_text()) if screen_proc.returncode==0 else {"status":"SCREEN FAILED","error":screen_proc.stderr[-1000:]}
    report={"status":"NATIVE_FULL_NEGATIVE_CUT_IN_SOLID_STOCK","mode":"solid","valid":True,"solids":1,
        "keys":len(detailed["keys"]),"volume_mm3":detailed["final_volume_mm3"],
        "scope":"Real one-piece 23mm solid stock, repeated native v2 full switch negative and underside wiring raceway. Lower geometry is provisional; no physical fit or support-free certification. Fixed 1×3 sample grid, not editable layout.",
        "details":detailed,"print_orientation":orientation(path/"plate.stl"),"bridge_screen":screen}
    (path/"result.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("out");args=a.parse_args()
    generate(json.loads(Path(args.input).read_text()),Path(args.out))
