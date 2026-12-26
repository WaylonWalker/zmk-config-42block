'''Incremental actual 42 position native generation plus raw mesh and nozzle-width checks. Never accept partial failed key. Optional hold annotations intentionally omitted from print baseline, retained mapping.'''
import json,traceback,sys
from pathlib import Path
from native_legend_inlay_cached import generate_positions,R
from legend_audit import mesh_audit,width_screen
import argparse,re,subprocess,hashlib
a=argparse.ArgumentParser();a.add_argument('--font',default='Jost');a.add_argument('--font-kind',default='bold');a.add_argument('--font-file',type=Path,required=True);a.add_argument('positions',nargs='*',type=int);opts=a.parse_args();args=opts.positions or list(range(42));
file=str(opts.font_file.resolve());meta=json.loads(opts.font_file.with_suffix('.json').read_text());assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==meta['derived_font_sha256'];assert meta['source_font_sha256']=='91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b'
assert opts.font=='Jost';family='Jost (original contours normalized to nonoverlapping filled regions)';fontsha=meta['source_font_sha256']
entries=json.loads((R/'legends-map.json').read_text())['entries'];out=R/'inlay-all-cached'/re.sub(r'[^A-Za-z0-9]+','-',opts.font+'-'+opts.font_kind+'-vector-union');out.mkdir(exist_ok=True,parents=True)
dest=out/'batch-progress.json';records={}
if dest.exists():records=json.loads(dest.read_text())['positions']
for i in args:
 e=entries[i];p=out/f'{i:02}-{e["hand"]}-{e["cad_key"]:02}'
 try:
  print('POSITION',i,e['profile'],[l['printed'] for l in e['layers']],flush=True)
  generate_positions([i],font=opts.font,font_kind=opts.font_kind,outroot=out,font_path=file);r=json.loads((p/'inlay-audit.json').read_text());raw=[]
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
 dest.write_text(json.dumps(dict(total=42,positions=records,font=dict(requested=opts.font,kind=opts.font_kind,resolved_family=family,source_font_sha256=fontsha,derived_font_sha256=meta['derived_font_sha256'],normalization=meta['method']),scope='source layers0,1,2 actual native per-key geometry; hold notes omitted from manufacturing, full mapping retained'),indent=2))
