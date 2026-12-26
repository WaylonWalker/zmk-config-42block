"""Extended optional Jost icon family. Reuse accepted analytic native inlay pipeline.
No fallback text for recognized icon labels. The icon-free text remainder is
generated with the exact same native Jost callback, geometry and gates.
"""
import argparse,json
from pathlib import Path
import cadquery as cq
import native_legend_icons as old
R=Path(__file__).resolve().parent
OVERRIDE_POSITIONS=(0,11,12,17,18,19,24,36,37,38,39,41)
NEW={'GUI':'super','Super':'super','L GUI':'super','R GUI':'super',
     'LCtrl':'control','RCtrl':'control','L Ctrl':'control','R Ctrl':'control','Ctrl':'control',
     'Enter':'enter','Return':'enter',
     'LShft':'shift','RShft':'shift','L Shift':'shift','R Shift':'shift','Shift':'shift'}
ORIGINAL_DESIGN=old.design

def design(kind,w,stroke,z,h):
    if kind not in {'super','control','enter','shift'}:
        return ORIGINAL_DESIGN(kind,w,stroke,z,h)
    d=stroke;t=w/7.2
    def sc(p):return (p[0]*t,p[1]*t)
    def path(pts):return old.pathstroke([sc(p) for p in pts],d,z,h)
    if kind=='super':
        pts=[sc((-2.65,0)),sc((0,-2.65)),sc((2.65,0)),sc((0,2.65))]
        s=old.solid(old.poly(pts,z,h).cut(old.poly(old.inset(pts,d),z-.1,h+.2)).clean(),'Super outline')
    elif kind=='control':
        s=path([(-2.45,-.85),(0,1.65),(2.45,-.85)])
    elif kind=='enter':
        arm=path([(2.75,1.85),(2.75,-.65),(-2.55,-.65)])
        tip=path([(-.9,.9),(-2.55,-.65),(-.9,-2.2)])
        s=old.solid(arm.fuse(tip).clean(),'native bent return arrow')
    else:
        pts=[(0,2.75),(2.75,.05),(1.40,.05),(1.40,-2.65),(-1.40,-2.65),(-1.40,.05),(-2.75,.05),(0,2.75)]
        s=path(pts)
    q=cq.Compound.makeCompound([s]);assert q.isValid() and len(q.Solids())==1
    return q

def install():
    old.ICONS.update(NEW);old.design=design
    mapping=json.loads((R/'legends-map.json').read_text())['entries']
    actual=tuple(e['position'] for e in mapping if any(l['printed'] in old.ICONS for l in e['layers']))
    if actual!=OVERRIDE_POSITIONS:raise ValueError(('firmware override contract',actual,OVERRIDE_POSITIONS))

def main():
    a=argparse.ArgumentParser();a.add_argument('positions',nargs='*',type=int)
    a.add_argument('--out',type=Path,required=True);a.add_argument('--all',action='store_true')
    u=a.parse_args();install();wanted=list(range(42)) if u.all else u.positions or list(OVERRIDE_POSITIONS)
    assert len(set(wanted))==len(wanted) and all(0<=i<42 for i in wanted)
    old.run(wanted,u.out)
    m=json.loads((u.out/'batch-progress.json').read_text());bad={i:m['positions'].get(str(i),{}) for i in wanted if m['positions'].get(str(i),{}).get('status')!='native_icon_material_raw_pass'}
    if bad: raise SystemExit(f'Native gate failed for {bad}')
if __name__=='__main__':main()
