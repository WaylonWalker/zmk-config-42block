#!/usr/bin/env python3
"""Create a stable Markata-ready index of downloadable CAD review artifacts."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED = ROOT / "cad/generated"
INDEX = GENERATED / "artifact-index.json"
SUPPORTED = {".png": "image", ".webp": "image", ".glb": "glb", ".stl": "stl", ".json": "json", ".md": "markdown"}


def describe(path: Path) -> tuple[str, str, str, str]:
    rel = path.relative_to(GENERATED).as_posix()
    stem = path.stem
    size = "component"
    view = "component"
    title = stem.replace("-", " ").replace("_", " ").title()
    description = f"Generated Porta John CAD review artifact at `{rel}`."

    if rel.startswith("thumbnails/") or stem.startswith("thumb-"):
        size = "thumb"
    else:
        match = re.search(r"(?:^|-)(2048|4096)$", stem)
        if match:
            size = match.group(1)
    if "underside" in stem:
        view = "exploded-underside" if "exploded" in stem else "underside"
    elif "exploded" in stem:
        view = "exploded"
    elif "assembly" in stem:
        view = "assembly"
    elif "caps-only" in stem or "cap-family" in stem:
        view = "caps-only"
    elif "top" in stem:
        view = "top"
    elif "iso" in stem:
        view = "iso"

    if "partial" in stem or "development-review-manifest" in stem:
        description = "Partial native review scene; this is not a complete or fit-validated keyboard assembly."
    elif "caps-only" in stem and path.suffix == ".glb":
        description = "Strict GLB with the 42 firmware-matched cap placements: 36 standard and 6 saddle. Z datum remains provisional."
    elif stem == "caps-only-layout-42" and path.suffix == ".stl":
        description = "Strict STL layout with all 42 firmware-matched cap placements: 36 standard and 6 saddle. Z datum remains provisional."
    elif stem == "caps-only" and path.suffix == ".stl":
        description = "Strict STL family sample with one standard and one saddle cap arranged side by side; not the 42-position layout."
    elif "cap-layout-audit" in stem:
        description = "Firmware-to-cap mapping audit: placement count, duplicate/orphan positions, profile assignments, and emitted instance count."
    elif stem in {"standard-cap", "saddle-cap", "mx-cap-non-print", "mx-cap-saddle-non-print"}:
        description = "Native cap component export. See the strict validation and STEP surface comparison reports for current acceptance status."
    elif "reference" in rel or "comparison" in stem:
        description = "Reference comparison report. STEP inputs are local and are not included in this artifact."
    elif "validation" in stem or "strict" in stem:
        description = "Strict Sculta geometry validation report. Physical fit is tracked separately."
    return title, size, view, description


def main() -> int:
    entries = []
    for path in sorted(GENERATED.rglob("*")):
        if not path.is_file() or path == INDEX or path.suffix.lower() not in SUPPORTED:
            continue
        # Keep the docs bundle focused on stable review deliverables.
        rel = path.relative_to(GENERATED).as_posix()
        if not (rel.startswith(("thumbnails/", "highres/", "glb/", "stl/", "reports/")) or rel in {"layout-integrity-audit.json"}):
            continue
        title, size, view, description = describe(path)
        entries.append({
            "title": title,
            "type": SUPPORTED[path.suffix.lower()],
            "size_variant": size,
            "view": view,
            "path": f"cad/generated/{rel}",
            "description": description,
        })
    entries.append({
        "title": "CAD Artifact Index",
        "type": "json",
        "size_variant": "manifest",
        "view": "index",
        "path": "cad/generated/artifact-index.json",
        "description": "Stable index of generated images, GLBs, STLs, and review reports.",
    })
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(json.dumps({
        "schema_version": 1,
        "project": "Porta John / Sculta CAD",
        "status": "PARTIAL_REVIEW_ONLY",
        "native_full_keyboard": False,
        "reference_geometry_included": False,
        "generated_binaries_committed_to_git": False,
        "entries": entries,
    }, indent=2) + "\n")
    print(f"Indexed {len(entries) - 1} review artifacts: {INDEX.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
