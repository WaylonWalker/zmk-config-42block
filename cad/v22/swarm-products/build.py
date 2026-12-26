"""Build independently audited Macro9 geometry from tracked CAD source."""
import argparse
from contextlib import chdir
from importlib import import_module
from importlib.metadata import version
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

TARGETS = {
    "macro9-usb": "macro9_usb",
    "macro9-wireless-modular": "macro9_wireless_modular",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=TARGETS)
    parser.add_argument("--output", type=Path, required=True, help="new directory for the proof artifacts")
    args = parser.parse_args()
    output = args.output.resolve()
    try:
        output.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error(f"output already exists: {output}")

    from macro9_common import write_audit

    # Some tracked source modules create relative scratch directories on
    # import. Confine those and all same-run STEP exchanges to this directory.
    with TemporaryDirectory(prefix=f"{args.target}-") as temp, chdir(temp):
        report = import_module(TARGETS[args.target]).build(output, Path(temp))

    write_audit(output, {
        "target": args.target,
        "source_only": True,
        "status": "passed",
        "python": sys.version.split()[0],
        "cadquery": version("cadquery"),
        "cadquery_ocp": version("cadquery-ocp"),
        "step_pose": "assembly-world",
        "raw_stl_pose": "same XY and orientation as STEP, minimum Z normalized to 0",
        "world_raw_stl_pose": "assembly-world, same pose as the part STEP",
        "raw_stl_tessellation": {"linear_deflection": 0.025, "angular_deflection_rad": 0.1, "relative": True},
        **report,
    })
    print(f"Passed {args.target}: {output / 'audit.json'}", flush=True)


if __name__ == "__main__":
    main()
