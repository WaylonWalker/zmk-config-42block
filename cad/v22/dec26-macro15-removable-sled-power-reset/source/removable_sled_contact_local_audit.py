"""Exact local intended female tail contact vs isolated adjacent contacts and
measured noncompression envelope factory lead entry, no empirical certification."""
from wire_geometry_helper import *
from narrow_merged import cut
D=D.parent/'removable-sled-harness';N=Path('../nrf-socket-sled/out-capture-gap-v2');M=Path('narrow-merged/complete');V=cq.Vector
metal=ld(N/'female-metal.step');r={'scope':'actual V2 mechanical contacts localized to intended female tail only; electrical continuity not verified','contacts':{}}
for n,x,y in [('B+',-28.38,-87.14),('B-',-43.62,-87.14),('RST',-28.38,-79.52),('GND',-28.38,-82.06)]:
 j=ld(D/f'{n}-bare-contact.step');a=intersect(j,metal);t=cq.Solid.makeCylinder(.625,1.3,V(x,y,11.35));o=cut(a,t).Volume();r['contacts'][n]={'actual_female_contact_mm3':a.Volume(),'contact_outside_intended_tail_solder_region_mm3':o,'contact_bounds':bbox(a)};print(n,r['contacts'][n],flush=True)
 assert o<1e-8 and a.Volume()>0
pack=ld(M/'measured-pack-REVIEW.step');guard=ld(M/'measured-clearance-REVIEW.step')
for n in ('battery-positive-feed','battery-negative-direct'):
 g=ld(D/f'{n}-guard.step');i=intersect(g,guard);r[n]={'actual_pouch_positive_wire_guard_overlap_mm3':overlap(g,pack),'measured_noncompression_envelope_guard_overlap_mm3':i.Volume(),'localized_overlap_bbox':bbox(i) if i.Volume()>1e-9 else None};print(n,r[n],flush=True)
(O if False else D/'local-contact-guard-audit.json').write_text(json.dumps(r,indent=2))
