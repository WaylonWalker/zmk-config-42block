"""Validate exact firmware/color inventory and independent untouched raw meshes."""
import argparse,hashlib,json,sys
from pathlib import Path
from native_legend_icons_extended import OVERRIDE_POSITIONS,install
import native_legend_icons as old
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    a=argparse.ArgumentParser();a.add_argument('--source',type=Path,nargs='+',required=True)
    a.add_argument('--validator',type=Path,required=True);a.add_argument('--positions',type=int,nargs='+',default=list(OVERRIDE_POSITIONS))
    a.add_argument('--out',type=Path,required=True);u=a.parse_args()
    sys.path.insert(0,str(u.validator.resolve()));from raw_check import audit
    install();m=Path(__file__).with_name('legends-map.json');mapping=json.loads(m.read_text())['entries']
    alias={'L Shift':'LShft','R Shift':'RShft','L Ctrl':'LCtrl','R Ctrl':'RCtrl','L Alt':'LAlt','R Alt':'RAlt'}
    result=[]
    for i in sorted(u.positions):
        e=mapping[i];dirs=[r/f'{i:02}-{e["hand"]}-{e["cad_key"]:02}' for r in u.source]
        dirs=[d for d in dirs if (d/'native-icon-raw-audit.json').is_file()];assert len(dirs)==1,('missing or duplicate',i)
        d=dirs[0];raw=d/'native-icon-raw-audit.json';inlay=d/'inlay-audit.json';r=json.loads(raw.read_text());p=json.loads(inlay.read_text())
        labels=[v['printed']for v in e['layers']];assert r['position']==i and r['firmware_labels']==labels and r['profile']==e['profile']
        assert r['status']=='native_icon_material_raw_pass' and p['base_valid'] and p['base_solid_count']==1
        assert max(p['base_legend_overlap_mm3']+p['legend_outside_original_cap_mm3'])<1e-6
        assert max(r['exact_material_reassembled_difference_mm3'])<1e-7
        expected=[(c,alias.get(l,l))for c,l in zip(('ivory','teal','amber'),labels) if l is not None]
        assert [(x['legend']['color'],x['legend']['text'])for x in p['legends']]==expected
        filenames={'cap-with-inlay-recess.stl':1};needed=[]
        for j,(c,l) in enumerate(expected):
            n=f'{c}-legend-{j}.stl';filenames[n]=p['legends'][j]['expected_font_solids']
            if l in old.ICONS:needed.append(n)
        assert set(needed)==set(r['native_icons']) and bool(needed)==(i in OVERRIDE_POSITIONS)
        assert set(filenames)=={f.name for f in d.glob('*.stl')}=={x['file'] for x in r['raw']}
        pc={x['file']:x for x in r['individual_components']}
        assert all(pc[n]['pass_each']['0.4'] and pc[n]['pass_each']['0.2'] for n in needed)
        verified=[]
        for name,n in filenames.items():
            v=audit(d/name,n);assert v['passed'] and v['sha256']==sha(d/name),(i,name,v)
            verified.append({'file':name,'expected_components':n,'independent':v})
        result.append(dict(position=i,profile=e['profile'],labels=labels,icons=r['native_icon_specs'],raw=verified,
             exact_material_difference_mm3=r['exact_material_reassembled_difference_mm3'],projected_per_component=pc,
             source_raw_audit_sha256=sha(raw),source_inlay_audit_sha256=sha(inlay)))
        print('INDEPENDENT PASS',i,len(verified),flush=True)
    assert len(set(u.positions))==len(result)
    u.out.write_text(json.dumps(dict(scope='native CAD partition and unchanged binary STL independent audit; no physical fit, slicer or global crossing certification',positions=result,positions_count=len(result),expected_positions=sorted(u.positions),all_42=set(u.positions)==set(range(42)),mapped_override_positions=list(OVERRIDE_POSITIONS),map_sha256=sha(m),original_font_sha256=old.SOURCE_FONT_SHA,normalized_font_sha256=old.DERIVED_FONT_SHA),indent=2)+'\n')
if __name__=='__main__':main()
