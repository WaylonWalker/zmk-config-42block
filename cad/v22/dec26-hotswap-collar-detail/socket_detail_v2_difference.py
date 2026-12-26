'''Compare measured native and version detail positives, no source geometry donor; material changes intentional and auditable.'''
from pathlib import Path
import cadquery as cq,json
R=Path(__file__).resolve().parent;P=R/'out/socket-detail-v2';M=R/'out/socket-detail';v=lambda q:sum(s.Volume(1e-8) for s in q.Solids());rows=[]
for q in sorted(P.glob('*.step')):
 if '-material-' in q.name:continue
 a=cq.importers.importStep(str(M/q.name)).val();b=cq.importers.importStep(str(q)).val();assert a.isValid() and b.isValid()
 c=a.cut(b);d=b.cut(a);r=dict(part=q.stem,old_volume_mm3=v(a),new_volume_mm3=v(b),removed_mm3=v(c),added_mm3=v(d),old_valid=a.isValid(),new_valid=b.isValid(),difference_valid=c.isValid() and d.isValid(),old_faces=len(a.Faces()),new_faces=len(b.Faces()));rows.append(r);print(r,flush=True)
 (P/'detail-positive-difference.json').write_text(json.dumps(dict(scope='deliberate physical positive detail differences, both generated native, no change original or accepted cutter',parts=rows),indent=2))
