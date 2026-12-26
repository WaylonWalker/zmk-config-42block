"""Independent published source archive analytic cylinder endpoints, QC only.
No operative geometry from the reference; reports actual final route extents."""
import argparse,math,json
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--reference-cylinder-json',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True)
refs=json.loads(args.reference_cylinder_json.read_text()); rows=[]
for side in ['right','left']:
 c,s=math.cos(math.radians(-6 if side=='right' else 6)),math.sin(math.radians(-6 if side=='right' else 6))
 for f in refs['faces']:
  if f['body']!=side or abs(f['radius_mm']-1)>1e-5 or abs(f['start_mm'][2]-.9)>1e-5:continue
  def local(v):return [v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]]
  u,v=local(f['start_mm']),local(f['end_mm'])
  if abs(u[1]-v[1])<.001 and abs(u[0]-v[0])>15 and max(abs(u[0]),abs(v[0]))>130 and round(u[1],2) in [4,23,42]:rows.append(dict(side=side,source_face=f['face'],start_local=u,end_local=v,radius=f['radius_mm'],angular_span_deg=f['angular_span_deg'],source_sketch_untrimmed_terminal_x=173.2 if side=='right' else -176))
assert len(rows)==6
(args.out/'source-final-row-endpoint-axis-audit.json').write_text(json.dumps(dict(source='original analytic cylinder report, not used as geometry',rows=rows),indent=2));print(rows)
