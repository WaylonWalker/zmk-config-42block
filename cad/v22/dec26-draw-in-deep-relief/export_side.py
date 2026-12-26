"""Rebuild the optional 1.2 mm longer straight pilot side only."""
from pathlib import Path
import json
import cadquery as cq
from drawin_deep import P, parts, hardware, valid, box, ov
from raw_check import raw
from layer_screen import audit

def main():
    out = Path("out")
    out.mkdir(exist_ok=True)
    p = P()
    center_stock, side_stock = parts(p)
    access, shaft, pilot, insert, bearing, screw, driver, heater = hardware(p)
    center = center_stock.cut(access, shaft).clean()
    side = side_stock.cut(pilot).cut(box(2.05, 2.45, -8.9, -7.8, p.h-.32, p.h+.1)).clean()
    valid(side)
    checks = [insert.cut(side_stock).Volume(), bearing.cut(center_stock).Volume(), ov(screw, side), ov(screw, center), ov(driver, center), ov(heater, side), ov(center, side)]
    assert max(checks) < 1e-5, checks
    mesh = out / "25-side-draw-in-deep-relief.stl"
    side.exportStl(str(mesh), .015, .08, relative=False)
    cq.exporters.export(side, str(mesh.with_suffix(".step")))
    result = raw(mesh)
    assert result["pass"], result
    (out / "raw.json").write_text(json.dumps(result, indent=2))
    (out / "layers.json").write_text(json.dumps(audit(mesh), indent=2))
    print(result)

if __name__ == "__main__":
    main()
