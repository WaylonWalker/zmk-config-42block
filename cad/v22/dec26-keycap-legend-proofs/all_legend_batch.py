'''Incremental actual 42 position native generation plus raw mesh and nozzle-width checks. Never accept partial failed key. Optional hold annotations intentionally omitted from print baseline, retained mapping.'''
import json,traceback,sys
from pathlib import Path
from native_legend_inlay import generate_positions,R
from legend_audit import mesh_audit,width_screen
entries=json.loads((R/'legends-map.json').read_text())['entries'];out=R/'inlay-all';out.mkdir(exist_ok=True)
dest=out/'batch-progress.json';args=[int(x) for x in sys.argv[1:]] or list(range(42));records={}
if dest.exists():records=json.loads(dest.read_text())['positions']
for i in args:
 e=entries[i];p=out/f'{i:02}-{e["hand"]}-{e["cad_key"]:02}'
 try:
  print('POSITION',i,e['profile'],[l['printed'] for l in e['layers']],flush=True)
  generate_positions([i]);r=json.loads((p/'inlay-audit.json').read_text());raw=[]
  expected={'cap-with-inlay-recess.stl':1}
  for j,k in enumerate(r['legends']):expected[f'{k["legend"]["color"]}-legend-{j}.stl']=k['expected_font_solids']
  for fn,n in expected.items():
   a=mesh_audit(p/fn);a.update(file=fn,expected_components=n,component_count_pass=a['connected_components']==n,raw_closed_topology_no_faults=not any(a[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges')));raw.append(a)
  assert all(a['raw_closed_topology_no_faults'] and a['component_count_pass'] for a in raw),('raw geometry gate failed',raw)
  widths=[width_screen(p/fn) for fn in expected if 'legend' in fn]
  w={str(n):all(s['before_components']==s['after_components'] for x in widths for s in x['nozzle_screens'] if s['nozzle_mm']==n) for n in [.4,.2]}
  report=dict(position=i,status='native_material_and_raw_pass',raw=raw,projected_stroke=widths,projected_nozzle_components_preserved=w,nozzle_limit='projected screen only, not extrusion/slicer certification; optional hold notes not manufactured',rendered_layers=[l['printed'] for l in e['layers']])
  (p/'native-raw-audit.json').write_text(json.dumps(report,indent=2));records[str(i)]={k:v for k,v in report.items() if k not in ('raw','projected_stroke')};print('PASS',i,w,flush=True)
 except Exception as ex:
  traceback.print_exc();records[str(i)]=dict(position=i,status='rejected',reason=repr(ex));print('REJECT',i,repr(ex),flush=True)
 dest.write_text(json.dumps(dict(total=42,positions=records,scope='source layers0,1,2 actual native per-key geometry; hold notes omitted from manufacturing, full mapping retained'),indent=2))
