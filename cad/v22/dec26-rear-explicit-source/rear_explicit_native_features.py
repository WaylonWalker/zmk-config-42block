"""Direct rear native parametric integral scarf and floating key, no source seam gap reconstruction.
Explicit positive feature lobes overlap own part; corresponding clear tools subtract from opposite part.
All positive features clipped to native stock and checked against exact original source voids.
"""
from rear_direct_ownership import checked_add,checked_cut,strictvol
from integrate_full_direct import *
from rear_underside_exact import tear40
from rear_underside_local import slot_tear40
from pathlib import Path
from row_route_native import row_tools

Y=72.5;X=108.58782748387053;A=25.;GAP=.4/math.cos(math.radians(A));S=math.tan(math.radians(A));tr=lambda q:trans(q,X,Y,0)
# All positive profiles end inside existing owning host; 0.2mm end relief in the opposing tool avoids near-coincident tangent slivers.
def lobe(owner,clear=False):
    center=owner=='center';sign=1 if center else -1
    z0,zmid,z1=(16.,20.,22.3) if center else (8.,12.,16.)
    inner=-.40 if clear else -.35;end=.13 if clear else -.08;peak=4*S+(GAP/2 if clear else -GAP/2)
    def profile(v,amp):
        xx=end+(peak-end)*amp
        ps=[V(sign*inner,v,z0),V(sign*inner,v,z1),V(sign*end,v,z1),V(sign*xx,v,zmid),V(sign*end,v,z0)]
        return cq.Wire.makePolygon(ps,close=True)
    q=cq.Solid.makeLoft([profile(v,k) for v,k in [(-3.85,0),(-3.0,1),(3.0,1),(4.3,0)]],ruled=True).clean();assert q.isValid() and len(q.Solids())==1;return tr(q)

def locator(clear=False):
    e=1.05 if clear else 0.;inner=-.35;end=.13 if clear else -.08;depth=1.4+(.2 if clear else 0);vs=[-2.3-e,-.85-e,.85+e,2.3+e]
    def profile(z,k):
        xs=[end,end+k*(depth-end),end+k*(depth-end),end]
        pts=[V(inner,vs[-1],z),V(inner,vs[0],z)]+[V(xx,v,z) for xx,v in zip(xs,vs)]
        return cq.Wire.makePolygon(pts,close=True)
    q=cq.Solid.makeLoft([profile(z,k) for z,k in [(4,0),(6,1),(8,0)]],ruled=True).clean();assert q.isValid() and len(q.Solids())==1;return tr(q)

def source_context():
    root=Path('../../porta-geometry');stock=load(root/'deliver/native-outer-stock.step');neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[(f'key-{i+1}',neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
    paths=[root/'wiring-native/out'/n for n in ['right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step','source-front-transverse-groove-tool.step']]+[Path('../../center-regular-u/out/'+n) for n in ['row-0-nominal-center-tool.step','row-1-nominal-center-tool.step','row2-with-source-informed-center-mouth-tool.step']]+[Path('../../center-thumb-u/out/thumb-native-center-tool.step'),Path('../../battery-source-corridor/out/source-battery-corridor-full.step'),Path('../../battery-source-corridor/out/sketch67-final-source-case-tool.step')]+list((root/'wiring-native/out').glob('sketch*-final-access-source-tool.step'))
    for path in paths:q=cq.importers.importStep(str(path)).val();assert q.isValid();ks.extend((path.name,s) for s in q.Solids())
    for row in [2,1,0]:
        t,br=row_tools(row,radius=1.8);ks.append((f'row{row}-wallguard',t));ks.extend((f'row{row}-branch-wallguard',s) for _,_,s in br)
    return stock,ks

def operands():
    stock,ks=source_context();p=Joint(slope=S,z_cross=16,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7);h,sh,pi=[tr(q) for q in R.local_cutters(p,slot=True)];g=tr(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len));bg=tr(cyl(p,p.seat,p.head_r+.6,.8));gclear=tr(cyl(p,p.insert_face-p.n*.05,p.insert_od/2+p.wall+.25,p.insert_len+.1));screw=tr(cyl(p,p.head_face,p.head_r,p.head_h).fuse(cyl(p,p.seat,p.shank_r,p.screw_length)));L=(p.seat.z+5)/p.n.z;driver=tr(cyl(p,p.head_face-p.n*L,1.5,L));heater=tr(cyl(p,p.insert_face-p.n*15,p.insert_od/2,15));lead=tr(tear40(p,p.insert_face-p.n*4,4,p.insert_od/2+.15))
    pos={'center_scarf':lobe('center'),'side_scarf':lobe('side'),'locator':locator(),'insert_guard':g,'bearing_guard':bg};neg={'center_scarf_clear':lobe('center',True),'side_scarf_clear':lobe('side',True),'locator_pocket':locator(True),'side_boss_relief':gclear,'pilot':pi,'entry':lead,'access':h,'shaft':sh}
    for n,q in pos.items():
      missing=q.cut(stock).Volume();qc=intersect(q,stock);assert qc.isValid() and qc.Solids();hits=[(k,overlaps(qc,s)) for k,s in ks if overlaps(qc,s)>1e-6];print('native positive',n,q.Volume(),'stock clip',missing,'source hits',hits,flush=True)
      # Source existing cavities cannot be filled; native feature materials trimmed explicitly.
      for k,s in ks:
        if overlaps(qc,s)>1e-6:qc=checked_cut(qc,s,n+' preserve '+k)
      assert qc.isValid() and len(qc.Solids())==1;pos[n]=qc
      if n in ['insert_guard','bearing_guard']:assert missing<1e-5 and not hits
    for n in ['pilot','entry','access','shaft','side_boss_relief']:
      q=neg[n];hits=[(k,overlaps(q,s)) for k,s in ks if overlaps(q,s)>1e-6];print('native hardware cut',n,'source hits',hits,flush=True);assert not hits
    assert overlaps(lead,g)<1e-5 and overlaps(gclear,bg)<1e-5
    return pos,neg,screw,driver,heater

def local():
    out=Path('rear-explicit-native-feature-proof');out.mkdir(exist_ok=True);pos,neg,screw,driver,heater=operands();root=Path('../../porta-geometry');a=load(Path('../../battery-source-corridor/out/center-source-front-access-review.step'));print('latest center loaded',flush=True);b=load(root/'wiring-native/out/right-source-access-controller-functional.step');print('latest right loaded',flush=True)
    roi=tr(box(-12,25,-6.5,6.5,-.1,23.1));a=intersect(a,roi);b=intersect(b,roi);print('source local',a.Volume(),len(a.Solids()),b.Volume(),len(b.Solids()),flush=True)
    for n,q in {**pos,**neg,'screw':screw,'driver':driver,'heater':heater}.items():cq.exporters.export(q,str(out/(n+'.step')))
    a=checked_cut(a,neg['side_scarf_clear'],'center receiving scarf clearance');b=checked_cut(b,neg['center_scarf_clear'],'side receiving scarf clearance');b=checked_cut(b,neg['locator_pocket'],'side floating locator pocket');b=checked_cut(b,neg['side_boss_relief'],'side integral boss clearance')
    for n in ['center_scarf','locator','insert_guard']:a=checked_add(a,pos[n],'native integral center '+n)
    for n in ['side_scarf','bearing_guard']:b=checked_add(b,pos[n],'native integral side '+n)
    g,bg=pos['insert_guard'],pos['bearing_guard'];print('pre-drill gate',a.isValid(),len(a.Solids()),b.isValid(),len(b.Solids()),'guard missing',g.cut(a).Volume(),bg.cut(b).Volume(),'mating',overlaps(a,b),flush=True)
    for n,q in [('center-before-drill',a),('side-before-drill',b)]:cq.exporters.export(q,str(out/(n+'.step')))
    if max(g.cut(a).Volume(),bg.cut(b).Volume(),overlaps(a,b))>1e-5 or len(a.Solids())!=1 or len(b.Solids())!=1:return
    a=checked_cut(a,neg['pilot'],'center pilot');a=checked_cut(a,neg['entry'],'center insert entry');b=checked_cut(b,neg['access'],'side access');b=checked_cut(b,neg['shaft'],'side shaft')
    fit=dict(screw=[overlaps(screw,q) for q in (a,b)],driver=[overlaps(driver,q) for q in (a,b)],heater=overlaps(heater,a),mating=overlaps(a,b));print('ACTUAL LOCAL FIT',fit,flush=True)
    for n,q in [('center',a),('side',b)]:cq.exporters.export(q,str(out/(n+'-REVIEW.step')));q.exportStl(str(out/(n+'-RAW-REVIEW.stl')),.025,.1)
    (out/'fit.json').write_text(json.dumps(fit,indent=2))
if __name__=='__main__':local()
