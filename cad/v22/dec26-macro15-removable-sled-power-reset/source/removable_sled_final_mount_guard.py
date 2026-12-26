"""Independent actual newest native full M4-sled case power/reset guard replay."""
from wire_geometry_helper import *
D=D.parent/'removable-sled-harness';P=Path('../nrf-socket-sled/full-mount-successor');V=cq.Vector
body=ld(P/'case.step');crop=valid(intersect(body,cq.Solid.makeBox(92,36,13,V(-51,-91,0))),'actual newest M4-sled native front crop')
r={'scope':'actual latest native full M4-detachable-sled case, mechanical power/reset wire and nominal bare contact guard replay','source':'full-mount-successor/case.step','crop_bounds':bbox(crop),'wire_guards':{},'bare_contacts':{}}
for n in ['battery-positive-feed','switch-positive-return','battery-negative-direct','reset-RST','reset-GND']:
 r['wire_guards'][n]=overlap(crop,ld(D/f'{n}-guard.step'));print(n,r['wire_guards'][n],flush=True)
for n in ['B+','B-','RST','GND']:
 r['bare_contacts'][n]=overlap(crop,ld(D/f'{n}-bare-contact.step'));print(n,r['bare_contacts'][n],flush=True)
assert max(*r['wire_guards'].values(),*r['bare_contacts'].values())<1e-6
(D/'actual-full-mount-power-reset-guard.json').write_text(json.dumps(r,indent=2))
