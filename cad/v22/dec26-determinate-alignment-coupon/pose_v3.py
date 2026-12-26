"""Rigid body perturbation geometry only, not a print dimension simulation."""
from determinate import *
p=P();a,b=parts(p);h,sh,pi,*_=hardware(p);a=a.cut(h,sh).clean();b=b.cut(pi).clean();rows=[]
for axis in ['X','Y','Z']:
 for e in [-.10,-.15,.10,.15]:
  for dx in [0,.3,.5]:
   d=[dx,0.,0.];d['XYZ'.index(axis)]+=e
   v=ov(a,b.translate(d));rows.append(dict(type='linear',axis=axis,delta=e,base_dx=dx,collision=v));print(axis,e,dx,v,flush=True)
# Small rotations around actual side insert station, open pose and positive
# Y bias side. These are assembly sensitivity, not self-correct claim.
pt=(p.s+p.n*(p.grip+2)).toTuple()
for axis,vec in [('yaw',(0,0,1)),('pitch',(0,1,0)),('roll',(1,0,0))]:
 end=tuple(a+b for a,b in zip(pt,vec))
 for ang in [-.5,.5,-1.,1.]:
  for dx,dy,dz in [(.5,.2,.15),(1.,.25,.25)]:
   q=b.rotate(pt,end,ang).translate((dx,dy,dz));v=ov(a,q);rows.append(dict(type='rotation',axis=axis,angle=ang,offset=[dx,dy,dz],collision=v));print(axis,ang,dx,dy,dz,v,flush=True)
Path('out/pose-screen.json').write_text(json.dumps(rows,indent=2))
