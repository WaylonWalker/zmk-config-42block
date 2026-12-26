"""Conservative ambiguous owner plug envelope in authored source Sketch73
controller entrance, actual source native tools only. Preliminary source-tool
void fit before right access integration; no plug/pin identity, wiring or mating.
"""
from pathlib import Path
import cadquery as cq,json,sys
R=Path('..');O=Path('out');P=R/'porta-geometry';W=P/'wiring-native/out';B=R/'center-battery-m4-successor';sys.path.insert(0,str((P/'lower-v9a').resolve()));from serial_ops import cut,intersect,fuse
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):return intersect(a,b).Volume()
plug=ld(B/'out-measured-battery/plug_guard_service-local.step');c=plug.Center();plug=plug.translate((-c.x,-c.y,-c.z)) # local width9.52 X, length11.73 Y, thickness9.01 Z
access=ld(W/'sketch73-front-access-source-tool.step');ctl=ld(R/'right-controller/out-v3/controller-positioned.step');groove=ld(W/'source-front-transverse-groove-tool.step');vac=fuse(access,ctl,groove);assert vac.isValid() and len(vac.Solids())==1
holder=ld(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step');board=ld(R/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-pcb.step');plate=ld(R/'broad-plate-service-v2/out/plate-1-M4-service.step');rows=[];candidates=[]
# reserve source groove route entry at y−56.55; plug candidate deeper late-y region, not wire contact.
for pos in [(121,-64,.6),(121,-60,.6),(121,-65,.6),(121,-64,1.0)]:
 x,y,z=pos;s=plug.translate((x,y,z+9.01/2));r={'center_x':x,'center_y':y,'floor_z':z,'outside_actual_native_source_union_mm3':cut(s,vac).Volume(),'holder_overlap_mm3':ov(s,holder),'representative_board_overlap_mm3':ov(s,board),'service_plate_overlap_mm3':ov(s,plate)};rows.append(r);print(r,flush=True)
 if max(r[k] for k in ('outside_actual_native_source_union_mm3','holder_overlap_mm3','representative_board_overlap_mm3','service_plate_overlap_mm3'))<1e-6:
  candidates.append((s,r));break
rep={'scope':'native source Sketch73 basic tool, true original controller source and true front groove union; final source access neck/Boolean24 integration pending. Conservative ambiguous detached plug clearance only. Length oriented along Y in 12mm wide source entrance; physical insertion after broad plate removal only.','rows':rows,'clear_static':bool(candidates)}
if candidates:
 s,r=candidates[0];cq.exporters.export(s,str(O/'source-access-detached-plug-guard-review.step'));rep['chosen']=r;rep['insertion_poses']=[]
 # Use actual native stock to restrict portions of envelope inside case; outside case below bed is free when removable plate removed.
 stock=ld(P/'seam-proof/right-stock.step');base=ld(R/'battery-nrf-route/out/right-source-routes-controller-review.step');
 for dz in [-12,-10,-8,-6,-4,-2,-1,0]:
  a=s.translate((0,0,dz));inside=intersect(a,stock);outside_source=cut(inside,vac).Volume()if inside.Solids()else 0;r={'dz':dz,'inside_stock_outside_source_void_mm3':outside_source,'positive_holder_mm3':ov(a,holder),'representative_pcb_mm3':ov(a,board)};rep['insertion_poses'].append(r);print('removable plate off insertion',r,flush=True)
(O/'source-access-plug-guard.json').write_text(json.dumps(rep,indent=2))
