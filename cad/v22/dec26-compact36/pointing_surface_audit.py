"""Minimum active surface-only screen for user-proposed 43×40 TPS43.
No holder, cut, wiring or board geometry asserted. Actual module unknown.
"""
from family import *
from family_proof import common,cut
from pathlib import Path
import cadquery as cq,json
def run(name,mode):
    f=resolve(name)
    e=Electronics(mode=mode)
    pi=PointingIntent('tps43_touchpad','joined_center' if mode=='joined' else 'split_inner_right')
    spec=family_spec(name,electronics=e,pointing=pi);p=spec['pointing_module_intent'];cx,cy=p['proposed_center_xy_mm'];w,h=p['minimum_active_surface_mm']
    path=Path('proof' if mode=='joined' else 'split-proof')/name/('center-stock.step' if mode=='joined' else 'right-stock.step')
    s=cq.importers.importStep(str(path)).solids().val()
    # Surface-only at topmost 0.1mm of actual stock; cap clearance separately.
    z=spec['stock_parameters']['height']-.1
    foot=cq.Solid.makeBox(w,h,.1,cq.Vector(cx-w/2,cy-h/2,z))
    covered=common(s,foot).Volume()/.1
    well,_=build_rounded_well(name)
    overlap=common(foot,well).Volume()/.1
    if mode=='joined':overlap+=common(foot,well.mirror('YZ')).Volume()/.1
    inline=covered-overlap
    return dict(preset=name,mode=mode,minimum_surface_area_mm2=w*h,stock_top_coverage_mm2=covered,cap_well_overlap_mm2=overlap,
        candidate_center_xy_mm=[cx,cy],surface_clear_screen=covered>=w*h-1e-3 and overlap<1e-5,
        note='active surface ONLY; all depth/controller/battery/wiring/actual module dimensions and holder unresolved; no cuts performed')
if __name__=='__main__':
 import sys
 n=sys.argv[1];out=Path('proof')/n
 for mode in ['joined','split']:
  try:
   r=run(n,mode);print(r,flush=True)
   (out/('pointing-'+mode+'-screen.json')).write_text(json.dumps(r,indent=2))
  except Exception as e:print(n,mode,'blocked',e,flush=True)
