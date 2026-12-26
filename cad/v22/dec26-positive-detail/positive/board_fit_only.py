from pathlib import Path
import cadquery as cq,json
R=Path(__file__).resolve().parent;S=R.parent
def load(p):
 s=cq.importers.importStep(str(p)).val();assert s.isValid();return s
def volume(s):return sum(x.Volume() for x in s.Solids())
h=load(S/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step')
tool=load(S/'right-controller/out-v3/controller-positioned.step')
out=R/'out';rows=[]
for typ in ['historical','holder-aligned']:
 for p in sorted(out.glob('nrf-'+typ+'-*.step')):
  q=load(p);ov=volume(h.intersect(q));outside=volume(q.cut(tool))
  row=dict(pose=typ,material=p.stem,holder_overlap_mm3=ov,outside_actual_tool_mm3=outside)
  print(row,flush=True);rows.append(row);(out/'nrf-holder-pose-audit.json').write_text(json.dumps(rows,indent=2))
