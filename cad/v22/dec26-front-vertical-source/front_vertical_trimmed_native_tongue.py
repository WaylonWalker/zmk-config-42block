from integrate_full_direct import *
from front_vertical_lap_coupon import Lap,lap_mask,hardware,extrude_xz
from pathlib import Path
root=Path('../../porta-geometry');p=Lap(x=-4.75*math.cos(math.radians(14)),side_reach=9.0);x,y=42.449247031073476,-18.5;normal=-p.x;yaw=14;cx=x+normal*math.cos(math.radians(yaw));cy=y+normal*math.sin(math.radians(yaw));tr=lambda q:trans(q,cx,cy,yaw)
print('native station',cx,cy,yaw,'screw',x,y,'local',p.x,'source seam',seam_point(cy),flush=True)
stock=load(root/'deliver/native-outer-stock.step');neg=load(Path('../../negative-refinement/v9-final-checkpoint/negative-0.05.step'));ks=[(f'key-{i+1}',neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
paths=[root/'wiring-native/out'/n for n in ['source-front-transverse-groove-tool.step','right-top-row-miter-tool.step','right-row-1-miter-tool.step','right-row-0-miter-tool.step','right-thumb-all-stacked-miter-tool.step']]+[Path('../../center-regular-u/out/'+n) for n in ['row-0-nominal-center-tool.step','row-1-nominal-center-tool.step','row2-with-source-informed-center-mouth-tool.step']]+[Path('../../center-thumb-u/out/thumb-native-center-tool.step')]+list((root/'wiring-native/out').glob('sketch*-front-access-source-tool.step'))
routes=[]
for path in paths:
 q=cq.importers.importStep(str(path)).val();assert q.isValid();routes.extend((path.name,s) for s in q.Solids());
 if path.name=='source-front-transverse-groove-tool.step' or 'front-access-source-tool' in path.name:routes.extend((path.name+' reflected-left',s.mirror('YZ')) for s in q.Solids())
# Native direct transferred side tongue only, and its two material support rails.
lo=p.center_gap/2;pts=[(lo,0),(lo,p.interface),(-p.side_reach,p.interface)]
rails=[tr(extrude_xz(pts,ya,yb)) for ya,yb in [(-p.outer_rail,-p.inner_rail),(p.inner_rail,p.outer_rail)]]
shelf=tr(box(-p.side_reach,lo,-p.outer_rail,p.outer_rail,p.interface,p.upper));return_top=tr(extrude_xz([(-p.side_reach,p.upper),(lo,p.upper),(lo,p.body_height)],-p.outer_rail,p.outer_rail));source=[('root rail front',rails[0]),('root rail back',rails[1]),('integral shelf',shelf),('upper return',return_top)]
# Add explicit positive root overlap into original native side and preserve actual existing source holes.
tongue=source[0][1].fuse(*[q for _,q in source[1:]]).clean();assert tongue.isValid() and len(tongue.Solids())==1
out=Path('front-vertical-trimmed-transfer-proof');out.mkdir(exist_ok=True)
initial=tongue.Volume();tongue=tongue.intersect(stock).clean();print('rooted tongue initial and clipped stock',initial,tongue.Volume(),len(tongue.Solids()),flush=True)
report=[]
for n,w in ks+routes:
 q=intersect_safe(tongue,w)
 if q is None:continue
 v=q.Volume();before=tongue.Volume();tongue=clean_cut(tongue,w);err=tongue.Volume()-(before-v);row=dict(source=n,removed=v,conservation=err,solids=len(tongue.Solids()),valid=tongue.isValid());report.append(row);print('preserve source void',json.dumps(row),flush=True);assert abs(err)<.02 and tongue.isValid() and len(tongue.Solids())==1
for i,(ya,yb) in enumerate([(-p.outer_rail,-p.inner_rail),(p.inner_rail,p.outer_rail)]):
 contact=tr(box(-p.side_reach,lo,ya,yb,p.interface-.05,p.interface));coverage=overlaps(tongue,contact)/contact.Volume()*100;print('bridge support contact',i,coverage,flush=True)
_,_,pi,g,bg,screw,driver,heater=[tr(q) for q in hardware(p)];gm=g.cut(tongue).Volume();print('full insert guard missing',gm,flush=True)
cq.exporters.export(tongue,str(out/'trimmed-side-tongue-review.step'));tongue.exportStl(str(out/'trimmed-side-tongue-review.stl'),.015,.1)
(out/'report.json').write_text(json.dumps(dict(station=[x,y,yaw],source_preservation=report,insert_guard_missing=gm,valid=tongue.isValid(),solids=len(tongue.Solids()),status='native actual rooted side tongue source void/support proof, not complete case'),indent=2));print('TRIMMED TONGUE',tongue.isValid(),len(tongue.Solids()),flush=True)
