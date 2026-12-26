"""Solid STEP validation using OpenCascade directly."""

from collections import deque
from importlib.metadata import version
import math
from pathlib import Path
from tempfile import TemporaryDirectory

from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer, BRepCheck_NoError, BRepCheck_Shell
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.IFSelect import IFSelect_RetDone
from OCP.Message import Message, Message_PrinterOStream
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Reader, STEPControl_Writer
from OCP.TopAbs import TopAbs_COMPOUND, TopAbs_COMPSOLID, TopAbs_SHELL, TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS, TopoDS_Iterator


def read_step(path):
    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone:
        raise ValueError("OpenCascade could not read the STEP file")
    reader.SetSystemLengthUnit(1.0)  # Report in millimeters regardless of source units.
    roots = reader.NbRootsForTransfer()
    if not roots:
        raise ValueError("STEP file has no transferable roots")
    for index in range(1, roots + 1):
        if not reader.TransferRoot(index):
            raise ValueError(f"STEP root {index} failed to transfer")
    shape = reader.OneShape()
    if shape.IsNull():
        raise ValueError("STEP transfer produced a null shape")
    return shape, roots


def write_step(shape, path):
    writer = STEPControl_Writer()
    if (
        writer.Transfer(shape, STEPControl_AsIs) != IFSelect_RetDone
        or writer.Write(str(path)) != IFSelect_RetDone
    ):
        raise ValueError("OpenCascade could not write the roundtrip STEP file")


def solid_leaves(shape):
    """Walk compound instances, including any top-level non-solid leftovers."""
    stack = [shape]
    while stack:
        current = stack.pop()
        if current.ShapeType() not in (TopAbs_COMPOUND, TopAbs_COMPSOLID):
            yield current
            continue
        children = TopoDS_Iterator(current)
        while children.More():
            stack.append(children.Value())
            children.Next()


VOLUME_INTEGRATION_EPS = 1e-8


def measure_solid(solid):
    shells = TopExp_Explorer(solid, TopAbs_SHELL)
    count, open_shells = 0, 0
    while shells.More():
        shell = TopoDS.Shell_s(shells.Current())
        open_shells += BRepCheck_Shell(shell).Closed() != BRepCheck_NoError
        count += 1
        shells.Next()

    bbox = Bnd_Box()
    BRepBndLib.AddOptimal_s(solid, bbox, False, False)
    bounds = None if bbox.IsVoid() or bbox.IsOpen() else bbox.Get()
    if bounds is not None and not all(map(math.isfinite, bounds)):
        bounds = None

    volume = integration_error = None
    if count and not open_shells:
        props = GProp_GProps()
        # The fixed-order overload changed the reported mass of reparameterized
        # joined36 faces. Integrate the analytic faces adaptively on both imports.
        estimated = BRepGProp.VolumeProperties_s(
            solid, props, VOLUME_INTEGRATION_EPS, True, False
        )
        if math.isfinite(estimated):
            integration_error = estimated
            if 0 <= estimated <= VOLUME_INTEGRATION_EPS and math.isfinite(props.Mass()):
                volume = props.Mass()

    return {
        "shells": count,
        "nonclosed_shells": open_shells,
        "bounds_mm": bounds,
        "volume_mm3": volume,
        "volume_integration_estimated_relative_error": integration_error,
    }


def inspect(shape, roots, expected):
    solids, other = [], []
    for leaf in solid_leaves(shape):
        if leaf.ShapeType() == TopAbs_SOLID:
            solids.append(measure_solid(leaf))
        else:
            other.append(leaf.ShapeType().name)

    issues = []
    valid = BRepCheck_Analyzer(shape, True, False).IsValid()
    if not valid:
        issues.append("OpenCascade BRepCheck_Analyzer rejected the imported shape")
    if other:
        issues.append("STEP contains top-level geometry outside solids")
    if not solids:
        issues.append("STEP contains no solids")
    elif any(item["bounds_mm"] is None or item["volume_mm3"] is None
             or item["volume_mm3"] <= 0 for item in solids):
        issues.append("each solid needs closed shells, finite bounds and positive, converged BRep volume")
    if expected is not None and len(solids) != expected:
        issues.append(f"expected {expected} solids, found {len(solids)}")

    bounds = volume = None
    if solids and all(item["bounds_mm"] is not None for item in solids):
        axes = tuple(zip(*(item["bounds_mm"] for item in solids)))
        bounds = [min(axis) for axis in axes[:3]] + [max(axis) for axis in axes[3:]]
    if solids and all(item["volume_mm3"] is not None for item in solids):
        volume = math.fsum(item["volume_mm3"] for item in solids)
    return {
        "passed": not issues,
        "issues": issues,
        "brep_valid": valid,
        "transfer_roots": roots,
        "solid_count": len(solids),
        "other_leaf_types": sorted(other),
        "bounds_mm": bounds,
        "volume_mm3": volume,
        "solids": solids,
    }


def delta(before, after, tolerances):
    bounds = max(abs(a - b) for a, b in zip(before["bounds_mm"], after["bounds_mm"]))
    volume = abs(before["volume_mm3"] - after["volume_mm3"])
    limit = max(tolerances["volume_abs_mm3"],
                tolerances["volume_rel"] * abs(before["volume_mm3"]))
    return {
        "max_bounds_delta_mm": bounds,
        "abs_volume_delta_mm3": volume,
        "volume_delta_limit_mm3": limit,
        "passed": bounds <= tolerances["bounds_mm"] and volume <= limit,
    }


def match_solids(before, after, tolerances):
    """Match solid instances within tolerances even if STEP reorders them."""
    options = [
        [index for index, candidate in enumerate(after) if delta(solid, candidate, tolerances)["passed"]]
        for solid in before
    ]
    owners = {}
    for start in range(len(before)):
        queue = deque([start])
        parents = {}
        while queue:
            current = queue.popleft()
            for index in options[current]:
                if index in parents:
                    continue
                parents[index] = current
                if index not in owners:
                    break
                queue.append(owners[index])
            else:
                continue
            # Reassign along this alternating path to the unclaimed solid.
            previous = {owner: match for match, owner in owners.items()}
            while True:
                current = parents[index]
                owners[index] = current
                if current == start:
                    break
                index = previous[current]
            break
        else:
            return None
    return [
        {"original": original + 1, "roundtrip": index + 1,
         **delta(before[original], after[index], tolerances)}
        for index, original in sorted(owners.items(), key=lambda pair: pair[1])
    ]


def audit(path: Path, expected, tolerances):
    # OCCT writes transfer statistics to its native console printer.
    Message.DefaultMessenger_s().RemovePrinters(Message_PrinterOStream.get_type_descriptor_s())
    shape, roots = read_step(path)
    original = inspect(shape, roots, expected)
    result = {"ocp_version": version("cadquery-ocp"), "original": original,
              "roundtrip": None, "comparison": None, "tolerances": tolerances,
              "volume_integration": {"method": "OCCT adaptive BRep Gauss integration",
                                     "requested_relative_error": VOLUME_INTEGRATION_EPS},
              "passed": False}
    if not original["passed"]:
        return result

    with TemporaryDirectory(prefix="step-roundtrip-") as temporary:
        copy = Path(temporary) / "roundtrip.step"
        write_step(shape, copy)
        del shape
        reopened, roots = read_step(copy)
        roundtrip = inspect(reopened, roots, original["solid_count"])

    result["roundtrip"] = roundtrip
    if roundtrip["passed"]:
        comparison = delta(original, roundtrip, tolerances)
        matches = match_solids(original["solids"], roundtrip["solids"], tolerances)
        result["comparison"] = {**comparison, "solid_matches": matches,
                                "passed": comparison["passed"] and matches is not None}
        result["passed"] = result["comparison"]["passed"]
    return result
