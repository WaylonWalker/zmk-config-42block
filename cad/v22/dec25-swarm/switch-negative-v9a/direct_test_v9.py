import cadquery as cq,sys
from assemble_negative_v9 import build
from serial_ops import cut
d=float(sys.argv[1])
s=build(marker_diameter=d)
blank=cq.Solid.makeBox(30,32,16.74,cq.Vector(-15,-16,-6.64))
c=cut(blank,s); print('raw direct',d,'valid',c.isValid(),len(c.Solids()),'volume',c.Volume(),flush=True)
assert c.isValid() and len(c.Solids())==1 and 2680<blank.Volume()-c.Volume()<2690
cq.exporters.export(s,'negative-'+str(d)+'.step')
cq.exporters.export(c,'coupon-'+str(d)+'.step')
c.exportStl('coupon-'+str(d)+'.stl',.025,.1)
