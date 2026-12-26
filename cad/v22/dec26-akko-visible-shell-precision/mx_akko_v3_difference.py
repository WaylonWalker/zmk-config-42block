'''Visible-only precision successor: exact V2 vs V3 native BRep material differences.'''
from pathlib import Path
import cadquery as cq,json
R=Path(__file__).resolve().parent;A=R/'out/mx-akko-pro-v2';P=R/'out/mx-akko-pro-v3';v=lambda s:sum(q.Volume(1e-8) for q in s.Solids())
rows=[]
for p in sorted(P.glob('*.step')):
 if '-material-' in p.name or p.stem=='mx-measured-assembly':continue
 a=cq.importers.importStep(str(A/p.name)).val();b=cq.importers.importStep(str(p)).val();assert a.isValid() and b.isValid();c=a.cut(b);d=b.cut(a);bb=[b.BoundingBox().xlen,b.BoundingBox().ylen,b.BoundingBox().zlen];oldbb=[a.BoundingBox().xlen,a.BoundingBox().ylen,a.BoundingBox().zlen];r=dict(part=p.stem,old_volume_mm3=v(a),new_volume_mm3=v(b),removed_mm3=v(c),added_mm3=v(d),directions_valid=c.isValid() and d.isValid(),old_faces=len(a.Faces()),new_faces=len(b.Faces()),old_bbox_mm=oldbb,new_bbox_mm=bb);rows.append(r);print(r,flush=True)
 (P/'visible-precision-difference.json').write_text(json.dumps(dict(scope='separate V2 baseline and V3 visible-only precision positive, actual native directed differences, original negative unchanged',rows=rows),indent=2))
