"""Stream full source-verified inlay plates into generic 3MF, with no mesh edits.
Accepted text base + explicit native symbol overrides; no missing override fallback.
"""
from pathlib import Path
import argparse,json,struct,hashlib,zipfile,xml.etree.ElementTree as E
from xml.sax.saxutils import quoteattr
from build_color_fit_plate import NS,Q,COLORS,COLOR_KEYS,DEF_NAMES,REL,CTYPE,read_stl,f32str

def lookup(source):
    d={int(p.name.split('-',1)[0]):p for p in source.iterdir() if p.is_dir() and p.name.split('-',1)[0].isdigit()}
    assert len(d)==len(set(d)),source
    return d

def accepted(p):
    icon=p/'native-icon-raw-audit.json';raw=p/'native-raw-audit.json'
    a=json.loads((icon if icon.exists() else raw).read_text());m=json.loads((p/'inlay-audit.json').read_text())
    if icon.exists():
        assert a['exact_material_reassembled_difference_mm3']==[0,0],p
    else:
        assert m['base_valid'] and m['base_solid_count']==1,p
        assert all(x==0 for x in m['base_legend_overlap_mm3']+m['legend_outside_original_cap_mm3']),p
        # Source generator uses residual <.01 with integration epsilon1e-8; actual 42 residuals <.0004. Enforce tighter digitized audit bound.
        assert abs(m['volume_conservation_residual_mm3'])<.001,p
    checks={r['file']:r for r in a['raw']}
    for r in checks.values():
        assert r['connected_components']==r['expected_components'],p
        assert all(r[k]==0 for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges')),p
    return checks,a,m

def emit(z,txt):z.write(txt.encode())
def build(path,selection,prefix):
    entries=[];object_id=2;src_by_id={};build_items=[]
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,allowZip64=True) as z:
        z.writestr('[Content_Types].xml',CTYPE);z.writestr('_rels/.rels',REL)
        with z.open('3D/3dmodel.model','w',force_zip64=True) as xml:
            emit(xml,f'<?xml version="1.0" encoding="UTF-8"?><model xmlns="{NS}" unit="millimeter" xml:lang="en-US"><resources><basematerials id="1">')
            for name,col in zip(DEF_NAMES,COLORS.values()):emit(xml,f'<base name={quoteattr(name)} displaycolor="{col}"/>')
            emit(xml,'</basematerials>')
            for ix,(pos,p) in enumerate(selection):
                checks,a,m=accepted(p);glyphs=a.get('firmware_labels') or a.get('rendered_layers') or []
                label=f'{pos:02d} '+p.name.split('-',1)[1]+' '+str(glyphs[0]if glyphs else '?');files=[];children=[];zmin=1e10
                for f in sorted(p.glob('*.stl'),key=lambda x:(x.name!='cap-with-inlay-recess.stl',x.name)):
                    v,t,raw,h=read_stl(f);del raw;check=checks[f.name];assert len(t)==check['triangles'];zmin=min(zmin,min(q[2] for q in v))
                    mat=COLOR_KEYS.index(next(k for k in COLOR_KEYS if f.stem.startswith(k)))
                    src_by_id[object_id]=f
                    emit(xml,f'<object id="{object_id}" type="model" name={quoteattr(label+" "+DEF_NAMES[mat])} pid="1" pindex="{mat}"><mesh><vertices>')
                    emit(xml,'\n'.join(f'<vertex x="{f32str(x)}" y="{f32str(y)}" z="{f32str(zz)}"/>' for x,y,zz in v));emit(xml,'</vertices><triangles>')
                    emit(xml,'\n'.join(f'<triangle v1="{x}" v2="{y}" v3="{zz}"/>'for x,y,zz in t));emit(xml,'</triangles></mesh></object>')
                    children.append(object_id);object_id+=1;files.append(dict(file=f.name,sha256=h,triangles=len(t),expected_components=check['expected_components'],material=DEF_NAMES[mat]));del v,t
                assert len(checks)==len(files)
                emit(xml,f'<object id="{object_id}" type="model" name={quoteattr(label)}><components>')
                for ch in children:emit(xml,f'<component objectid="{ch}"/>')
                emit(xml,'</components></object>')
                shift=(15+22*(ix%7),15+22*(ix//7),-zmin);build_items.append((object_id,shift));object_id+=1
                entries.append(dict(position=pos,source_cap=p.name,labels=glyphs,source_type='native-icon-override' if (p/'native-icon-raw-audit.json').exists() else 'native-Jost-text',translation_mm=shift,files=files))
            emit(xml,'</resources><build>')
            for i,s in build_items:emit(xml,f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 '+ ' '.join(format(x,'.12g')for x in s)+'" printable="1"/>')
            emit(xml,'</build></model>')
    # Independently stream-read each object and compare exact source float32 ordered triangle coordinates.
    mesh_count=0
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        with z.open('3D/3dmodel.model') as f:
            for ev,o in E.iterparse(f,events=('end',)):
                if o.tag!=Q('object'):continue
                mesh=o.find(Q('mesh'))
                if mesh is not None:
                    src=src_by_id[int(o.attrib['id'])];v,t,raw,h=read_stl(src);assert h;del v,t
                    vs=[struct.pack('<fff',*[float(v.attrib[k])for k in ('x','y','z')])for v in mesh.find(Q('vertices'))]
                    tt=[[vs[int(t.attrib[k])]for k in ('v1','v2','v3')]for t in mesh.find(Q('triangles'))]
                    assert tt==raw,src;mesh_count+=1;del raw,vs,tt
                o.clear()
    assert mesh_count==len(src_by_id)
    manifest={'scope':'source native STL float32 ordered triangles preserved; no mesh repair; build translations only; generic 3MF no physical/slicer/AMS preset','style':prefix,'caps':entries,'3mf_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'checked_native_meshes':mesh_count}
    path.with_suffix('.json').write_text(json.dumps(manifest,indent=2)+'\n');print(path,len(entries),mesh_count,path.stat().st_size,flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',required=True,type=Path);ap.add_argument('--overlay',action='append',type=Path,default=[]);ap.add_argument('--require-override',nargs='*',type=int,default=[]);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--style',required=True);ap.add_argument('--plate',choices=['full','split','both'],default='split');args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    base=lookup(args.source);assert set(base)==set(range(42));bp=json.loads((args.source/'batch-progress.json').read_text());assert all(x['status']=='native_material_and_raw_pass' for x in bp['positions'].values()) and len(bp['positions'])==42
    overlay={};
    for p in args.overlay:
        for pos,folder in lookup(p).items():
            assert (folder/'native-icon-raw-audit.json').exists(),folder;overlay[pos]=folder
    assert set(args.require_override)<=set(overlay), 'missing explicitly required native symbol inputs'
    sel=[(pos,overlay.get(pos,base[pos]))for pos in sorted(base)]
    for side in ('left','right'):
        subset=[(n,p)for n,p in sel if f'-{side}-' in p.name];assert len(subset)==21
        if args.plate in ('split','both'):build(args.out/f'{args.style}-{side}-21.3mf',subset,args.style)
    if args.plate in ('full','both'):build(args.out/f'{args.style}-42.3mf',sel,args.style)
if __name__=='__main__':main()
