"""DELIBERATE new M4×8 SHCS door variant, separate from original benchmark.
Original outline is source-native; rear boss and conservative 45° latch tab
are hardware design changes, not original replay. Actual hardware fit pending.
"""
from dataclasses import dataclass,asdict
import json
from pathlib import Path
from battery import *
from latch import battery_with_latch
from mesh_audit import mesh_audit
@dataclass(frozen=True)
class Hardware:
    shaft_radius:float=2
    screw_length:float=8
    head_radius:float=3.5
    head_height:float=4
    head_access_radius:float=4.25 # Ø8.5 access
    pass_radius:float=2.25
    insert_outer_radius:float=3.15
    insert_length:float=4
    pilot_radius:float=2.8
    insert_start:float=6.45
    pilot_depth:float=4.5
    roof_tip_radius:float=.10 # deliberate native flat tip (0.20mm diameter), no functional pilot change
    cover_bottom:float=-2
    cover_top:float=0
    seat_z:float=2.45
    boss_top:float=3.5
    boss_radius:float=5.25
    boss_clearance:float=.25
    tab_width:float=22
    tab_height:float=3
def door_blank(p):
    s=valid(cq.Solid.extrudeLinear(rim_outline(p,0,-2),[],V(0,0,2)),'source door outline')
    es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-e.BoundingBox().zmax)<1e-6 and (abs(e.BoundingBox().zmin+2)<1e-6 or abs(e.BoundingBox().zmin)<1e-6)]
    return valid(s.chamfer(.4,None,es),'source perimeter chamfer')
def new_rear_tool(p,h):
    # Cylindrical recess for the cap-head access boss, then sloped roof to pilot.
    recess=h.boss_radius+h.boss_clearance
    roof=h.boss_top+.3
    # Conical insert pilot roof begins above screw tip, no flat blind ceiling.
    pilot_end=h.insert_start+h.pilot_depth
    profile=[(0,-4),(recess,-4),(recess,roof),(h.pilot_radius,roof+recess-h.pilot_radius),
             (h.pilot_radius,pilot_end),(h.roof_tip_radius,pilot_end+h.pilot_radius-h.roof_tip_radius),(0,pilot_end+h.pilot_radius-h.roof_tip_radius)]
    s=valid(cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val(),'new rear SHCS roof')
    return s.translate((0,p.screw_y,0))
def door(p=Battery(),h=Hardware()):
    s=door_blank(p)
    # Reinforced localized screw seat retaining original source door outline.
    boss=cq.Solid.makeCylinder(h.boss_radius,h.boss_top,V(0,p.screw_y,0))
    s=valid(s.fuse(boss).clean(),'rear screw boss')
    # Positive front retention tab, deliberately redesigned as <=45° overhang.
    dy=(p.length-50)/2; x=-h.tab_width/2
    yz=[(-26,0),(-26.6,0),(-27,.4),(-27,1.2),(-28.5,2.7),(-28.5,h.tab_height),(-27,h.tab_height),(-25.5,1.5),(-25.5,0)]
    w=cq.Wire.makePolygon([V(x,y-dy,z) for y,z in yz],close=True)
    tab=cq.Solid.extrudeLinear(w,[],V(h.tab_width,0,0))
    s=valid(s.fuse(tab).clean(),'front retention tab')
    head=cq.Solid.makeCylinder(h.head_access_radius,h.seat_z-h.cover_bottom+.1,V(0,p.screw_y,h.cover_bottom-.1))
    shaft=cq.Solid.makeCylinder(h.pass_radius,h.boss_top-h.seat_z+.2,V(0,p.screw_y,h.seat_z-.1))
    s=valid(s.cut(head,shaft).clean(),'SHCS clearance')
    return s
def screw(p,h):
    a=cq.Solid.makeCylinder(h.head_radius,h.head_height,V(0,p.screw_y,h.seat_z-h.head_height))
    b=cq.Solid.makeCylinder(h.shaft_radius,h.screw_length,V(0,p.screw_y,h.seat_z))
    return valid(a.fuse(b).clean(),'screw envelope')
def export(p=Battery(),h=Hardware()):
    out=Path('door-variant-v2');out.mkdir(exist_ok=True)
    tool=valid(battery_with_latch(p,original_insert=False).fuse(new_rear_tool(p,h)).clean(),'battery with new SHCS rear pocket')
    cover=door(p,h);sc=screw(p,h)
    # Same native local stock plane as transformed center (world z0 => local -1),
    # limited to battery area. Full integration is separate.
    stock=cq.Solid.makeBox(50,80,23,V(-25,-35,-p.datum_z))
    case=valid(stock.cut(tool).clean(),'door mating test stock')
    moves=[cover.intersect(case).Volume(),sc.intersect(case).Volume(),cover.intersect(sc).Volume()]
    insert_end=h.insert_start+h.insert_length
    engagement=max(0,min(h.seat_z+h.screw_length,insert_end)-max(h.seat_z,h.insert_start))
    report=dict(status='DELIBERATE REDESIGN PROOF; NOT ASSEMBLY OR RETENTION CERTIFIED',params=asdict(h),door_case_interference_mm3=moves[0],screw_case_interference_mm3=moves[1],door_screw_interference_mm3=moves[2],nominal_thread_engagement_mm=engagement,screw_tip_mm=h.seat_z+h.screw_length,insert_end_mm=insert_end,head_recess_mm=h.seat_z-h.head_height-h.cover_bottom,limitations=['station and head/insert envelope only; real insert thread and exact supplier dimensions unavailable','front tab new conservative profile, insertion path not validated','battery fit dimensions not confirmed'])
    for name,s in [('door',cover),('battery-new-m4-tool',tool),('mating-case',case),('screw-envelope',sc)]:
        cq.exporters.export(s,str(out/(name+'.step')))
        if name=='door':
            oriented=s.translate((0,0,-h.cover_bottom));stl=out/'door-PRINT-IF-GATE-PASSES.stl'
            cq.exporters.export(oriented,str(stl),tolerance=.025,angularTolerance=.1)
            report['door_mesh']=mesh_audit(stl)
    (out/'door-variant-audit.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2),flush=True)
if __name__=='__main__':export()
