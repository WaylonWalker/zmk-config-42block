"""Whole-native candidate experiment. Does not qualify as a replacement until
full independent comparison and strict topology pass. Rail web and retaining
core/junction blends are explicitly provisional. No original imports."""
import cadquery as cq
from seat_upper import build as upper
from pin_tools import build as pins
from socket_base import build as base
from socket_profile import build as socket
from wire_exit import build as wire
import sys
V=cq.Vector
def build():
    outer,core=socket()
    p=pins();s=base()
    def add(name,b):
        nonlocal s
        s=s.fuse(b).clean()
        assert s.isValid(),name
        print(name,len(s.Solids()),flush=True)
    add('outer socket',outer)
    add('upper seat',upper())
    for n,b in p.items():add(n,b)
    add('wire exit',wire())
    rail=cq.Workplane('XZ',origin=(0,10.79,0)).center(-9,4).ellipse(1,2).extrude(28.5).val()
    # Provisional native transition web; original is blended, not this final form.
    web=cq.Workplane('XY',origin=(0,0,2.05)).polyline([(-9.1,-1.71),(-7.3,0.79),(-7.3,5.49),(-9.1,7.99)]).close().extrude(1.5).val()
    add('provisional rail web',web);add('rail ellipse',rail)
    s=s.cut(core).clean()
    # Bore through original retaining center and truncated conical lead-in.
    c=cq.Solid.makeCylinder(1.5,2.95+6.66,V(0,0,-6.66)).fuse(cq.Solid.makeCone(1.5,1.1,.4,V(0,0,2.95))).clean()
    s=s.cut(c).clean()
    assert s.isValid() and len(s.Solids())==1
    return s
if __name__=='__main__':
    s=build();cq.exporters.export(s,sys.argv[1]);print('valid',s.isValid(),'volume',s.Volume(),flush=True)
