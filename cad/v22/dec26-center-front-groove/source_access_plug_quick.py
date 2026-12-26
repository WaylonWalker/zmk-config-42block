"""Basic native Sketch73 preliminary conservative plug guard clearance only.
Full source Boolean24 .2 offset/access neck integration separate.
"""
from pathlib import Path
import sys,json,cadquery as cq
R=Path('..');O=Path('out');P=R/'porta-geometry';W=P/'wiring-native/out';sys.path.insert(0,str((P/'lower-v9a').resolve()));from serial_ops import cut,intersect
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):return intersect(a,b).Volume()
s=ld(R/'center-battery-m4-successor/out-measured-battery/plug_guard_service-local.step');c=s.Center();s=s.translate((-c.x,-c.y,-c.z)).translate((121,-64,.6+9.01/2));t=ld(W/'sketch73-front-access-source-tool.step');h=ld(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step');p=ld(R/'broad-plate-service-v2/out/plate-1-M4-service.step');board=ld(R/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-pcb.step');r={'status':'basic authored access tool only, before source Boolean24 .2 offset/neck/final actual case, detached conservative ambiguous plug guard','candidate_center_xy':[121,-64],'floor_z':.6,'dimensions_envelope':[9.52,11.73,9.01],'outside_source_basic_tool_mm3':cut(s,t).Volume(),'actual_holder_overlap_mm3':ov(s,h),'service_plate_overlap_mm3':ov(s,p),'representative_board_overlap_mm3':ov(s,board)};print(r,flush=True)
if max(r[k]for k in ['outside_source_basic_tool_mm3','actual_holder_overlap_mm3','service_plate_overlap_mm3','representative_board_overlap_mm3'])<1e-6:cq.exporters.export(s,str(O/'preliminary-source-access-detached-plug-guard.step'))
(O/'source-access-plug-basic-screen.json').write_text(json.dumps(r,indent=2))
