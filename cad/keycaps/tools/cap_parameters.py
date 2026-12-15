"""Versioned JSON inputs shared by cap generation and future configurator clients."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEFAULT = ROOT / "cad/configurator/portajohn-caps.json"
SCHEMA = ROOT / "cad/configurator/cap.schema.json"


def _check(value, schema, path):
    """Validate the closed subset of JSON Schema used by our parameter contract."""
    kind = schema["type"]
    if kind == "object":
        if not isinstance(value, dict):
            raise ValueError(f"{path}: expected object")
        props = schema["properties"]
        missing = set(schema["required"]) - value.keys()
        extra = value.keys() - props.keys()
        if missing or extra:
            raise ValueError(f"{path}: missing {sorted(missing)}, unknown {sorted(extra)}")
        for key, child in props.items():
            _check(value[key], child, f"{path}.{key}")
    elif kind == "array":
        if not isinstance(value, list) or not schema["minItems"] <= len(value) <= schema["maxItems"]:
            raise ValueError(f"{path}: invalid array length")
        for index, item in enumerate(value):
            _check(item, schema["items"], f"{path}[{index}]")
    elif kind in ("number", "integer"):
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError(f"{path}: expected finite number")
        if kind == "integer" and type(value) is not int:
            raise ValueError(f"{path}: expected integer")
        if "const" in schema and value != schema["const"]:
            raise ValueError(f"{path}: unsupported value")
        if value < schema.get("minimum", -math.inf) or value > schema.get("maximum", math.inf):
            raise ValueError(f"{path}: outside supported input range")
    else:
        raise ValueError(f"{path}: unsupported schema type {kind}")


def validate(parameters):
    _check(parameters, json.loads(SCHEMA.read_text()), "caps")
    for name in ("outer_sections", "inner_sections"):
        sections = parameters[name]
        if any(a["z_mm"] >= b["z_mm"] for a, b in zip(sections, sections[1:])):
            raise ValueError(f"{name}: section heights must strictly increase")
        if any(s["corner_radius_mm"] >= s["half_width_mm"] for s in sections):
            raise ValueError(f"{name}: corner radius must be below half width")
    stem = parameters["stem"]
    length = stem["socket_half_length_mm"]
    radius = stem["socket_corner_radius_mm"]
    for name in ("standard_arm_half_width_mm", "saddle_arm_half_width_mm"):
        width = stem[name]
        if radius >= min(width, (length - width) / 2):
            raise ValueError(f"stem.{name}: cross socket corner radius is too large")
    if stem["socket_cut_bottom_mm"] >= stem["socket_cut_top_mm"]:
        raise ValueError("stem: cross cut height must be positive")
    if stem["socket_cut_bottom_mm"] >= stem["boss_z_mm"]:
        raise ValueError("stem: cross cut must enter the bottom of the boss")
    return parameters


def load(path=DEFAULT):
    return validate(json.loads(Path(path).read_text()))


def sections(parameters, name):
    return [(s["z_mm"], s["half_width_mm"], s["corner_radius_mm"]) for s in parameters[name]]
