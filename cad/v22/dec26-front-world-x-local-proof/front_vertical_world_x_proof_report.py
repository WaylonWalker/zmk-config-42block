"""Machine-readable aggregate of actual corrected source-local proof and independent guard."""
from pathlib import Path
import re,json,ast
p=Path('front-vertical-world-x-wall-inmemory-proof');log=Path('front-vertical-world-x-wall-inmemory.log').read_text()
guard=json.loads(Path('front-vertical-world-x-source-guard-proof/report.json').read_text())
m=re.search(r'WORLD X NATIVE PREDRILL (\d+) (\d+) ([0-9.e+-]+) ([0-9.e+-]+) ([0-9.e+-]+)',log);assert m
counts=[int(v) for v in m.groups()[:2]];positive=[float(v) for v in m.groups()[2:]]
fit=ast.literal_eval(re.search(r'WORLD X FIT (\{.*\})',log).group(1))
loss=float(re.search(r'cap loss ([0-9.e+-]+)',log).group(1))
walls=[[n,float(v)] for n,v in re.findall(r'wire wall (\S+) ([0-9.e+-]+)',log)]
extract=[[float(x),float(v)] for x,v in re.findall(r'WORLD X extraction ([0-9.e+-]+) ([0-9.e+-]+)',log)]
assert counts==[1,1] and max(positive)<1e-5 and loss<1e-5 and guard['cap_loss']<1e-5 and min(v for _,v in walls)>=.8 and min(v for _,v in guard['wire_wall'])>=.8 and len(extract)==8 and max(v for _,v in extract)<1e-5
assert max(fit['screw']+[fit['driver'],fit['heater'],fit['mating']])<1e-5
r=dict(cap_loss=loss,wire_wall=walls,fit=fit,extraction=extract,guard_missing=positive[:2],independent_source_witness=guard,source_native_solid_counts=counts,status='corrected actual local native fit and guard; source lower key guard, full native raw and physical tolerance/support remain separate')
(p/'report.json').write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
