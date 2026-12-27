#!/usr/bin/env python3
"""Check exact-base CI provenance and rendered image bytes."""
import hashlib
import json
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "e97e3485e274074e3a7dd338a504ae193193461f"
manifest = json.loads((HERE / "provenance.json").read_text())
assert manifest["base_commit"] == BASE
subprocess.run(["git", "merge-base", "--is-ancestor", BASE, "HEAD"], cwd=ROOT, check=True)
assert manifest["ci_run_id"] == "52038115222"
assert set(manifest["ci_artifacts"]) == {"left", "right", "center"}
for part, source in manifest["ci_artifacts"].items():
    assert source["source_commit"] == BASE, part
    for fmt in ("step", "stl"):
        asset = source[fmt]
        assert len(asset["sha256"]) == 64 and asset["bytes"] > 0
for name, expected in manifest["outputs"].items():
    image = HERE / "renders" / name
    data = image.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"not a PNG: {image}"
    assert len(data) > 10_000 and hashlib.sha256(data).hexdigest() == expected, f"bad render: {image}"
assert set(manifest["outputs"]) == {
    "left-native-cycles.png", "right-native-cycles.png", "center-native-cycles.png"
}
diagram = ROOT / "docs/portajohn-e97/presentation/firmware-matrix-map.svg"
assert diagram.read_text().startswith('<svg xmlns="http://www.w3.org/2000/svg"')
assert "socket terminal" in diagram.read_text()
print("PASS: exact-base CI source attestations, source hashes, Cycles PNGs, and matrix-map SVG")
