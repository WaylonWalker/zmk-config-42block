"""Independent native power harness paths and guard envelopes (not electrical netlist).
Actual case+assembled native positives used only for read-only clearance. Board
pads and switch pins representative; verify actual device and polarity before wiring.
"""
from pathlib import Path
import sys,math,json,numpy as np,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import overlap,valid,bbox,intersect
V=cq.Vector;D=Path('power-harness/reference13-harness');D.mkdir(exist_ok=True);M=Path('narrow-merged');C=M/'complete';P=M/'original-plate-recess-successor';R=Path('..')
def ld(p):return cq.importers.importStep(str(p)).val()
def vv(p):return V(*map(float,p))
def native_path(pts,desired=3.0):
 a=np.array(pts,float);n=len(a);ts=np.zeros(n);rs=np.zeros(n);theta=np.zeros(n);lengths=np.linalg.norm(np.diff(a,axis=0),axis=1)
 for i in range(1,n-1):
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];theta[i]=math.acos(float(np.clip(u@w,-1,1)));t=math.tan(theta[i]/2)
  if t>1e-8:ts[i]=min(desired*t,.45*lengths[i-1],.45*lengths[i]);rs[i]=ts[i]/t
 es=[];start=a[0]
 for i in range(1,n-1):
  if ts[i]<1e-8:continue
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];x=a[i]-u*ts[i];y=a[i]+w*ts[i];c=x+rs[i]*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+rs[i]*(x+y-2*c)/np.linalg.norm(x+y-2*c)
  if np.linalg.norm(x-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(x)))
  es.append(cq.Edge.makeThreePointArc(vv(x),vv(mid),vv(y)));start=y
 if np.linalg.norm(a[-1]-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(a[-1])))
 w=cq.Wire.assembleEdges(es);assert w.isValid();return w,[float(r)for r in rs if r>1e-8]
def sweep(w,r):
 e=w.Edges()[0];p=e.startPoint();v=e.tangentAt(0);return valid(cq.Solid.sweep(cq.Wire.makeCircle(r,p,v),[],w,makeSolid=True,isFrenet=False),'native insulated witness')
def piece(a,b,r):a=vv(a);b=vv(b);v=b-a;return valid(cq.Solid.makeCylinder(r,v.Length,a,v.normalized()),'native solder clearance envelope')
