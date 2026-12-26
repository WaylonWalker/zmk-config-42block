"""Config-driven native legend build using existing conformal source engine.
The OCP font path overload is explicit and checked: no family lookup fallback.
"""
from pathlib import Path
from dataclasses import replace
import argparse,hashlib,json,tempfile,shutil,sys,os
from config_plan import plan,digest,object_hash,check

def write_json(path,obj):Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
def normalize(plan_data,font_paths,root):
    from fontTools.ttLib import TTFont
    from fontTools.ttLib.removeOverlaps import removeOverlaps
    chars={}
    for key in plan_data['entries']:
        for l in key['legends']:
            if l['font']:chars.setdefault(l['font'],set()).update(l['text'])
    fonts={}
    root.mkdir(parents=True,exist_ok=True)
    for i,cs in chars.items():
        path=Path(font_paths[i]);meta=plan_data['fonts'][i];check(digest(path)==meta['source_sha256'],'source font changed')
        key=object_hash(dict(source_sha256=meta['source_sha256'],characters=sorted(cs),normalizer='fontTools-SkiaPathOps-vector-union-v1'))
        out=root/(key+'.ttf');record=root/(key+'.json')
        if out.exists() or record.exists():
            check(out.is_file() and record.is_file(),'incomplete font cache')
            m=json.loads(record.read_text());check(m['key']==key and m['derived_sha256']==digest(out),'invalid font cache identity')
        else:
            f=TTFont(path,recalcTimestamp=False)
            cmap=f.getBestCmap();check(all(ord(c) in cmap and cmap[ord(c)]!='.notdef' for c in cs),'font coverage changed')
            glyphs=sorted({cmap[ord(c)] for c in cs})
            removeOverlaps(f,glyphNames=glyphs,removeHinting=True,ignoreErrors=False)
            # No source font mutation and no font substitution.
            with tempfile.TemporaryDirectory(dir=root) as tmp:
                write=Path(tmp)/'normalized.ttf';f.save(write);f.close()
                d=TTFont(write);check(all(d.getBestCmap().get(ord(c))==cmap[ord(c)] for c in cs),'normalization changed cmap');d.close()
                m=dict(key=key,source_sha256=meta['source_sha256'],derived_sha256=digest(write),
                       family=meta['family'],characters=sorted(cs),glyph_names=glyphs,method='native vector contour union; no raster tracing')
                check(not out.exists() and not record.exists(),'font cache race')
                os.replace(write,out);write_json(record,m)
        fonts[i]={'path':out,'record':m}
    return fonts

def text_native(legend,cap,settings,font_path):
    import cadquery as cq
    from OCP.StdPrs import StdPrs_BRepFont,StdPrs_BRepTextBuilder
    from OCP.NCollection import NCollection_Utf8String
    from OCP.Graphic3d import Graphic3d_HTA_CENTER,Graphic3d_VTA_CENTER
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    # Crucially, use Init(fontPath,size,faceId=0), check return. Not the
    # family-name FindFont fallback of the legacy convenience wrapper.
    size=legend.size;height=cap.BoundingBox().zmax-settings.floor_z+1
    check(height>0,'glyph extrusion floor above cap')
    for _ in range(15):
        f=StdPrs_BRepFont()
        check(f.Init(NCollection_Utf8String(str(font_path)),float(size),0),'explicit OCP font path failed')
        shape=cq.Shape.cast(StdPrs_BRepTextBuilder().Perform(f,NCollection_Utf8String(legend.text),theHAlign=Graphic3d_HTA_CENTER,theVAlign=Graphic3d_VTA_CENTER))
        check(shape.isValid() and len(shape.Faces())>0,'invalid/empty explicit font outline')
        q=cq.Shape.cast(BRepPrimAPI_MakePrism(shape.wrapped,cq.Vector(0,0,height).wrapped).Shape())
        check(q.isValid() and len(q.Solids())>0,'invalid font extrusion')
        b=q.BoundingBox()
        if b.xlen<=legend.max_width+1e-9:
            return q.translate((legend.x-(b.xmin+b.xmax)/2,legend.y-(b.ymin+b.ymax)/2,settings.floor_z)),size
        size*=legend.max_width/b.xlen*.99
    raise ValueError('glyph cannot fit requested width')

def validate_files(folder,report):
    check(report.get('status')=='native-config-geometry-pass','existing build not accepted')
    actual={p.name for p in folder.iterdir() if p.is_file() and p.name!='config-build-audit.json'}
    check(actual==set(report['files_sha256']),'existing output inventory differs from audit')
    check(all(digest(folder/n)==h for n,h in report['files_sha256'].items()),'existing output content changed')

def build(cp,workspace,validator,output,positions):
    import cadquery as cq
    p,fonts,cap_paths=plan(cp,positions)
    source_dir=Path(workspace).resolve();validator=Path(validator).resolve()
    engine_names=['native_legend_inlay_cached.py','native_legend_icons.py','native_legend_icons_extended.py','component_stroke_audit.py','legend_audit.py']
    sources={n:digest(source_dir/n) for n in engine_names}
    # Old legend audit imports exact authored native mesh reader from sibling.
    sources['mesh_audit.py']=digest(source_dir.parent/'center-hardware/mesh_audit.py')
    sources['validator/raw_check.py']=digest(validator/'raw_check.py')
    sources['validator/audit_stl.py']=digest(validator.parent/'overnight-mesh-qa/audit_stl.py')
    sources['config_plan.py']=digest(Path(__file__).with_name('config_plan.py'));sources['native_config_build.py']=digest(__file__)
    sys.path.insert(0,str(source_dir));sys.path.insert(0,str(validator))
    import native_legend_inlay_cached as native
    import native_legend_icons_extended as extended
    from component_stroke_audit import audit as width_check
    from raw_check import audit as raw_check
    out=Path(output).resolve();out.mkdir(parents=True,exist_ok=True)
    normalized=normalize(p,fonts,out/'font-cache')
    normalized_meta={i:v['record'] for i,v in normalized.items()}
    build_id=object_hash(dict(plan_sha256=p['plan_sha256'],engine_sha256=sources,normalized=normalized_meta))
    root=out/build_id;root.mkdir(exist_ok=True)
    # Legacy engine path contract, isolated to content-keyed directory. Only
    # native source STEP bytes copied. Existing historical engine untouched.
    stage=root/'keycap-legends';stage.mkdir(exist_ok=True)
    targets={'standard':root/'standard-cap-poles/standard-v22-transverse-direct.step','saddle':root/'saddle-cap/transverse-sphere/native-saddle-transverse.step'}
    for profile,target in targets.items():
        expected=p['cap_sources'][profile]['sha256'];check(digest(cap_paths[profile])==expected,'source cap changed after plan')
        target.parent.mkdir(parents=True,exist_ok=True)
        if not target.exists():shutil.copyfile(cap_paths[profile],target)
        check(digest(target)==expected,'staged native STEP hash mismatch')
    native.R=stage
    write_json(root/'plan.json',p)
    for key in p['entries']:
        pos=key['position'];final=root/f'{pos:03}-{key["profile"]}'
        if final.exists():
            a=json.loads((final/'config-build-audit.json').read_text())
            check(a['build_id']==build_id and a['position']==pos,'existing build identity mismatch')
            validate_files(final,a);print('VERIFIED CACHE',pos,flush=True);continue
        with tempfile.TemporaryDirectory(prefix=f'pending-{pos}-',dir=root) as tmp:
            folder=Path(tmp)/'result';legends=[];chosen={}
            for l in key['legends']:
                n=native.Legend(l['text'],l['x'],l['y'],l['max_width'],l['size'],l['color'])
                legends.append(n);chosen[n]=l
            def callback(l,cap,s):
                r=chosen[l]
                if r['icon']:
                    w=min(l.max_width*.92,l.size*1.38);d=max(.65,min(.82,l.size*.16))
                    q=extended.design(r['icon'],w,d,s.floor_z,cap.BoundingBox().zmax-s.floor_z+1);b=q.BoundingBox()
                    return q.translate((l.x-(b.xmin+b.xmax)/2,l.y-(b.ymin+b.ymax)/2,0)),w
                f=normalized[r['font']]
                check(digest(f['path'])==f['record']['derived_sha256'],'normalized font changed')
                return text_native(l,cap,s,f['path'])
            native.text_solid=callback
            native.build(key['profile'],legends,folder,native.Settings(depth=p['depth_mm'],floor_z=p['floor_z_mm'],font='explicit config paths'),resume=False)
            m=json.loads((folder/'inlay-audit.json').read_text())
            check(m['base_valid'] and m['base_solid_count']==1,'invalid base solid')
            check(max(m['base_legend_overlap_mm3']+m['legend_outside_original_cap_mm3'])<1e-6,'native material overlap')
            inventory={'cap-with-inlay-recess.stl':1}
            for j,l in enumerate(key['legends']):
                row=m['legends'][j];check(row['legend']['color']==l['color'] and row['legend']['text']==l['text'],'native color/label mismatch')
                inventory[f"{l['color']}-legend-{j}.stl"]=row['expected_font_solids']
            check(set(inventory)=={x.name for x in folder.glob('*.stl')},'raw output inventory mismatch')
            raw=[];width=[]
            for name,n in inventory.items():
                a=raw_check(folder/name,n);check(a['passed'] and digest(folder/name)==a['sha256'],f'independent raw failed: {name}')
                raw.append(dict(file=name,expected_components=n,report=a))
                if name!='cap-with-inlay-recess.stl':
                    w=width_check(folder/name);width.append(w)
                    j=int(Path(name).stem.rsplit('-',1)[1])
                    if key['legends'][j]['icon']:check(w['pass_each']['0.4'] and w['pass_each']['0.2'],f'icon projected stroke failed: {name}')
            source=native.load(targets[key['profile']]);body=native.load(folder/'cap-with-inlay-recess.step')
            for f in sorted(folder.glob('*-legend-*.step')):
                body=body.fuse(cq.importers.importStep(str(f)).val()).clean()
                check(body.isValid() and len(body.Solids())==1,'invalid material reassembly')
            diffs=[native.volume(source.cut(body)),native.volume(body.cut(source))]
            check(max(diffs)<1e-7,f'exact directed material difference {diffs}')
            a=dict(status='native-config-geometry-pass',position=pos,profile=key['profile'],build_id=build_id,
                    plan_sha256=p['plan_sha256'],engine_sha256=sources,fonts=normalized_meta,legend_config=key['legends'],
                    exact_material_reassembled_difference_mm3=diffs,overlap_mm3=m['base_legend_overlap_mm3'],
                    outside_mm3=m['legend_outside_original_cap_mm3'],raw=raw,projected_components=width,
                    files_sha256={f.name:digest(f)for f in folder.iterdir()if f.is_file()},
                    scope='independent untouched raw, exact native material and projected stroke checks; no physical/slicer/assembly fit or global crossing certificate')
            write_json(folder/'config-build-audit.json',a);check(not final.exists(),'output cache race')
            os.replace(folder,final);print('NATIVE CONFIG PASS',pos,flush=True)
    return root

def main():
    a=argparse.ArgumentParser();a.add_argument('config',type=Path);a.add_argument('--positions',nargs='+',type=int)
    a.add_argument('--plan-out',type=Path);a.add_argument('--build',action='store_true')
    a.add_argument('--workspace',type=Path);a.add_argument('--validator',type=Path);a.add_argument('--out',type=Path)
    u=a.parse_args()
    if u.build:
        check(u.workspace and u.validator and u.out,'--build requires --workspace --validator --out')
        print(build(u.config,u.workspace,u.validator,u.out,u.positions))
    else:
        p,*_=plan(u.config,u.positions)
        if u.plan_out:write_json(u.plan_out,p)
        else:print(json.dumps(p,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
