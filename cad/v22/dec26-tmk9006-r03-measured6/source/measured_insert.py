"""Independent owner-measured M4 heat-set insert envelope, not thread/knurl cert.
Known: actual 6.00 overall axial length and 6.01 observed maximum OD.
Other band measurements provisional, not used for load-bearing clearance guard.
No photo geometry imported. Millimetres.
"""
import cadquery as cq
from dataclasses import dataclass,asdict
from pathlib import Path
import math,json
V=cq.Vector
@dataclass(frozen=True)
class MeasuredInsert:
 length:float=6.00
 max_od:float=6.01
 other_band_od:float=5.87
 lead_od:float=5.16
 combined_knurl_span:float=4.44
 first_knurl_band:float=1.85
 observed_partial_band:float=1.55
 observed_partial_span:float=3.24
 internal_minor_read:float=3.39
 internal_entry_read:float=4.24
 screw_major:float=4.0
 # Unconfirmed indicative axial taper depth based on 45° assumption:
 # only visual positive, not an actual thread contact/fit guard.
 indicative_entry_depth:float=.425
 @property
 def indicative_lead_length(self):return self.length-self.combined_knurl_span
def solid(q):assert q.isValid() and len(q.Solids())==1;return q
def cylinder(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(0,0,z0))
def conservative_envelope(p=MeasuredInsert()):
 """Full measured maximum envelope; not a pilot hole recommendation."""
 return cylinder(p.max_od/2,0,p.length)
def indicative_positive(p=MeasuredInsert()):
 """Smooth stepped outer visualization only; assignments of band locations
 provisional, no helical knurl. Internal minor/entry not certified thread."""
 points=[(0,0),(p.max_od/2,0),(p.max_od/2,p.first_knurl_band),(p.other_band_od/2,p.first_knurl_band),(p.other_band_od/2,p.combined_knurl_span),(p.lead_od/2,p.combined_knurl_span),(p.lead_od/2,p.length),(0,p.length)]
 outer=solid(cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val())
 r=p.internal_minor_read/2;R=p.internal_entry_read/2
 tool=cylinder(r,-.1,p.length+.1).fuse(cq.Solid.makeCone(R,r,p.indicative_entry_depth,V(0,0,0))).clean()
 return solid(outer.cut(tool).clean())
def probable_lead_envelope(p=MeasuredInsert()):
 return cylinder(p.lead_od/2,p.combined_knurl_span,p.length)
def placed(q,seat,axis):
 n=axis.normalized();up=V(0,0,1);a=up.getAngle(n)
 if abs(a)>1e-9:
  v=up.cross(n);v=V(1,0,0) if v.Length<1e-9 else v
  q=q.rotate((0,0,0),v,math.degrees(a))
 return q.translate(seat)
def main():
 p=MeasuredInsert();o=Path('insert-proof');o.mkdir(exist_ok=True)
 for k,q in [('measured-conservative-max-envelope',conservative_envelope(p)),('measured-indicative-stepped-positive',indicative_positive(p))]:
  cq.exporters.export(q,str(o/(k+'.step')));q.exportStl(str(o/(k+'.stl')),.015,.08,relative=False)
 r=dict(measured=asdict(p),scope='owner physical caliper measurement read-only: 6.00 axial and 6.01 observed OD high confidence; other OD/partial/internal readings provisional; no certified tolerance or exact knurl/thread',lead_length_inferred_mm=p.indicative_lead_length,full_envelope_volume_mm3=conservative_envelope(p).Volume(),indicative_positive_volume_mm3=indicative_positive(p).Volume())
 (o/'audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
if __name__=='__main__':main()
