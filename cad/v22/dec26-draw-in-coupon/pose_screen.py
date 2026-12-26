"""Rigid-body datum sensitivity, geometry only; no printer tolerance claim."""
from drawin import *
for c in [.25,.15]:
 p=P(clearance=c);a,b=parts(p);h,sh,pi,*_=hardware(p);a=a.cut(h,sh).clean();b=b.cut(pi).clean()
 for dx,dy,dz in [(0,-.15,0),(0,.15,0),(.3,-.15,0),(.3,.15,0),(0,0,-.1),(0,0,.1),(.2,0,-.1),(.2,0,.1)]:
  print(c,dx,dy,dz,ov(a,b.translate((dx,dy,dz))),flush=True)
