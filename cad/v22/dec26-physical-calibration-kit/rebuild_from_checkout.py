"""Rebuild the source-native calibration plates from tracked CAD source."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
CAD = HERE.parent
STEPS = (
    "mx_production_coupon",
    "m4_plate_minimum_coupon",
    "front_lap_current_coupon",
    "support_gap_coupons",
    "compose_calibration_plates",
    "compose_calibration_native_step",
)


def stage_sources(work):
    inputs = {}

    def copy(source, destination):
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        with destination.open("rb") as staged:
            inputs[str(source.relative_to(CAD))] = hashlib.file_digest(staged, "sha256").hexdigest()

    for folder, names, destination in (
        (HERE, (f"{name}.py" for name in STEPS), work / "kit"),
        (CAD / "dec25-swarm/switch-negative-v9a", None,
         work / "negative-refinement/v9-final-checkpoint"),
        (CAD / "dec25-swarm/m4-direct-registration", None,
         work / "joint-m4/direct-seam-study"),
        (CAD / "dec26-macro15-latest-cold-source", None, work / "macro15"),
        (CAD / "dec26-macro15-latest-cold-source/hardware", None,
         work / "macro15/hardware"),
        (CAD / "dec26-macro15-clean-ledge-print-supports",
         ("native_sacrificial_supports.py",), work / "macro15"),
        (CAD / "dec26-front-vertical-source",
         ("front_vertical_lap_coupon.py",), work / "joint-m4/direct-seam-study"),
        (CAD / "dec26-common-native-m4", ("m4_shcs.py",),
         work / "joint-m4/direct-seam-study"),
    ):
        files = (folder / name for name in names) if names else sorted(folder.glob("*.py"))
        for source in files:
            copy(source, destination / source.name)
    return inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    destination = args.output.absolute()
    if destination.exists() or destination.is_symlink():
        parser.error(f"output already exists: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=".native-calibration-", dir=destination.parent) as tmp:
        work = Path(tmp)
        inputs = stage_sources(work)
        kit = work / "kit"
        for name in STEPS:
            subprocess.run([sys.executable, "-B", str(kit / f"{name}.py")], cwd=kit, check=True)
        output = kit / "output"
        (output / "source-sha256.json").write_text(json.dumps(inputs, indent=2, sort_keys=True) + "\n")
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        output.rename(destination)


if __name__ == "__main__":
    main()
