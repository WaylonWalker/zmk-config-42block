import json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1]
# Check the section geometry connectivity graph. Overlap between adjacent layers is necessary but not a Sculta boolean check.
from shapely.geometry import Polygon
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
profiles=json.loads((p/'layout'/'section-profiles.json').read_text()); report=json.loads((p/'generated'/'section-report.json').read_text())
for r in report:
 layers=profiles[r['part']]; k=0; pp=[];ids=[];edges=[];prev=None
 for layer in layers:
  polys=[Polygon(a['outer'],a['holes']) for a in layer['polygons']];ix=list(range(k,k+len(polys)));k+=len(polys)
  if prev:
   old,ox=prev
   for i,a in zip(ox,old):
    for j,b in zip(ix,polys):
     if a.intersects(b) and a.intersection(b).area>1e-6:edges.append((i,j));edges.append((j,i))
  prev=(polys,ix)
 graph=coo_matrix((np.ones(len(edges)),([a for a,b in edges],[b for a,b in edges])),shape=(k,k)).tocsr();count,labels=connected_components(graph,directed=False);r['section_graph_connected_components']=int(count);r['section_graph_component_sizes']=sorted([int(x) for x in np.bincount(labels)],reverse=True)
 # Detect degenerate rings after serialization roundoff.
 r['invalid_rounded_profiles']=sum(not Polygon(np.round(a['outer'],5),[np.round(h,5) for h in a['holes']]).is_valid for l in layers for a in l['polygons'])
(p/'generated'/'section-report.json').write_text(json.dumps(report,indent=2));print([(r['part'],r['section_graph_connected_components'],r['invalid_rounded_profiles']) for r in report])
