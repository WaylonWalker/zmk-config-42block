"""Build a selectable native engineering product and package its actual evidence."""

import argparse
from dataclasses import asdict, dataclass
import hashlib
from importlib.metadata import distributions
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
CAD = ROOT / "cad/v22"
sys.path.insert(0, str(CAD / "native-gallery-ci"))
from build_full_native_gallery import validate as validate_family
from build_variant import verify_canonical_payload
sys.path.insert(0, str(CAD / "native-proof-ci"))
from raw_audit import audit as raw_audit
from review_contract import (TARGETS, GAP_TAGS, Model, expected_geometry,
                             validate_geometry_inventory, VERIFIED_STATUS, PARTIAL_STATUS, review_code_identity)
from validation_policy import audit_model, supplemental_pass, summary as independent_summary, closure

BASELINE = "7943b6cb7523f977fca008e6e2e74c3a9dc71219"
PARTS = ("left", "right", "center")


@dataclass(frozen=True)
class Product:
    scope: str
    keys: int | None
    blockers: str
    family_script: str | None = None
    family_preset: str | None = None


PRODUCTS = {
    "joined42": Product(
        "Full native lower population and center crossover",
        42, "Right-front taper, complete mechanical assembly, wiring and physical fit.",
    ),
    "joined36-compact": Product(
        "Full native compact 289 mm lower population and center crossover",
        36, "Complete fastening, wiring, service and physical fit.",
        "dec26-compact-full-source-ci/compact_full_ci.py",
    ),
    "joined36-narrow": Product(
        "Full native narrow 322 mm lower population and center crossover",
        36, "Complete fastening, wiring, service and physical fit.",
        "dec26-joined-family-full-source-ci/joined_full_ci.py", "narrow36",
    ),
    "macro15": Product(
        "Direct-board 15-cut case, bottom cover and battery door",
        15, "Full installed wiring and print validation. Removable sled is a separate configuration.",
    ),
    "calibration": Product(
        "Native MX, M4, removable support and front-lap calibration coupons",
        None, "Insertion, retention, bridges, fastener fit and support release require physical tests.",
    ),
}


def sha256(path):
    with path.open("rb") as payload:
        return hashlib.file_digest(payload, "sha256").hexdigest()


def read_json(path):
    return json.loads(path.read_text())


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def copy_file(src, dst):
    if not src.is_file() or not src.stat().st_size or dst.exists():
        raise ValueError(f"Missing, empty or duplicate payload: {src} -> {dst}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


class Build:
    def __init__(self, target, scratch, output, revision, run_id, tracked_dirty=False):
        self.target = target
        self.spec = PRODUCTS[target]
        self.scratch = scratch
        self.output = output
        self.revision = revision
        self.run_id = run_id
        self.tracked_dirty = tracked_dirty
        self.commands = []
        self.models = {}
        self.renders = []
        self.producer_report = output / "validation" / "producer"
        self.producer_report.mkdir(parents=True)
        (output / "logs").mkdir()
        (output / "source-revision.txt").write_text(revision + "\n")

    def run(self, label, command, cwd=ROOT):
        actual = [sys.executable if item == "python" else str(item) for item in command]
        self.commands.append([str(item) for item in command])
        with (self.output / "logs" / (label + ".log")).open("w") as log:
            print(actual, file=log, flush=True)
            subprocess.run(actual, cwd=cwd, stdout=log, stderr=subprocess.STDOUT,
                           env={**os.environ, "GITHUB_SHA": self.revision}, check=True)

    def add_model(self, src, stem, target=None, components=1, folder="cad"):
        label = target or stem
        for ext in (".step", ".stl"):
            copy_file(src / (stem + ext), self.output / folder / (label + ext))
        path = self.output / folder / (label + ".stl")
        self.models[path] = components
        return path

    def joined42(self):
        merged = self.scratch / "joined42-input"
        merged.mkdir()
        for part in PARTS:
            source = self.scratch / part
            self.run(f"native-{part}", [
                "python", "cad/v22/native-proof-ci/build_component.py", part,
                "--scope", "full", "--output", source,
            ])
            metadata, names = verify_canonical_payload(source, part, self.revision)
            copy_file(metadata, self.producer_report / metadata.name)
            for name in names:
                copy_file(source / name, merged / name)
                if name.endswith(".json"):
                    copy_file(source / name, self.producer_report / name)
            copy_file(metadata, merged / metadata.name)
            self.renders.append(self.add_model(source, part))
        for component in ("holder", "grip"):
            self.add_model(merged, f"power-{component}", folder="components")
            installed = f"power-{component}-installed.stl"
            destination = self.output / "components" / installed
            copy_file(merged / installed, destination)
            self.models[destination] = 1
            self.renders.append(destination)
        self.run("canonical-section-and-views", [
            "python", "cad/v22/native-proof-ci/render_proof.py",
            "--input", merged, "--output", self.scratch / "section-views",
        ])
        for name, out_name in (("top.png", "top.png"), ("bottom.png", "underside.png"),
                               ("iso.png", "isometric.png"), ("proof-sheet.png", "proof-sheet.png")):
            copy_file(self.scratch / "section-views" / name, self.output / "renders" / out_name)
        copy_file(self.scratch / "section-views/switch-section.png",
                  self.output / "renders/sections/v9a-switch.png")
        for name in ("switch-section.json", "render-metadata.json"):
            copy_file(self.scratch / "section-views" / name, self.producer_report / name)

    def family(self):
        driver = "cad/v22/" + self.spec.family_script
        preset = [self.spec.family_preset] if self.spec.family_preset else []
        family = self.scratch / "family"
        for part in ("prepare", *PARTS):
            self.run(f"family-{part}", ["python", driver, part, *preset, "--output", family])
        validate_family(self.target, family, (ROOT / driver).parent, self.revision, self.run_id)
        copy_file(family / "prepare/manifest.json", self.producer_report / "preparation.json")
        for part in PARTS:
            part_dir = family / part
            self.renders.append(self.add_model(part_dir, part))
            copy_file(part_dir / "proof.json", self.producer_report / f"{part}.json")
        self.render_world_parts()

    def macro15(self):
        macro = self.scratch / "macro15"
        self.run("macro15-cold", [
            "python", "cad/v22/dec26-macro15-latest-cold-source/latest_cold.py", "--output", macro,
        ])
        proof = read_json(macro / "proof.json")
        if (proof["source_commit"] != self.revision or proof["actual_lower_keys"] != 15
                or not proof["source_only"] or set(proof["raw"]) != {"case", "bottom-cover", "battery-door"}
                or len(proof["actual_marker_volumes"]) != 15
                or max(proof["actual_native_mating_mm3"].values()) >= 1e-5):
            raise ValueError("Macro15 source and geometry proof gates did not pass")
        for part, raw in proof["raw"].items():
            for suffix, digest in ((".step", "step_sha256"), (".stl", "mesh_sha256"),
                                   ("-PRINT.stl", "print_mesh_sha256")):
                if sha256(macro / (part + suffix)) != raw[digest]:
                    raise ValueError(f"Macro15 payload digest differs for {part + suffix}")
            self.renders.append(self.add_model(macro, part))
            print_file = self.output / "print" / f"{part}-PRINT.stl"
            copy_file(macro / f"{part}-PRINT.stl", print_file)
            self.models[print_file] = 1
        copy_file(macro / "proof.json", self.producer_report / "proof.json")
        write_json(self.output / "validation/interference-audit.json", {
            "scope": "Static direct-board producer guards",
            "guard_overlap_mm3": proof["actual_native_mating_mm3"],
            "five_column_guard_overlap_mm3": proof["actual_five_full_column_guard_overlap_mm3"],
        })
        self.render_world_parts()

    def calibration(self):
        calibration = self.scratch / "calibration"
        self.run("native-calibration", [
            "python", "cad/v22/dec26-physical-calibration-kit/rebuild_from_checkout.py",
            "--output", calibration,
        ])
        for name, count in (("START-HERE-native-fit-plate", 5), ("SECOND-front-lap-fit-plate", 2)):
            self.add_model(calibration, name, components=count, folder="print/calibration")
            copy_file(calibration / f"{name}-audit.json", self.producer_report / f"{name}-audit.json")
        for tag in GAP_TAGS:
            path = calibration / f"gap-{tag}-coprint.stl"
            copy_file(path, self.output / "print/calibration" / path.name)
            self.models[self.output / "print/calibration" / path.name] = 2
        copy_file(calibration / "source-sha256.json", self.producer_report / "source-sha256.json")
        copy_file(CAD / "dec26-physical-calibration-kit/PRINT-AND-TEST.md",
                  self.output / "print/print-instructions.md")

    def render_world_parts(self):
        work = self.scratch / "render"
        work.mkdir()
        self.run("compile-native-raster", [
            "g++", "-O3", "-std=c++17", "cad/v22/native-gallery-ci/raster.cpp", "-o", work / "raster",
        ])
        self.run("native-raster", [work / "raster", *self.renders], cwd=work)
        out = self.output / "renders"
        out.mkdir()
        for source, target in (("top", "top"), ("bottom", "underside"), ("iso", "isometric")):
            with Image.open(work / f"proof-{source}.ppm") as frame:
                frame.save(out / (target + ".png"))

    def validate_models(self):
        """Check every intended delivered model with the independent CLI."""
        val = self.output / "validation"
        intended = expected_geometry(self.target)
        tracked = {p.relative_to(self.output).as_posix(): n for p, n in self.models.items()}
        actual = {}
        for p in sorted(self.output.rglob("*")):
            if p.is_file() and p.suffix.lower() in (".step", ".stl"):
                rel = p.relative_to(self.output).as_posix()
                kind = p.suffix.lower().lstrip(".")
                paired_stl = p.with_suffix(".stl").relative_to(self.output).as_posix()
                actual[rel] = Model(kind, tracked.get(paired_stl, -1))
        try:
            validate_geometry_inventory(self.target, actual)
            if set(tracked) != {k for k, v in intended.items() if v.kind == "stl"}:
                raise ValueError("Tracked STL set differs from intended product contract")
        except ValueError as error:
            write_json(val / "inventory-audit.json", {"passed": False, "error": str(error),
                "expected": {k: asdict(v) for k, v in intended.items()},
                "actual": {k: asdict(v) for k, v in actual.items()}})
            raise
        write_json(val / "inventory-audit.json", {"passed": True,
            "expected": {k: asdict(v) for k, v in intended.items()},
            "actual": {k: asdict(v) for k, v in actual.items()}})
        checks, step_rows, stl_rows = {}, {}, {}
        for rel, model in sorted(intended.items()):
            path = self.output / rel
            raw = None
            if model.kind == "stl":
                try:
                    before = sha256(path)
                    raw = raw_audit(path)
                    if sha256(path) != before:
                        raise ValueError("STL changed during supplemental vector audit")
                    raw["input_sha256"] = before
                except Exception as error:
                    raw = {"error": f"{type(error).__name__}: {error}"}
            row = audit_model(self.output, rel, model, raw)
            if model.kind == "stl":
                # Keep the historical vector raw/orientation screen as supplemental
                # evidence, including for deliberate multi-body print plates.
                if not supplemental_pass(raw, model.count, row.get("input_sha256")):
                    row["state"] = "failed"
                    row["supplemental_error"] = "Supplemental vector raw topology/count/volume screen failed"
                stl_rows[rel] = {"raw": raw, "independent": row}
            else:
                step_rows[rel] = row
            checks[rel] = row
            # Persistent progress diagnostics even if a later independent check fails.
            write_json(val / "independent-checks.json", checks)
            write_json(val / "independent-summary.json", independent_summary(checks, len(intended)))
            print(f"Independent {model.kind}: {row['state']} — {rel} (expected {model.count})", flush=True)
        write_json(val / "raw-mesh-audit.json", stl_rows)
        write_json(val / "brep-audit.json", step_rows)
        write_json(val / "dimensional-audit.json", {
            "scope": "Independent imported STEP BRep world bounds in mm; no reference comparison",
            "bounds_order": ["xmin", "ymin", "zmin", "xmax", "ymax", "zmax"],
            "bounds_mm": {f: row.get("report", {}).get("original", {}).get("bounds_mm")
                          for f, row in step_rows.items()},
        })
        result = independent_summary(checks, len(intended))
        if result["state"] == "failed":
            raise ValueError(f"Independent model validation failed: {result['failed']}")
        return result

    def finish(self):
        independent = self.validate_models()
        status = VERIFIED_STATUS if independent["state"] == "verified" else PARTIAL_STATUS
        (self.output / "README.md").write_text(
            f"# {self.target} engineering review\n\n{self.spec.scope}.\n\n"
            f"Source revision `{self.revision}` and Actions run `{self.run_id}`.\n"
            f"Remaining gates include {self.spec.blockers}\n"
            f"Independent validation: **{independent['state']}**. See validation/independent-summary.json.\n"
            "Physical validation remains pending. See validation and SHA256SUMS.\n"
        )
        (self.output / "validation/manufacturing-notes.md").write_text(
            f"# Manufacturing status\n\n{self.spec.blockers}\n\n"
            "Engineering evidence. No print or hardware test was performed in this job.\n"
        )
        write_json(self.output / "parameters.json", asdict(self.spec) | {
            "product": self.target, "units": "mm", "geometry_variant": "pinned source defaults",
            "source_only": True,
        })
        files = {p.relative_to(self.output).as_posix(): sha256(p)
                 for p in sorted(self.output.rglob("*")) if p.is_file()}
        write_json(self.output / "manifest.json", {
            "schema": 1, "product": self.target, "source_revision": self.revision,
            "baseline": BASELINE, "run_id": self.run_id, "scope": self.spec.scope,
            "source_tracked_dirty": self.tracked_dirty, "review_code_sha256": review_code_identity(),
            "status": status, "validation_state": independent["state"],
            "independent_validation": independent,
            "geometry_inventory": {k: asdict(v) for k, v in expected_geometry(self.target).items()},
            "physical_validation": "pending",
            "reference_comparison": "unavailable to CI; native source-only",
            "blockers": self.spec.blockers, "commands": self.commands,
            "python": platform.python_version(),
            "dependencies": {d.metadata["Name"]: d.version for d in distributions()},
            "render_inputs": [p.relative_to(self.output).as_posix() for p in self.renders],
            "sha256": files,
        })
        files["manifest.json"] = sha256(self.output / "manifest.json")
        (self.output / "SHA256SUMS").write_text(
            "".join(f"{digest}  {name}\n" for name, digest in sorted(files.items()))
        )
        # Independent closure against the exact inventory. Keep the report outside
        # the closed package so it cannot invalidate its own digest inventory.
        write_json(self.scratch / "package-closure.json", closure(self.output, self.output / "SHA256SUMS"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=PRODUCTS)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    expected = os.environ.get("GITHUB_SHA", revision)
    run_id = os.environ.get("GITHUB_RUN_ID", "0")
    if revision != expected or not run_id.isdigit():
        raise ValueError("Build must run from the requested source revision and numeric run ID")
    dirty = subprocess.run(["git", "diff", "--quiet", "HEAD"], cwd=ROOT, check=False).returncode
    if dirty not in (0, 1) or (dirty and run_id != "0"):
        raise ValueError("Tracked source must be clean for an actual CI-run artifact")
    args.scratch.mkdir(parents=True, exist_ok=False)
    build = Build(args.target, args.scratch.resolve(), args.output.resolve(), revision, run_id, bool(dirty))
    if build.spec.family_script:
        build.family()
    else:
        getattr(build, args.target)()
    build.finish()


if __name__ == "__main__":
    main()
