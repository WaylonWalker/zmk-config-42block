"""Mechanical extension-route envelope derived from actual authored source front
transverse groove spline, not electrical diagram or connected plug. Trim exact
source path at center X=0 and right end; preserve analytic curve and source Z.
"""
import sys,json,math
from pathlib import Path
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
from scipy.optimize import brentq
R=Path('..');O=Path('out');P=R/'porta-geometry';W=P/'wiring-native';sys.path[:0]=[str(W.resolve()),str((P/'lower-v9a').resolve())]
from source_front_transverse_groove import spine,FrontGroove
from serial_ops import cut,intersect
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):return intersect(a,b).Volume()
p=FrontGroove();e=spine(p);ad=BRepAdaptor_Curve(e.wrapped);u0=ad.FirstParameter();u1=brentq(lambda u:ad.Value(u).X(),u0,ad.LastParameter());te=cq.Edge(BRepBuilderAPI_MakeEdge(ad.Curve().Curve(),u0,u1).Edge());assert te.isValid();g=ld(W/'out/source-front-transverse-groove-tool.step');case=ld(O/'center-battery-front-groove-review.step');holder=ld(R/'reset-hardware/out/reset-holder-installed.step');power=ld(R/'power-holder/out/power-holder-installed.step');plate=ld(R/'broad-plate-service-v2/out/plate-1-M4-service.step');rows=[];guards=[]
for i,zoff in enumerate([-.7,.7]):
 q=te.translate((0,0,p.profile_offset_z+zoff));a=q.startPoint();w=cq.Wire.assembleEdges([q]);prof=cq.Wire.makeCircle(.65,a,q.tangentAt(0));s=cq.Solid.sweep(prof,[],w,True,False);assert s.isValid() and len(s.Solids())==1;guards.append(s);cq.exporters.export(s,str(O/f'front-source-extension-guard-{i}.step'))
 r={'i':i,'length_mm':q.Length(),'source_groove_outside_mm3':cut(s,g).Volume(),'actual_center_overlap_mm3':ov(s,case),'reset_holder_overlap_mm3':ov(s,holder),'power_holder_overlap_mm3':ov(s,power),'service_plate_overlap_mm3':ov(s,plate),'right_endpoint':[a.x,a.y,a.z],'center_endpoint':[q.endPoint().x,q.endPoint().y,q.endPoint().z]};print(r,flush=True);rows.append(r)
rep={'scope':'actual authored true front groove spline segment from center X0 to right entrance, no power pin mapping, no source right joint yet, right controller tail/access/connector separate. Two Ø1.3 envelopes include nominal Ø1 wire clearance. End path not physically connected.','wire_guards':rows,'guard_pair_overlap_mm3':ov(guards[0],guards[1]),'owner_measured_lead_reach_mm':78.04,'already_source_battery_to_front_region_mm':54.16259502739513,'mechanical_two_segment_total_mm_before_actual_nrf_tail_and_slack':54.16259502739513+max(r['length_mm']for r in rows)};print(rep,flush=True);(O/'source-front-extension-guard.json').write_text(json.dumps(rep,indent=2))
