"""Actual accepted native Jost color bodies only. Strictly reject any missing glyph; incomplete arrays require explicit opt-in. No projected text or substituted caps."""
import argparse,json,math
from pathlib import Path
from build_scene import digest,stl_check,R
JOST='91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b'
DERIVED='1389daff567516dab23498702718d8377b13a86c15cc061fb7722b393dc9dd42'
PALETTE={'base':[44,54,64],'ivory':[239,231,210],'teal':[61,196,184],'amber':[245,174,58]}

def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=R);a.add_argument('--out',type=Path,required=True);a.add_argument('--allow-partial',action='store_true');a.add_argument('--gallery',action='store_true');a.add_argument('--camera',choices=['iso','top'],default='top');args=a.parse_args()
 root=args.root.resolve();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True);base=root/'keycap-legends';batch=base/'inlay-all-cached/Jost-bold-vector-union';mapp=base/'legends-map.json';layoutp=root/'configurator/full-native-42-studio/cap-layout.json'
 mapping=json.loads(mapp.read_text());layout=json.loads(layoutp.read_text());b=json.loads((batch/'batch-progress.json').read_text());f=b['font'];assert f['source_font_sha256']==JOST and f['derived_font_sha256']==DERIVED and f['requested']=='Jost' and f['kind']=='bold','not approved native Jost'
 rows={x['position']:x for x in mapping['entries']};poses={(x['hand'],x['key']):x for x in layout['placements']};assert len(rows)==len(poses)==42
 accepted={int(p):x for p,x in b['positions'].items() if x['status']=='native_material_and_raw_pass'}
 if len(accepted)!=42 and not args.allow_partial:raise ValueError(f'only {len(accepted)} / 42 native Jost positions approved; explicit --allow-partial required')
 if not accepted:raise ValueError('no accepted native Jost parts')
 def pin(p):
  p=p.resolve();assert root in p.parents;return {'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':digest(p)}
 snap={'schema_version':1,'status':'immutable snapshot of only accepted actual native inlay source parts','font':f,'mapping':pin(mapp),'layout':pin(layoutp),'positions':{},'accepted_count':len(accepted)}
 inst=[]
 for j,(idx,aud) in enumerate(sorted(accepted.items())):
  k=rows[idx];p=poses[k['hand'],k['cad_key']];assert p['profile']==k['profile'] and max(abs(p['x']-k['x']),abs(p['y']-k['y']),abs(p['rotation']-k['yaw']))<1e-8
  d=batch/f"{idx:02}-{k['hand']}-{k['cad_key']:02}";mp=d/'inlay-audit.json';rp=d/'native-raw-audit.json';m=json.loads(mp.read_text());r=json.loads(rp.read_text());assert r['position']==idx and r['status']==aud['status'] and m['profile']==k['profile'];assert m['settings']['font']=='Jost' and m['settings']['font_path']=='Jost_700Bold-vector-union.ttf';assert m['base_valid'] and m['base_solid_count']==1 and not any(m['base_legend_overlap_mm3']) and not any(m['legend_outside_original_cap_mm3'])
  wanted=[x['printed'] for x in k['layers']];assert r['rendered_layers']==aud['rendered_layers']==wanted,(idx,r['rendered_layers'],wanted)
  # Exact expected actual color group files, not text drawn over a base proxy.
  files={'cap-with-inlay-recess.stl':'base'}
  # Native generator emits contiguous file indices after transparent layers are omitted; color remains original layer semantics.
  present=[(i,text) for i,text in enumerate(wanted) if text is not None]
  assert len(m['legends'])==len(present)
  for j,(i,text) in enumerate(present):
   c=['ivory','teal','amber'][i];assert m['legends'][j]['legend']['color']==c,(idx,i,c)
   files[f'{c}-legend-{j}.stl']=c
  raw={x['file']:x for x in r['raw']};assert set(raw)==set(files),(idx,raw.keys(),files.keys())
  ev=[pin(mp),pin(rp),pin(mapp),pin(layoutp)]
  entries=[]
  for name,color in files.items():
   x=raw[name];assert x['component_count_pass'] and x['raw_closed_topology_no_faults'] and not any(x[z] for z in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'))
   mesh=d/name;info=stl_check(mesh);assert info['triangles']==x['triangles']
   if args.gallery:
    cols=min(5,len(accepted));t=[(j%cols-(cols-1)/2)*23, -(j//cols)*23,0];rot=[0,0,0]
   else:t=[p['x'],p['y'],0];rot=[0,0,p['rotation']]
   e={'id':f'native-jost-{idx:02}-{color}','label':f"{idx:02} {str(wanted)} {color}",'role':'legend-cap','source':pin(mesh),'evidence':ev,'mesh_file':str(mesh),'mesh_info':info,'scope':'actual accepted native conformal inlay geometry, exact source layer mapping, no physical print or mount fit cert','status':'verified-raw-native','frame':'local','pose_class':'nominal_layout' if not args.gallery else 'gallery_centered','translation_mm':t,'rotation_xyz_deg':rot,'explode_mm':[0,0,0],'rgb':PALETTE[color],'material':'plastic'}
   entries.append(e['source']);inst.append(e)
  snap['positions'][str(idx)]={'hand':k['hand'],'cad_key':k['cad_key'],'profile':k['profile'],'rendered_layers':wanted,'source_files':entries,'evidence':ev}
 registry=out/'native-legend-snapshot.json';registry.write_text(json.dumps(snap,indent=2))
 scope=f"Actual native Jost Bold inlaid color solids: {len(accepted)}/42 raw/material accepted positions, {'gallery independent' if args.gallery else 'exact source original42 XY/yaw cap-only'}; absent positions not replaced. No body, assembled fit or physical slicer cert."
 scene={'schema_version':1,'mode':'native-legend-gallery' if args.gallery else 'native-legend-layout','variant':'joined-original42','scope':scope,'assembly_fit_certified':False,'native_assembly_geometry_verified_by_source_release':False,'release_missing':[] if len(accepted)==42 else [f'{42-len(accepted)} positions pending native acceptance'],'camera':args.camera,'source_root':str(root),'catalog_sha256':digest(registry),'instance_count':len(inst),'actual_asset_count':len(inst),'unique_mesh_count':len(inst),'triangles_instances':sum(x['mesh_info']['triangles'] for x in inst),'instances':inst,'registry':str(registry),'warnings':['No projected glyphs or substituted caps, no fit claim.']}
 (out/'scene.json').write_text(json.dumps(scene,indent=2));print(scope)
if __name__=='__main__':main()
