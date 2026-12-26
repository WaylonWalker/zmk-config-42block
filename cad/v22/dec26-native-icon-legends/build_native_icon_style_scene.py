"""Optional native icon legend style renderer. Replace only actual accepted icon-bearing keys from actual source map; never silently substitute text for missing icon. Default complete42; explicit partial review available."""
import argparse,json,subprocess,sys
from pathlib import Path
from build_scene import R,digest,stl_check
from build_native_legend_scene import PALETTE,JOST,DERIVED
ICONS={'Bksp','Backspace','Tab','LAlt','RAlt','L Alt','R Alt','Alt','Esc','Escape'}
def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=R);a.add_argument('--out',type=Path,required=True);a.add_argument('--allow-partial',action='store_true');a.add_argument('--gallery',action='store_true');a.add_argument('--comparison',action='store_true');a.add_argument('--positions',nargs='*',type=int);u=a.parse_args();root=u.root.resolve();out=u.out.resolve();out.mkdir(parents=True,exist_ok=True)
 mapp=root/'keycap-legends/legends-map.json';layoutp=root/'configurator/full-native-42-studio/cap-layout.json';mapping=json.loads(mapp.read_text());rows={x['position']:x for x in mapping['entries']};poses={(x['hand'],x['key']):x for x in json.loads(layoutp.read_text())['placements']}
 needed={i for i,k in rows.items()if any(l['printed'] in ICONS for l in k['layers'])};wanted=set(u.positions or range(42));assert wanted<=set(rows)
 text_out=out/'text-snapshot';subprocess.run([sys.executable,str(Path(__file__).with_name('build_native_legend_scene.py')),'--root',str(root),'--out',str(text_out),'--allow-partial'],check=True)
 text=json.loads((text_out/'scene.json').read_text());text_registry=json.loads((text_out/'native-legend-snapshot.json').read_text());text_group={}
 for x in text['instances']:
  i=int(x['id'].split('-')[2]);text_group.setdefault(i,[]).append(x)
 def pin(p):p=p.resolve();assert root in p.parents;return dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=digest(p))
 source=root/'keycap-legends/icon-native/Jost-bold-icons';batch=json.loads((source/'batch-progress.json').read_text());assert batch['style']=='custom-native-icons' and batch['source_font_sha256']==JOST and batch['derived_font_sha256']==DERIVED
 icon_groups={};icon_evidence={}
 for i in needed&wanted:
  b=batch['positions'].get(str(i),{})
  if b.get('status')!='native_icon_material_raw_pass':continue
  k=rows[i];p=poses[k['hand'],k['cad_key']];assert p['profile']==k['profile'] and max(abs(p['x']-k['x']),abs(p['y']-k['y']),abs(p['rotation']-k['yaw']))<1e-8
  d=source/f'{i:02}-{k["hand"]}-{k["cad_key"]:02}';au=d/'native-icon-raw-audit.json';ina=d/'inlay-audit.json';r=json.loads(au.read_text());material=json.loads(ina.read_text());labels=[l['printed']for l in k['layers']]
  assert r['position']==i and r['status']==b['status'] and r['firmware_labels']==labels and r['profile']==k['profile'] and max(r['exact_material_reassembled_difference_mm3'])<1e-7
  # Actual raw icon source style covers exactly every recognized printed layer on this cap; text stays actual Jost for other layers.
  expected={'cap-with-inlay-recess.stl':'base'};expected_icons=[]
  for j,t in enumerate(x for x in labels if x is not None):
   # Root generator emits nonempty actual layer0 then actual layers in order, with actual color role names from inlay-audit.
   l=material['legends'][j]['legend'];f=f'{l["color"]}-legend-{j}.stl';expected[f]=l['color']
   if l['text']in ICONS:expected_icons.append(f)
  assert set(expected_icons)==set(r['native_icons'])
  raw={x['file']:x for x in r['raw']};assert set(raw)==set(expected)
  ev=[pin(au),pin(ina),pin(mapp),pin(layoutp)];group=[]
  for f,c in expected.items():
   q=raw[f];assert q['connected_components']==q['expected_components'] and not any(q[z]for z in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'))
   path=d/f;info=stl_check(path);assert info['triangles']==q['triangles']
   group.append(dict(id=f'native-icon-jost-{i:02}-{c}',label=f'{i:02} {labels} {c}',role='legend-cap',source=pin(path),evidence=ev,mesh_file=str(path),mesh_info=info,scope='actual native parametric icon + real Jost conformal inlay, exact original keymap semantics, no projection',status='verified-raw-native',frame='local',pose_class='nominal_layout',translation_mm=[p['x'],p['y'],0],rotation_xyz_deg=[0,0,p['rotation']],explode_mm=[0,0,0],rgb=PALETTE[c],material='plastic'))
  icon_groups[i]=group;icon_evidence[str(i)]=dict(firmware_labels=labels,source_files=[x['source']for x in group],evidence=ev)
 groups={i:(icon_groups.get(i)if i in needed else text_group.get(i))for i in wanted};accepted={i:g for i,g in groups.items()if g}
 if u.comparison:
  assert wanted<=needed,'comparison only actual custom icon positions';accepted={i:g for i,g in accepted.items()if i in text_group}
 if len(accepted)!=len(wanted) and not u.allow_partial:raise ValueError(f'actual icon style only {len(accepted)}/{len(wanted)} requested positions accepted; missing icons never replaced by text')
 if not accepted:raise ValueError('no actual icon style accepted positions')
 inst=[]
 for j,(i,g) in enumerate(sorted(accepted.items())):
  if u.comparison:
   for row,group in [(0,text_group[i]),(1,g)]:
    for x in group:
     z=dict(x);z['translation_mm']=[(j-(len(accepted)-1)/2)*23,12-row*24,0];z['rotation_xyz_deg']=[0,0,0];z['pose_class']='gallery_centered';inst.append(z)
  elif u.gallery:
   cols=min(5,len(accepted))
   for x in g:
    z=dict(x);z['translation_mm']=[(j%cols-(cols-1)/2)*23,-(j//cols)*23,0];z['rotation_xyz_deg']=[0,0,0];z['pose_class']='gallery_centered';inst.append(z)
  else:inst.extend(g)
 snap=dict(style='optional actual native icons',source_font_sha256=JOST,derived_font_sha256=DERIVED,source_mapping=pin(mapp),layout=pin(layoutp),accepted_positions=sorted(accepted),required_icon_positions=sorted(needed),icon_evidence=icon_evidence,text_source_snapshot=text_registry,comparison=u.comparison)
 reg=out/'native-icon-style-snapshot.json';reg.write_text(json.dumps(snap,indent=2))
 scope=f'Actual native optional icon style, {len(accepted)}/{len(wanted)} requested positions; original firmware meaning preserved. No text substituted for a missing native icon; physical print/fit unverified.'
 scene=dict(schema_version=1,mode='native-icon-comparison'if u.comparison else'native-icon-style',variant='joined-original42',scope=scope,assembly_fit_certified=False,native_assembly_geometry_verified_by_source_release=False,camera='top',source_root=str(root),catalog_sha256=digest(reg),registry=str(reg),instances=inst,instance_count=len(inst),actual_asset_count=len(inst),unique_mesh_count=len({x['mesh_file']for x in inst}),triangles_instances=sum(x['mesh_info']['triangles']for x in inst),release_missing=sorted(wanted-set(accepted)),warnings=['actual native CAD only'])
 (out/'scene.json').write_text(json.dumps(scene,indent=2));print(scope)
if __name__=='__main__':main()
