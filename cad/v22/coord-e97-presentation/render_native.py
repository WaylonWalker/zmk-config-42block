#!/usr/bin/env python3
"""Fetch pinned exact-base CAD artifacts, verify them, then render their STLs."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent
RUN_ID = "52038115222"
ARTIFACT_IDS = {"left": "17946908771", "right": "17947706859", "center": "17946933296"}
ASSET_ROOT = OUT / f"recovered-run-{RUN_ID}"
BLENDER_SCRIPT = OUT / "blender_scene.py"
RENDERS = OUT / "renders"
EXPECTED_BASE = "e97e3485e274074e3a7dd338a504ae193193461f"


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    assets_ready = all((ASSET_ROOT / f"native-proof-{part}" / f"{part}.stl").is_file() for part in ARTIFACT_IDS)
    if not assets_ready:
        subprocess.run(
            ["gh", "run", "download", RUN_ID, "-R", "WaylonWalker/zmk-config-42block",
             "-n", "native-proof-left", "-n", "native-proof-right", "-n", "native-proof-center",
             "-D", str(ASSET_ROOT)],
            cwd=ROOT,
            check=True,
        )
    RENDERS.mkdir(parents=True, exist_ok=True)
    inputs = {}
    for part, artifact_id in ARTIFACT_IDS.items():
        folder = ASSET_ROOT / f"native-proof-{part}"
        metadata_path = folder / f"{part}-build-metadata.json"
        metadata = json.loads(metadata_path.read_text())
        if metadata.get("source_commit") != EXPECTED_BASE:
            raise SystemExit(f"wrong source commit in {metadata_path}")
        artifact_manifest = {item["name"]: item for item in metadata["artifacts"]}
        stl, step = folder / f"{part}.stl", folder / f"{part}.step"
        for path in (stl, step):
            item = artifact_manifest.get(path.name)
            if item is None or path.stat().st_size != item["bytes"] or sha256(path) != item["sha256"]:
                raise SystemExit(f"CI metadata/hash mismatch: {path}")
        inputs[part] = {
            "artifact_name": f"native-proof-{part}",
            "artifact_id": artifact_id,
            "build_metadata": str(metadata_path.relative_to(ROOT)),
            "source_commit": metadata["source_commit"],
            "design": metadata["design"],
            "scope": metadata["scope"],
            "status": metadata["status"],
            "limitations": metadata["limitations"],
            "step": {"name": step.name, "bytes": step.stat().st_size, "sha256": sha256(step)},
            "stl": {"name": stl.name, "bytes": stl.stat().st_size, "sha256": sha256(stl)},
        }
        image = RENDERS / f"{part}-native-cycles.png"
        subprocess.run(
            ["blender", "-b", "--factory-startup", "--python", str(BLENDER_SCRIPT), "--", str(stl), str(image), part],
            cwd=ROOT,
            check=True,
        )
    manifest = {
        "base_commit": EXPECTED_BASE,
        "ci_run_id": RUN_ID,
        "ci_artifacts": inputs,
        "renderer": "Blender Cycles",
        "outputs": {p.name: sha256(p) for p in sorted(RENDERS.glob("*.png"))},
        "scope": "Three separately rendered native full-lower source parts (left, right, center) from exact-base CI STEP/STL artifacts. They are not assembled into a composite scene.",
    }
    (OUT / "provenance.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
