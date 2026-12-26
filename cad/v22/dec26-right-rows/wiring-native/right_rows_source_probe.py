"""Independent original-mesh section evidence for repeated source mouth reliefs
and measured final cylinder endpoint geometry; never an operative CAD input."""
from source_junction_probe import xs,load_original
from pathlib import Path
import argparse
import json,numpy as np
a=argparse.ArgumentParser();a.add_argument('--reference-stl',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True);load_original(args.reference_stl);rows=[]
for row,end in [(2,179.72),(1,175.489492811491),(0,173.2)]:
 mouth=[]
 for y in [48.8,49.5,51,52.394213,54,55.4]:
  for z in [.005,.015,.03,.05,.075,.1,.15,.25,.5]:
   yy=y+(row-2)*19; a=xs(yy,z);material=bool(np.searchsorted(a,134.6229384)%2);mouth.append(dict(y=yy,z=z,original_material=material))
 terminal=[]
 for dy in [-.6,-.3,0,.3,.6]:
  for z in [.3,.7,.9,1.1,1.5]:
   y=row*19+4+dy+.000173;a=xs(y,z);terminal.append(dict(y=y,z=z,outline_x_near_endpoint=[x for x in a if end-3<x<end+3],point_inside_before=bool(np.searchsorted(a,end-.25)%2),point_inside_after=bool(np.searchsorted(a,end+.25)%2)))
 rows.append(dict(row=row,analytic_endpoint_local_x=end,mouth_samples=mouth,original_material_count_at_web=sum(x['original_material'] for x in mouth),source_terminal_samples=terminal))
(out/'right-rows-original-mouth-endpoint-probe.json').write_text(json.dumps(rows,indent=2));print([(r['row'],r['original_material_count_at_web'],sum(x['point_inside_before'] for x in r['source_terminal_samples']),sum(x['point_inside_after'] for x in r['source_terminal_samples'])) for r in rows])
