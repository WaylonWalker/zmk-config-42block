from dataclasses import replace
from assemble_negative_v9 import build,Rail
from serial_ops import cut
import cadquery as cq
b=cq.Solid.makeBox(30,32,16.74,cq.Vector(-15,-16,-6.64))
for label,p in [('nominal',Rail()),('knee ratio .51 to .53',replace(Rail(),knee_start_ratio=.53)),('lower chamfer 1.5 to 1.6',replace(Rail(),lower_chamfer=1.6))]:
 s=build(rail_parameters=p)
 c=cut(b,s)
 print(label,'valid cutter',s.isValid(),len(s.Solids()),'volume',s.Volume(),'valid direct coupon',c.isValid(),len(c.Solids()),'volume',c.Volume(),flush=True)
 assert s.isValid() and len(s.Solids())==1 and c.isValid() and len(c.Solids())==1
