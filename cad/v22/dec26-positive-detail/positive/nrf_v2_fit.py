from pathlib import Path
import cadquery as cq,json
R=Path(__file__).resolve().parent;S=R.parent
def load(p):q=cq.importers.importStep(str(p)).val();assert q.isValid(),p;return q
def volume(s):return sum(q.Volume() for q in s.Solids())
holder=load(S/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step')
tool=load(S/'right-controller/out-v3/controller-positioned.step')
rows=[]
for p in sorted((R/'out/nrf-v2-refined').glob('nrf-v2-installed-*.step')):
 q=load(p);r=dict(part=p.stem,holder_overlap_mm3=volume(holder.intersect(q)),outside_native_cavity_mm3=volume(q.cut(tool)))
 rows.append(r);print(r,flush=True)
(R/'out/nrf-v2-refined/fit-audit.json').write_text(json.dumps(rows,indent=2))
