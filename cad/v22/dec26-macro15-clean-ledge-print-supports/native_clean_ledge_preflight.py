from narrow_merged import *
from native_clean_ledge import tools,Ledge
from raw_mesh_audit_vector import audit
from pathlib import Path
D=Path('narrow-merged/clean-ledge-successor');D.mkdir(exist_ok=True)
BASE=Path('narrow-merged/row-mouth-full-successor/case.step');p=Narrow();q=Ledge();tc,tm,tt=tools(q)
T=valid(fuse(tc,tm,tt).clean(),'one native broad clean ledge tool')
hw=native_hardware(p);L=Layout();from nrf_holder import posts,Holder
post=[place(s,L.nrf_x,L.front,-90,0) for s in posts(Holder())]
keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)]
neg=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
r=dict(parameters=asdict(q),roof_top=q.top,top_web=18-q.top,outer_left_wall=bbox(T)[0]-p.stock_left,
 hardware={k:overlap(T,s) for k,s in hw.items() if k!='nRF'},
 post_overlap=[overlap(T,s) for s in post],post_clearance=[T.distance(s) for s in post],
 mx_overlap=[overlap(T,neg.translate((x,y,0))) for x,y in keys],
 marker_overlap=[overlap(T,s) for s in marks],
 M4_overlap=[overlap(T,cylinder(6,12,x,y,0)) for x,y in mounts(p)]+[overlap(T,cylinder(6,14,44.5,-53.5,0))])
print(json.dumps(r,indent=2),flush=True);(D/'local-guard.json').write_text(json.dumps(r,indent=2))
assert max([*r['hardware'].values(),*r['post_overlap'],*r['mx_overlap'],*r['marker_overlap'],*r['M4_overlap']])<1e-5
assert min(r['post_clearance'])>=1.5
b=valid(cq.importers.importStep(str(BASE)).val(),'actual native baseline')
clip=cq.Solid.makeBox(39,43,18.2,V(-59,-63,-.1));bb=valid(intersect(b,clip),'actual native red-ledged stock crop')
new=valid(cut(bb,T),'actual native localized ledge smoothing')
r['crop_removed']=bb.Volume()-new.Volume();r['crop_added']=cut(new,bb).Volume();print('crop material',r['crop_removed'],r['crop_added'],flush=True)
for name,s in [('old-crop',bb),('new-crop',new),('tool',T)]:
 cq.exporters.export(s,str(D/(name+'.step')));s.exportStl(str(D/(name+'.stl')),.025,.1,relative=False);r[name+'_raw']=audit(D/(name+'.stl'))
(D/'local-guard.json').write_text(json.dumps(r,indent=2));print('crop raw',r['new-crop_raw'],flush=True)
