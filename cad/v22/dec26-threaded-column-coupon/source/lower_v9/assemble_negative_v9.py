"""Whole-native candidate experiment. Does not qualify as a replacement until
full independent comparison and strict topology pass. Rail web and retaining
core/junction blends are explicitly provisional. No original imports."""
from serial_ops import fuse,cut,intersect
import cadquery as cq
from seat_upper import build as upper
from pin_tools import build as pins
from socket_base import build as base
from socket_profile import build as socket
from wire_exit import build as wire
from rail_web_v9 import build as rail_web, Rail
from socket_junctions_v5 import build_outer_blend, build_inner_blend, build_pad, Junctions
import sys
V=cq.Vector
def build(rail_parameters=Rail(),junctions=Junctions(),marker_diameter=.05):
    assert marker_diameter==.05, 'Original topology-only marker must remain 0.05 mm'
    outer,_=socket(); core=build_inner_blend(j=junctions)
    # Source Sketch 10 (diameter .05) creates a real through-shoulder
    # connection between retained cavity material and the surrounding case.
    # World center derived from the original reference's analytic marker
    # axis. The cylinder is unioned into the cutting core BEFORE subtraction,
    # preserving proper feature chronology and eliminating coincident end faces.
    marker=cq.Solid.makeCylinder(marker_diameter/2,.5,V(-.635,3.81,2.2))
    core=fuse(core,marker).clean()
    assert core.isValid() and len(core.Solids())==1
    p=pins();s=base()
    def add(name,b):
        nonlocal s
        s=fuse(s,b).clean()
        assert s.isValid(),name
        print(name,len(s.Solids()),flush=True)
    add('outer socket',outer)
    add('native socket junction fillets', build_outer_blend(j=junctions))
    add('upper seat',upper())
    for n,b in p.items():add(n,b)
    add('left contact pad',build_pad(-3.81,2.54,-1,j=junctions))
    add('right contact pad',build_pad(2.54,5.08,1,j=junctions))
    add('wire exit',wire())
    rail,lower,transition=rail_web(rail_parameters)
    add('native lower reinforcing loft',lower)
    add('native tapered upper gusset',transition)
    s=cut(s,core).clean()
    # Bore through original retaining center and truncated conical lead-in.
    c=fuse(cq.Solid.makeCylinder(1.5,2.95+6.66,V(0,0,-6.66)),cq.Solid.makeCone(1.5,1.1,.4,V(0,0,2.95))).clean()
    s=cut(s,c).clean()
    # Sketch 19 / Extrude 14 occur AFTER center and socket cavity cuts in
    # the original feature history. The true elliptical rail protrudes
    # into the inner retaining core; adding it before subtracting the
    # core incorrectly erased that exposed rail surface.
    add('rail ellipse (original feature chronology)',rail)
    assert s.isValid() and len(s.Solids())==1
    return s
if __name__=='__main__':
    s=build();cq.exporters.export(s,sys.argv[1]);print('valid',s.isValid(),'volume',s.Volume(),flush=True)
