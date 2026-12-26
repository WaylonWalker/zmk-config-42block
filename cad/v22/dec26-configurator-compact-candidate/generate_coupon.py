"""Build a two-key rounded upper-seat coupon from a bounded pitch input."""

import argparse
import json
from pathlib import Path

import cadquery as cq

from case_seat_proof import cut_seats
from generate_rounded import audit_part
from seat_upper import Seat, extrude

WIDTH, DEPTH, TOP = 50, 30, 16
WELL_RADIUS = 4


def validate(raw):
    if not isinstance(raw, dict) or set(raw) - {"pitch_mm", "mode", "example"}:
        raise ValueError("The rounded coupon accepts only pitch_mm")
    pitch = raw.get("pitch_mm")
    if type(pitch) not in (int, float) or not 21 <= pitch <= 24:
        raise ValueError("Coupon pitch_mm must be a number from 21 to 24 mm")
    return pitch


def generate(raw, path):
    pitch = validate(raw)
    seat = Seat()
    keys = [{"x": x, "y": 0} for x in (-pitch / 2, pitch / 2)]

    def stock(bottom, top):
        return cq.Solid.makeBox(WIDTH, DEPTH, top - bottom, cq.Vector(-WIDTH / 2, -DEPTH / 2, bottom))

    lower, cuts = cut_seats(stock(seat.switch_bottom, seat.cap_bottom), keys, seat)
    well = extrude(seat.cap_width, WELL_RADIUS, seat.cap_bottom, seat.cap_top)
    upper = stock(seat.cap_bottom, TOP).cut(*(well.translate((key["x"], 0, 0)) for key in keys))
    coupon = lower.fuse(upper).clean()
    report = audit_part("coupon", coupon, path, stem="plate")
    scope = "Two native upper MX seats and R4 cap wells in a flat coupon. Lower sockets, wiring, enclosure and physical fit are outside this proof."
    if not report["mesh_audit_passed"]:
        scope += " RAW STL AUDIT FAILED; inspection only."
    report.update(
        status="NATIVE_ROUNDED_UPPER_COUPON",
        mode="rounded-coupon",
        keys=len(keys),
        solids=1,
        pitch_mm=pitch,
        cuts=cuts,
        scope=scope,
    )
    (path / "result.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Built two upper seats at {pitch:g} mm pitch. See result.json for the raw STL audit.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    generate(json.loads(args.input.read_text()), args.out)
