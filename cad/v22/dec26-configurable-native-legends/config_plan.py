"""Fail-closed, CAD-independent legend config validation and exact plan identity."""
from pathlib import Path
import hashlib,json,math,re
from fontTools.ttLib import TTFont
VERSION=1
ICON_IDS={'backspace','tab','option','escape','super','control','enter','shift'}
ALIASES={'L Shift':'LShft','R Shift':'RShft','L Ctrl':'LCtrl','R Ctrl':'RCtrl','L Alt':'LAlt','R Alt':'RAlt'}
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def object_hash(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def check(ok,msg):
    if not ok:raise ValueError(msg)
def keys(x,required,optional=()):
    check(isinstance(x,dict),'expected object')
    missing=set(required)-set(x);extra=set(x)-set(required)-set(optional)
    check(not missing and not extra,f'missing fields {sorted(missing)}, unknown fields {sorted(extra)}')
def finite(x,name,lo,hi):
    check(type(x) in (int,float) and math.isfinite(x) and lo<=x<=hi,f'{name} must be between {lo} and {hi}');return float(x)
def path(base,raw):
    check(isinstance(raw,str) and raw,'nonempty path required')
    p=(base/raw).resolve();check(p.is_file(),f'file unavailable: {raw}');return p
def names(f):
    return {r.toUnicode().strip() for r in f['name'].names if r.nameID in (1,16)}
def inspect_font(base,record):
    keys(record,['family','path'])
    p=path(base,record['path'])
    check(p.suffix.lower()=='.ttf','Only explicit static TrueType .ttf outlines are supported; OTF/CFF, WOFF/WOFF2, TTC and variable fonts are not verified.')
    try:
        with TTFont(p,lazy=False) as f:
            check(f.flavor is None and f.sfntVersion in ('\x00\x01\x00\x00','true') and 'glyf' in f and 'fvar' not in f,'requires static TrueType glyf outlines')
            check(not any(t in f for t in ('COLR','CBDT','sbix','SVG ')),'color/image glyph formats unsupported')
            families=names(f);check(record['family'] in families,f'font family mismatch: expected {record["family"]}; file says {sorted(families)}')
            cmap=f.getBestCmap();check(bool(cmap),'missing Unicode font cmap')
            # A mapped .notdef is not any usable glyph.
            covered={cp for cp,g in cmap.items() if g!='.notdef'}
    except Exception as exc:raise ValueError(f'font inspection failed for {p.name}: {exc}') from exc
    return dict(family=record['family'],basename=p.name,source_sha256=digest(p),source_path=str(p),covered=covered)
def ordered_font_ids(font_id,fallback,fonts):
    check(isinstance(font_id,str) and font_id in fonts,f'undefined font {font_id}')
    check(isinstance(fallback,list) and all(isinstance(x,str) and x in fonts for x in fallback),'undefined fallback font')
    check(len(set([font_id,*fallback]))==1+len(fallback),'duplicated primary/fallback font ID')
    return [font_id,*fallback]
def select_font(text,ids,fonts):
    check(isinstance(text,str) and text.strip() and len(text)<=64,'legend text must be 1..64 characters and nonblank')
    check(not any(ord(c)<32 or 127<=ord(c)<=159 for c in text),'control characters not supported')
    # No silent mixed fallback or missing replacement glyph: one explicit font
    # must cover the whole string. Complex script shaping is not certified.
    for i in ids:
        if all(ord(c) in fonts[i]['covered'] for c in text):return i
    missing={i:[f'U+{ord(c):04X}' for c in sorted(set(text)) if ord(c) not in fonts[i]['covered']]for i in ids}
    raise ValueError(f'No configured font covers the entire legend {text!r}: {missing}')
def load_map(base,source):
    keys(source,['kind','path'])
    p=path(base,source['path']);m=json.loads(p.read_text())
    check(source['kind'] in ('zmk','custom'),'map.kind must be zmk or custom')
    entries=m.get('entries');check(isinstance(entries,list) and entries,'map entries required')
    selected=[];seen=set()
    for e in entries:
        check(isinstance(e,dict),'map entry expected')
        check(type(e.get('position')) is int and e['position']>=0 and e['position'] not in seen,'map positions must be unique nonnegative integers')
        seen.add(e['position'])
        check(e.get('profile') in ('standard','saddle'),'map requires explicit standard/saddle profile')
        check(isinstance(e.get('layers'),list) and len(e['layers'])>=3,'map requires layers0/1/2')
        if source['kind']=='zmk':
            check(all(isinstance(x,dict) and 'printed' in x for x in e['layers'][:3]),'ZMK map missing printed labels')
            labels=[x['printed']for x in e['layers'][:3]]
        else: labels=e['layers'][:3]
        check(all(x is None or isinstance(x,str) for x in labels),'labels must use strings or null, not implicit substitutions')
        selected.append(dict(position=e['position'],profile=e['profile'],labels=labels))
    if source['kind']=='zmk':
        check(seen==set(range(42)),'ZMK map requires exact 42 source positions')
        check(isinstance(m.get('source_manifest'),dict) and '_repository' in m['source_manifest'],'ZMK provenance manifest required')
    return selected,dict(kind=source['kind'],basename=p.name,sha256=digest(p),provenance=m.get('source_manifest'))
def location(record):
    return {k:finite(record[k],k,(-9 if k in ('x','y') else .1),(9 if k in ('x','y') else 18)) for k in ('x','y','size','max_width')}
def plan(configpath,positions=None):
    cp=Path(configpath).resolve();base=cp.parent;c=json.loads(cp.read_text())
    keys(c,['schema','map','fonts','default_font','caps','depth_mm','floor_z_mm','layers'],['fallback_fonts','overrides','abbreviate_zmk_modifiers'])
    check(c['schema']==1,'only config schema 1 supported')
    check(isinstance(c['fonts'],dict) and c['fonts'],'at least one explicit font required')
    fonts={i:inspect_font(base,r) for i,r in c['fonts'].items()}
    for k in fonts:check(re.fullmatch('[a-zA-Z0-9_-]+',k) is not None,'invalid font ID')
    global_font=c['default_font'];global_fb=c.get('fallback_fonts',[]);ordered_font_ids(global_font,global_fb,fonts)
    keys(c['caps'],['standard','saddle'])
    caps={}
    for name,r in c['caps'].items():
        keys(r,['path','provenance']);p=path(base,r['path'])
        check(p.suffix.lower() in ('.step','.stp') and isinstance(r['provenance'],str) and bool(r['provenance'].strip()),'cap source must be explicit STEP native BRep with provenance')
        caps[name]=dict(path=str(p),sha256=digest(p),basename=p.name,provenance=r['provenance'])
    depth=finite(c['depth_mm'],'depth_mm',.18,.45);floor=finite(c['floor_z_mm'],'floor_z_mm',-2,8)
    keys(c['layers'],['0','1','2']);palette={};defaults={}
    for i,r in c['layers'].items():
        keys(r,['color','hex','x','y','size','max_width'],['font','fallback_fonts','when_other_blank'])
        check(isinstance(r['color'],str) and re.fullmatch('[a-z][a-z0-9_-]*',r['color']),'invalid safe color ID')
        check(r['color'] not in palette and r['color']!='cap-with-inlay-recess','layer colors must be unique safe identifiers')
        check(isinstance(r['hex'],str) and re.fullmatch('#[0-9a-fA-F]{6}',r['hex']),'invalid hex color')
        palette[r['color']]=r['hex'];defaults[i]={**location(r),**{k:r[k] for k in ('color','font','fallback_fonts','when_other_blank') if k in r}}
        ordered_font_ids(r.get('font',global_font),r.get('fallback_fonts',global_fb),fonts)
        if 'when_other_blank' in r:
            check(i!='0','when_other_blank only lower layers');v=r['when_other_blank'];keys(v,[],['x','y','size','max_width'])
            location({**r,**v})
    entries,map_info=load_map(base,c['map']);ids={e['position'] for e in entries}
    overrides=c.get('overrides',{});check(isinstance(overrides,dict) and set(overrides)<=set(map(str,ids)),'unknown override position')
    # Validate all override structures even if selected subset narrower.
    for pos,r in overrides.items():
        keys(r,[],['profile','font','fallback_fonts','layers'])
        if 'profile'in r:check(r['profile'] in caps,'invalid profile override')
        if 'font'in r or 'fallback_fonts'in r:ordered_font_ids(r.get('font',global_font),r.get('fallback_fonts',global_fb),fonts)
        check(isinstance(r.get('layers',{}),dict) and set(r.get('layers',{}))<={'0','1','2'},'invalid layer override')
        for v in r.get('layers',{}).values():
            keys(v,[],['text','icon','font','fallback_fonts','x','y','size','max_width'])
            if 'icon'in v:check(v['icon'] in ICON_IDS,'invalid explicit icon ID')
            if 'text'in v:check(v['text'] is None or isinstance(v['text'],str),'text override must be string/null')
            if 'font'in v or 'fallback_fonts'in v:ordered_font_ids(v.get('font',r.get('font',global_font)),v.get('fallback_fonts',r.get('fallback_fonts',global_fb)),fonts)
    check(type(c.get('abbreviate_zmk_modifiers',False)) is bool,'abbreviate_zmk_modifiers must be boolean')
    requested=ids if positions is None else set(positions);check(requested and requested<=ids,'unknown requested position')
    result=[]
    for e in sorted(entries,key=lambda x:x['position']):
        pos=e['position'];o=overrides.get(str(pos),{});layers=o.get('layers',{});labels=list(e['labels'])
        for i in range(3):
            v=layers.get(str(i),{})
            if 'text'in v:labels[i]=v['text']
            elif c.get('abbreviate_zmk_modifiers',False) and c['map']['kind']=='zmk':labels[i]=ALIASES.get(labels[i],labels[i])
        legends=[]
        for i in range(3):
            k=str(i);v=layers.get(k,{});label=labels[i];icon=v.get('icon')
            if label is None:
                check(icon is None,'icon requires nonblank semantic text');continue
            check(isinstance(label,str) and label.strip(),'empty label must use null')
            d=defaults[k]
            loc=location({**d,**(d.get('when_other_blank',{}) if i and labels[3-i] is None else {}),**v})
            f=v.get('font',o.get('font',d.get('font',global_font)))
            fb=v.get('fallback_fonts',o.get('fallback_fonts',d.get('fallback_fonts',global_fb)))
            ordered=ordered_font_ids(f,fb,fonts)
            chosen=None if icon else select_font(label,ordered,fonts)
            legends.append(dict(layer=i,text=label,icon=icon,color=d['color'],font=chosen,requested_font=f,explicit_fallback=chosen if chosen and chosen!=f else None,**loc))
        check(legends,f'position {pos} has no visible legend; blank-cap manufacturing is not enabled')
        if pos in requested:result.append(dict(position=pos,profile=o.get('profile',e['profile']),legends=legends))
    identity=dict(schema=VERSION,config_sha256=digest(cp),map=map_info,depth_mm=depth,floor_z_mm=floor,palette=palette,
        fonts={i:{k:v for k,v in f.items() if k not in ('covered','source_path')}for i,f in fonts.items()},
        cap_sources={i:{k:v for k,v in r.items() if k!='path'}for i,r in caps.items()},entries=result)
    # Paths are runtime-only; source/config/cap/font content hashes drive identity.
    return {**identity,'plan_sha256':object_hash(identity)},font_paths(fonts),{i:r['path']for i,r in caps.items()}
def font_paths(fonts):return {i:f['source_path']for i,f in fonts.items()}
