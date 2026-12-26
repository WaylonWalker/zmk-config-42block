"""Shared owner-authorized native plate M4 counterbore, original cap recess profile.
The visible external face is plate_bottom; screw points along +Z. Cylindrical
7.5mm recess with .4×45° entry to8.3 and flat bearing seat. No countersunk head.
Parametric native BRep only; no reference geometry input.
"""
from dataclasses import dataclass,asdict
import cadquery as cq
@dataclass(frozen=True)
class PlateRecess:
    plate_bottom:float=-2.0
    seat_z:float=2.45
    boss_top:float=3.5
    head_bore_d:float=7.5
    entry_chamfer:float=.4
    shaft_bore_d:float=4.5
    overcut:float=.1
    @property
    def mouth_d(self):return self.head_bore_d+2*self.entry_chamfer

def plate_m4_recess(p=PlateRecess(),xy=(0.,0.)):
    r=p.head_bore_d/2;rc=r+p.entry_chamfer;s=p.shaft_bore_d/2;z=p.plate_bottom;b=p.seat_z;t=p.boss_top;e=p.overcut
    assert s<r and p.entry_chamfer>0 and z+p.entry_chamfer<b<t and e>0
    profile=[(0,z-e),(rc,z-e),(rc,z),(r,z+p.entry_chamfer),(r,b),(s,b),(s,t+e),(0,t+e)]
    q=cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val().translate((xy[0],xy[1],0))
    assert q.isValid() and len(q.Solids())==1
    return q

