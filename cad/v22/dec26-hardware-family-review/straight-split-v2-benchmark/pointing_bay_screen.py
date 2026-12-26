"""Read-only native joined center TPS43/65 footprint/depth proposal, no cuts.
Surface dimensions only; actual module board/connector/adapter geometry unverified.
Generated native center stock and already-cut native center are proof operands.
"""
from family import *
from family_proof import common,cut
from family_rim import build_rim
from pathlib import Path
import sys
n=sys.argv[1]
root=Path('../variant-family/proof')/n
stock=cq.importers.importStep(str(root/'center-stock.step')).solids().val()
well,_=build_rounded_well(n);rim,_=build_rim(n)
# Native same-material generated center with battery, reset, source insert and power cutters.
center_path=Path('../center-roof-orientation')
center_st=cq.importers.importStep(str(center_path/'native-center-stock.step')).solids().val()
center_cut=cq.importers.importStep(str(center_path/'out/center-transverse.step')).solids().val()
rows=[]
for device in ['tps43_touchpad','tps65_touchpad']:
 s=family_spec(n,pointing=PointingIntent(device,'joined_center'));point=s['pointing_module_intent'];w,h=point['minimum_active_surface_mm'];cx,cy=point['proposed_center_xy_mm'];z=23
 def prism(depth):return cq.Solid.makeBox(w,h,depth,V(cx-w/2,cy-h/2,z-depth))
 f=prism(.1);covered=common(stock,f).Volume()/.1
 overlap=sum(common(f,t).Volume()/.1 for t in [rim,rim.mirror('YZ')]) # rim is full filled offset well profile
 depths=[]
 for d in [1,2,3,4,5,6,8,10,12,16,23]:
  p=prism(d);original=common(center_st,p).Volume();cut_vol=common(center_cut,p).Volume()
  depths.append(dict(depth_mm=d,existing_native_hardware_cut_volume_mm3=max(0.,original-cut_vol),complete_native_center_stock_coverage_mm3=original,variant_native_face_stock_coverage_mm3=common(stock,p).Volume()))
 report=dict(preset=n,device=device,surface_mm=[w,h],candidate_center_xy_mm=[cx,cy],top_stock_coverage_mm2=covered,minimum_surface_area_mm2=w*h,cap_rim_overlap_mm2=overlap,top_surface_pass=covered>=w*h-1e-3 and overlap<1e-5,depth_screen=depths,note='No mounting holes or cut. Existing source-native battery/reset/power/front-insert cut envelope only. New M4 seam hardware, PCB dimensions, cable exit, firmware and complete variant hardware are unresolved. Depth means downward from z23; reserve removable plate concept only.')
 rows.append(report);print(report,flush=True)
Path(n+'-pointing-bay.json').write_text(json.dumps(rows,indent=2))
