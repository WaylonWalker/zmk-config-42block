"""Tolerance successor: continuous global-X plan taper on both rail ends, preserving
original source material. Source cap ownership changes but functional loss excluded.
Conservative actual route guard derived from exact source tool slice bounds.
Review experimental: never full assembly release.
"""
from front_vertical_world_x import *
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
dest=Path('front-vertical-world-x-taper-proof');dest.mkdir(exist_ok=True)
pp=p
routes=[ROOT/'wiring-native/out/right-thumb-all-stacked-miter-tool.step',Path('../../center-thumb-u/out/thumb-native-center-tool.step')]
def xy_profile(points,z0,z1):
 return cq.Workplane('XY').workplane(offset=z0).polyline(points).close().extrude(z1-z0).val()
def tapered_mask(clear):
 c=pp.clearance if clear else 0.;reach=pp.side_reach+c;z0=pp.interface-c;zt=pp.upper+c;yi=pp.inner_rail-c;end=9+c;land=5.4+c
 # Positive X monotonic continuous Y ends. At x=8 only the existing side source
 # remains. Rail width at x=-reach remains 5.4-4.35=1.05mm minimum nominal.
 wedge=xy_profile([(-reach,-land),(8,-end),(8,end),(-reach,land)],-.2,23.1)
 pts=[(8,0),(8,zt),(-reach,zt),(-reach,z0),(.2-c,0)]
 q=[extrude_xz(pts,ya,yb) for ya,yb in [(-end,-yi),(yi,end)]]
 q.append(box(-reach,8,-end,end,z0,zt));q.append(extrude_xz([(-reach,zt),(8,zt),(8,22.8),(.2-c,22.8)],-end,end))
 s=q[0].fuse(*q[1:]).clean().intersect(wedge).clean()
 if clear:
  for ya,yb in [(-3.8,-2.75),(2.75,3.8)]:
   pad=box(pp.x-2.5,pp.x+1.8,ya,yb,pp.interface-pp.clearance-.08,pp.interface);s=s.cut(pad).clean()
 assert s.isValid() and len(s.Solids())==1
 return T(s)
def low_wire_protect(cd):
 # Exact source route cross-section bounds; each tile inflated .85 in XY and
 # conservatively protected all low Z to4.1. No route mesh reconstruction.
 Q=[load(path) for path in routes];margin=.85;guards=[]
 for y0 in np.arange(-24,-3,.6):
  y1=y0+.6;xs=[]
  slab=box(25,65,float(y0-margin),float(y1+margin),-.3,3.1)
  for route in Q:
   if overlaps(route,slab)>1e-9:
    r=intersect(route,slab);bb=r.BoundingBox();xs.extend([bb.xmin,bb.xmax])
  if xs:guards.append(box(min(xs)-margin,max(xs)+margin,float(y0),float(y1),-.2,4.1))
 print('actual native wire guard tiles',len(guards),flush=True)
 for i,q in enumerate(guards):
  if overlaps(cd,q)>1e-9:cd=checked_cut(cd,q,'source route guard tile '+str(i))
 return cd
def main():
 # Current full actual source, larger global-axis ROI covers all tapered wings.
 A=load(C);B=load(ROOT/'wiring-native/out/right-source-access-controller-functional.step');rr=box(28,64,-26,-2,-.15,23.15)
 a0=intersect(A,rr);b0=intersect(B,rr);print('actual larger ROI bodies',len(a0.Solids()),len(b0.Solids()),flush=True)
 assert a0.isValid() and b0.isValid() and len(a0.Solids())==len(b0.Solids())==1
 h,sh,pi,g,bg,screw,driver,heater=[imp(n) for n in ['h','sh','pi','g','bg','screw','driver','heater']]
 mb=tapered_mask(False);ma=tapered_mask(True);_,capwide=protection(g)
 cd=checked_cut(ma,mb,'taper clearance-only differential');cd=checked_cut(cd,capwide,'taper preserve full source cap/rim');cd=low_wire_protect(cd);ma=mb.fuse(cd).clean()
 # Exact source material loss witness independently, no coincident whole-source subtraction.
 loss=intersect(a0,cd);print('taper actual native clearance loss',loss.Volume(),len(loss.Solids()),flush=True)
 k=keys()[20];fullcap=box(-11.2,11.2,-11.2,11.2,10.,23.3).rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0));cl=overlaps(loss,fullcap)
 walls=[]
 for path in routes:
  q=load(path);d=BRepExtrema_DistShapeShape(loss.wrapped,q.wrapped);d.Perform();walls.append([path.name,d.Value()]);print('taper actual source wire wall',walls[-1],flush=True)
 print('taper cap loss',cl,flush=True)
 cq.exporters.export(loss,str(dest/'clearance-only-native-source-loss.step'))
 if cl>1e-5 or min(v for _,v in walls)<.8:return
 transfer=intersect(a0,mb);stock=load(ROOT/'deliver/native-outer-stock.step');gap=intersect(intersect(stock,mb),seam_tool(Seam(gap=.2)))
 for n,w in source_tools():
  if overlaps(gap,w)>1e-7:gap=checked_cut(gap,w,'taper original slit protected '+n)
 gap=checked_cut(gap,T(box(-15,12,-12,12,14.1,23.2)),'taper preserve high original slit')
 a=checked_cut(a0,ma,'taper actual center receiving clearance')
 b=checked_add(b0,g,'taper actual side insert root');b=addparts(b,transfer,'taper source transfer');b=addparts(b,gap,'taper source slit bridge')
 gm=g.cut(b).Volume();bm=bg.cut(a).Volume();mate=overlaps(a,b);print('TAPER PREDRILL',len(a.Solids()),len(b.Solids()),gm,bm,mate,flush=True)
 for n,q in [('center-source',a0),('side-source',b0),('center-clearance',ma),('side-transfer',transfer),('gap-restore',gap),('center-before-drill',a),('side-before-drill',b)]:cq.exporters.export(q,str(dest/(n+'.step')))
 if len(a.Solids())!=1 or len(b.Solids())!=1 or max(gm,bm,mate)>1e-5:return
 a=checked_cut(a,h,'taper center head');a=checked_cut(a,sh,'taper center shaft');b=checked_cut(b,pi,'taper side pilot');fit=dict(screw=[overlaps(screw,q) for q in [a,b]],driver=overlaps(driver,a),heater=overlaps(heater,b),mating=overlaps(a,b));print('TAPER FIT',fit,flush=True)
 for n,q in [('center',a),('side',b)]:cq.exporters.export(q,str(dest/(n+'-REVIEW.step')));q.exportStl(str(dest/(n+'-RAW-REVIEW.stl')),.025,.1)
 for dx in [.05,.25,.5,1,2,4,8,12]:print('TAPER extraction',dx,overlaps(a,b.translate((dx,0,0))),flush=True)
 for axis in ['y','z']:
  for e in [-.15,.15]:
   for dx in [0,.15,.3,.5,.75,1.]:
    q=b.translate((dx,e if axis=='y' else 0,e if axis=='z' else 0));m=overlaps(a,q);print('TAPER perturbation',axis,e,dx,m,overlaps(screw,q),flush=True)
    if m<1e-5:break
if __name__=='__main__':
 import numpy as np
 main()
