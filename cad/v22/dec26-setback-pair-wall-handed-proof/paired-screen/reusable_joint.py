"""Tested 6-mm M4x8 determinate source feature family (no calibrated prototype edit).
Caller supplies its own source-derived local datum pose and must separately prove
all source stock, seam, exact key retention, routes, and cover/driver guards.
"""
import math
from dataclasses import replace
import cadquery as cq
from determinate import P,parts,hardware,box,tongue,guide,datum_defs
V=cq.Vector
def frozen_parameters():return replace(P(),insert_len=6.,insert_od=6.01,tip_extra=1.4)
def native_feature_tools(p=None,secondary_yaw=False):
 p=frozen_parameters() if p is None else p
 assert p.grip==4 and p.insert_len==6 and p.pilot_r==2.8 and p.shaft_r==2.85
 # For the secondary, reverse ONLY fastener yaw. Corresponding secondary
 # Y locator must separately be relieved after actual case placement.
 # Changing yaw does not automatically validate a second station.
 if secondary_yaw:p=replace(p,yaw=-abs(p.yaw))
 a,b=parts(p)
 C=box(-p.half_x,-p.seam_gap/2,-p.half_y,p.half_y,0,p.h)
 S=box(p.seam_gap/2,p.right_x,-p.half_y,p.half_y,0,p.h)
 access,shaft,pilot,insert_guard,bearing_guard,screw,driver,heater=hardware(p)
 end=p.s+p.n*(p.grip+p.insert_len+p.tip_extra)
 roof=cyl_shell(p,end)
 return {'p':p,'center_positive':a.cut(C).clean(),'side_positive':b.cut(S).clean(),'center_receiver_cut':C.cut(a).clean(),'side_receiver_cut':S.cut(b).clean(),'access_cut':access,'shaft_cut':shaft,'insert_pilot_cut':pilot,'insert_positive_guard':insert_guard,'bearing_positive_guard':bearing_guard,'roof_guard':roof,'screw_positive':screw,'driver_access':driver,'insert_tool_access':heater,'secondary_requires_longitudinal_relief':secondary_yaw}
def cyl_shell(p,end):
 from determinate import cyl
 return cyl(p,p.grip+p.insert_len,p.grip+p.insert_len+p.tip_extra,p.pilot_r+1.6).fuse(cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r+1.6,end,p.n),cq.Wire.makeCircle(.05+1.6,end+V(0,0,4.35+1.6),V(0,0,1))],ruled=True)).clean()
def place(q,x,y,yaw):return q.rotate((0,0,0),(0,0,1),yaw).translate((x,y,0))
def force_components(p=None):
 p=frozen_parameters() if p is None else p
 a,b=math.radians(p.angle),math.radians(p.yaw)
 return (math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))
