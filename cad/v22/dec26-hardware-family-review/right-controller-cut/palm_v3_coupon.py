from holder import *
from right_integrate import export_mesh
from pathlib import Path
import json
p=Path('palm-v3-proof');p.mkdir(exist_ok=True)
stock=valid(cq.importers.importStep('../porta-geometry/seam-proof/right-stock.step').val(),'native right stock')
clip=cq.Solid.makeBox(70,43,23,V(110,-82,0))
host=valid(stock.intersect(clip).clean(),'actual palm crop')
tool=positioned(cq.importers.importStep('holder-v3-True.step').val())
s=valid(host.cut(tool).clean(),'native holder cavity')
r=dict(status='actual source-native rounded palm stock crop, holder only, not full right or original imported',host_volume=host.Volume(),holder_removed=host.Volume()-s.Volume(),coupon_volume=s.Volume(),valid=s.isValid(),solids=len(s.Solids()))
r['mesh']=export_mesh(s,p,'palm-coupon')
(p/'palm-v3-proof.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
