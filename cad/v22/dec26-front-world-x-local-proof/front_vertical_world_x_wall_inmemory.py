"""World-X monolithic ownership proof; source cap material is transferred not removed.
Nominal cap and low wire-protected regions retain exact source material, including datum
contact. This is a local feasibility experiment, never approved physical fit.
"""
from front_vertical_all_corridor_ownership import *
from front_vertical_fullcap_identity import protection
out=Path('front-vertical-all-corridor-ownership-proof')
dest=Path('front-vertical-world-x-wall-inmemory-proof');dest.mkdir(exist_ok=True)
p0=p
p=Lap(x=-4.75,side_reach=9.0)
sx=wx+4.75;T=lambda q:trans(q,sx,wy,0)
def imp(n):return cq.importers.importStep(str(out/(n+'.step'))).val()
def mask(clear):
 c=p.clearance if clear else 0;reach=p.side_reach+c;z0=p.interface-c;zt=p.upper+c;yi=p.inner_rail-c;yo=p.outer_rail+c
 # In every Y,Z slice, ownership is exclusively global X-positive.
 # Positive sheet ends at +8, beyond actual curved seam all Y in ROI.
 pts=[(8,0),(8,zt),(-reach,zt),(-reach,z0),(.2-c,0)]
 q=[extrude_xz(pts,ya,yb) for ya,yb in [(-yo,-yi),(yi,yo)]]
 q.append(box(-reach,8,-yo,yo,z0,zt))
 q.append(extrude_xz([(-reach,zt),(8,zt),(8,22.8),(.2-c,22.8)],-yo,yo))
 s=q[0].fuse(*q[1:]).clean()
 if clear:
  for ya,yb in [(-3.8,-2.75),(2.75,3.8)]:
   pad=box(p.x-2.5,p.x+1.8,ya,yb,p.interface-p.clearance-.08,p.interface)
   s=s.cut(pad).clean()
 return T(s)
def main():
 a0,b0=load(out/'center-source.step'),load(out/'side-source.step')
 h,sh,pi,g,bg,screw,driver,heater=[imp(n) for n in ['h','sh','pi','g','bg','screw','driver','heater']]
 mb=mask(False);ma=mask(True)
 # Protected source material stays in original assembly: nominal transfer still applies.
 # Only clearance delta is removed from the protected original cap/low thumb envelope.
 cap,capwide=protection(g);clear_only=checked_cut(ma,mb,'world X clearance differential')
 clear_only=checked_cut(clear_only,capwide,'preserve full source cap clearance material')
 low=T(box(-13,8,-7,7,-.2,4.1))
 clear_only=checked_cut(clear_only,low,'preserve wider lower source wire guard')
 ma=mb.fuse(clear_only).clean()
 print('mask valid',ma.isValid(),len(ma.Solids()),mb.isValid(),len(mb.Solids()),flush=True)
 transfer=intersect(a0,mb);stock=load(ROOT/'deliver/native-outer-stock.step');gap=intersect(intersect(stock,mb),seam_tool(Seam(gap=.2)))
 # All original native key/wiring voids remain; only positive original-slit bridge restoration.
 for n,w in source_tools():
  if overlaps(gap,w)>1e-7:gap=checked_cut(gap,w,'world X slit protect '+n)
 # Existing source material transferred; gap restoration not required in original visible cap above z14.
 hide=T(box(-15,10,-10,10,14.1,23.2));gap=checked_cut(gap,hide,'preserve original high exterior seam')
 a=checked_cut(a0,ma,'world X source center mating clearance')
 b=checked_add(b0,g,'world X side integral insert boss');b=addparts(b,transfer,'world X original source ownership transfer');b=addparts(b,gap,'world X original slit bridge')
 gm=g.cut(b).Volume();bm=bg.cut(a).Volume();mate=overlaps(a,b);print('WORLD X NATIVE PREDRILL',len(a.Solids()),len(b.Solids()),gm,bm,mate,flush=True)
 for n,s in [('center-clearance',ma),('side-transfer',transfer),('gap-restore',gap),('center-before-drill',a),('side-before-drill',b)]:cq.exporters.export(s,str(dest/(n+'.step')))
 if max(gm,bm,mate)>1e-5 or len(a.Solids())!=1 or len(b.Solids())!=1:return
 loss_a=clean_cut(a0,a,b);loss_b=clean_cut(b0,a,b);loss=clean_fuse(loss_a,loss_b) if loss_a.Solids() and loss_b.Solids() else loss_a
 k=keys()[20];fullcap=box(-11.2,11.2,-11.2,11.2,10.,23.3).rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0));print('cap loss',overlaps(loss,fullcap),flush=True)
 from OCP.BRepExtrema import BRepExtrema_DistShapeShape
 for path in [ROOT/'wiring-native/out/right-thumb-all-stacked-miter-tool.step',Path('../../center-thumb-u/out/thumb-native-center-tool.step')]:
  s=load(path);d=BRepExtrema_DistShapeShape(loss.wrapped,s.wrapped);d.Perform();print('wire wall',path.name,d.Value(),flush=True)
 a=checked_cut(a,h,'world X center head');a=checked_cut(a,sh,'world X center shaft');b=checked_cut(b,pi,'world X side pilot')
 fit=dict(screw=[overlaps(screw,q) for q in [a,b]],driver=overlaps(driver,a),heater=overlaps(heater,b),mating=overlaps(a,b));print('WORLD X FIT',fit,flush=True)
 for n,s in [('center',a),('side',b)]:cq.exporters.export(s,str(dest/(n+'-REVIEW.step')));s.exportStl(str(dest/(n+'-RAW-REVIEW.stl')),.025,.1)
 for dx in [.05,.25,.5,1,2,4,8,12]:print('WORLD X extraction',dx,overlaps(a,b.translate((dx,0,0))),flush=True)
if __name__=='__main__':main()
