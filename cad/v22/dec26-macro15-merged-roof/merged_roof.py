"""Native local merger of two overlapping but independently peaked front raceways.
Both source voids remain intact; this additive cutting tool removes the
otherwise floating middle ridge. No mesh, reference or historical donor input.
All coordinates are native world mm. Local engineering proof only.
"""
from dataclasses import dataclass
import cadquery as cq
V=cq.Vector

@dataclass(frozen=True)
class Station:
    x:float
    y:float
    peak:float
    width:float

# Source original roof Y=-75.5/peak2.2, bypass straight Y=-73.5/peak2.0.
# Opposite 45-degree roof slopes meet Y=-74.6/peak3.1. Ends deliberately
# collapse entirely into original service roof, rather than leaving new cliffs.
FLOOR_Z=.8
STATIONS=(Station(-14.,-75.5,2.199,.8),Station(-11.25,-74.9,2.8,2.4),
          Station(-8.5,-74.6,3.1,2.4),Station(2.5,-74.6,3.1,2.4),
          Station(5.25,-74.9,2.8,2.4),Station(8.,-75.5,2.199,.8))

def section(s,floor=FLOOR_Z):
    w=s.width/2
    assert s.peak>w>0 and s.peak-w>floor
    return cq.Wire.makePolygon([V(s.x,s.y-w,floor),V(s.x,s.y+w,floor),
       V(s.x,s.y+w,s.peak-w),V(s.x,s.y,s.peak),V(s.x,s.y-w,s.peak-w)],close=True)

def tool(stations=STATIONS,floor=FLOOR_Z):
    # Genuine ruled solid loft segments, each cross-section a vertical-wall,
    # 45-degree peaked void. Floor is above the bed to preserve the original
    # underside access and first layer, merges into preexisting voids. Explicit
    # x transitions keep geometry local.
    assert all(a.x<b.x for a,b in zip(stations,stations[1:]))
    parts=[cq.Solid.makeLoft([section(a,floor),section(b,floor)],ruled=True) for a,b in zip(stations,stations[1:])]
    assert all(q.isValid() and len(q.Solids())==1 for q in parts)
    out=parts[0].fuse(*parts[1:]).clean()
    assert out.isValid() and len(out.Solids())==1
    return out

# Bounded alternative: battery void begins at Y=-73.5 over the center span.
# Grow roof from the connected left wall until it reaches that existing void;
# move peak outside the wall. Prevents the secondary lip of paired-roof trial.
RAMP_STATIONS=(Station(-14,-75.5,2.199,.8),Station(-11.25,-74.2,3.5,3.8),
               Station(-8.5,-73.4,4.3,4.8),Station(2.5,-73.4,4.3,4.8),
               Station(5.25,-74.2,3.5,3.8),Station(8,-75.5,2.199,.8))
