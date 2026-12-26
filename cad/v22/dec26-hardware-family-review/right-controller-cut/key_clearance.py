"""Native controller keepout vs actual V9a generated key tooling and exact layout."""
import sys,json
from pathlib import Path
import cadquery as cq
P=Path('../porta-geometry').resolve();sys.path.insert(0,str(P))
from layout_exact import build as layout
from holder import positioned
h=positioned(cq.importers.importStep('holder-v2-True.step').val())
t=cq.importers.importStep(str(P/'lower-v9a/generated-native-negative.step')).val()
rows=[]
def bbox(s):
 b=s.BoundingBox();return (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)
def gap(a,b):
 return max(a[0]-b[1],b[0]-a[1],a[2]-b[3],b[2]-a[3],a[4]-b[5],b[4]-a[5])
a=bbox(h)
for i,k in enumerate(layout(),1):
 q=t.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0));b=bbox(q);g=gap(a,b)
 overlap=0 if g>1e-6 else h.intersect(q).Volume()
 rows.append(dict(key=i,bounds=b,bbox_gap_at_least_mm=g,overlap_mm3=overlap))
print('min bbox gap',min(r['bbox_gap_at_least_mm'] for r in rows),'max overlap',max(r['overlap_mm3'] for r in rows),flush=True)
Path('key-clearance.json').write_text(json.dumps(dict(controller_bounds=a,keys=rows,min_bbox_gap_mm=min(r['bbox_gap_at_least_mm'] for r in rows),max_overlap_mm3=max(r['overlap_mm3'] for r in rows)),indent=2))
