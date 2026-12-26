"""Explicit engineering product inventory; no count inferred from available payloads."""
from dataclasses import dataclass
from pathlib import Path
import hashlib

TARGETS = ("joined42", "joined36-compact", "joined36-narrow", "macro15", "calibration")
PARTS = ("left", "right", "center")
MACRO_PARTS = ("case", "bottom-cover", "battery-door")
GAP_TAGS = ("0p15", "0p2", "0p25")
VERIFIED_STATUS = "native engineering proof"
PARTIAL_STATUS = "native engineering evidence — independent raw unverified"
FACET_LIMIT = 1_000_000


@dataclass(frozen=True)
class Model:
    kind: str
    count: int


def expected_geometry(target):
    """Every delivered CAD payload and intended count, including multi-body coupons.

    An installed visualization STL or print STL is intentionally STL-only;
    every other model must supply the expected STEP as well.
    """
    if target not in TARGETS:
        raise ValueError(f"Unknown product: {target}")
    out = {}
    def pair(stem, count=1):
        out[stem + ".step"] = Model("step", count)
        out[stem + ".stl"] = Model("stl", count)
    def stl(stem, count=1):
        out[stem + ".stl"] = Model("stl", count)
    if target in ("joined42", "joined36-compact", "joined36-narrow"):
        for part in PARTS:
            pair(f"cad/{part}")
        if target == "joined42":
            for component in ("holder", "grip"):
                pair(f"components/power-{component}")
                stl(f"components/power-{component}-installed")
    elif target == "macro15":
        for part in MACRO_PARTS:
            pair(f"cad/{part}")
            stl(f"print/{part}-PRINT")
    else:
        pair("print/calibration/START-HERE-native-fit-plate", 5)
        pair("print/calibration/SECOND-front-lap-fit-plate", 2)
        for gap in GAP_TAGS:
            stl(f"print/calibration/gap-{gap}-coprint", 2)
    return out


def parse_targets(values):
    if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
        raise ValueError("Expected a JSON array of requested product names")
    if len(values) != len(set(values)) or any(v not in TARGETS for v in values):
        raise ValueError("Duplicate or unknown requested product")
    return tuple(values)


def validate_geometry_inventory(target, actual):
    expected = expected_geometry(target)
    missing = sorted(expected.keys() - actual.keys())
    extra = sorted(actual.keys() - expected.keys())
    wrong = sorted(k for k in expected.keys() & actual.keys() if expected[k] != actual[k])
    if missing or extra or wrong:
        raise ValueError(f"Geometry inventory differs: missing={missing}, extra={extra}, wrong={wrong}")
    return expected

# Independent validator code identity is pinned into the artifact itself.
# The source revision anchors producer code; these explicit hashes also bind
# the actual review/check logic used at build and index time.
REVIEW_CODE = (
    "cad/v22/swarm-review/build_product.py",
    "cad/v22/swarm-review/review_contract.py",
    "cad/v22/swarm-review/validation_policy.py",
    "cad/v22/swarm-review/review_index.py",
    "cad/v22/swarm-validation/validate.py",
    "cad/v22/swarm-validation/step_check.py",
    "cad/v22/swarm-validation/raw_check.py",
    "cad/v22/swarm-validation/closure_check.py",
    "cad/v22/overnight-mesh-qa/audit_stl.py",
)


def review_code_identity():
    root = Path(__file__).resolve().parents[3]
    return {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in REVIEW_CODE}
