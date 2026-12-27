"""Deliberate native M4 tip truncation for new cover/hatch pilots.
Independent of earlier donor-free Hardware dataclass version.
Only conical apex is changed (0.20mm-diameter native flat).
"""
import cadquery as cq
def roof_tip_tool(bp,h,tip_radius=.1):
    recess=h.boss_radius+h.boss_clearance;roof=h.boss_top+.3
    pilot_end=h.insert_start+h.pilot_depth
    assert 0<tip_radius<h.pilot_radius
    top=pilot_end+h.pilot_radius-tip_radius
    profile=[(0,-4),(recess,-4),(recess,roof),(h.pilot_radius,roof+recess-h.pilot_radius),
             (h.pilot_radius,pilot_end),(tip_radius,top),(0,top)]
    s=cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val()
    assert s.isValid() and len(s.Solids())==1
    return s.translate((0,bp.screw_y,0))
