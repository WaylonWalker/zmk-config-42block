"""Native infinitesimal interference/contact witness and ideal frictionless wrench audit."""
from determinate import *
import numpy as np
def contact(a,b,axis,eps=.005):
 d=[0.,0.,0.];d[axis]=-eps;q=a.intersect(b.translate(d)).clean();out=[]
 for s in q.Solids():
  v=s.Volume()
  if v<1e-11:continue
  p=list(s.Center().toTuple());p[axis]+=eps/2;bb=s.BoundingBox()
  out.append(dict(axis='XYZ'[axis],area=v/eps,center=p,bounds=[bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax],volume=v))
 return out
def audit(p,a,b,pose=(0,0,0)):
 b=b.translate(pose);rows=[]
 for axis in [2,0,1]:
  q=contact(a,b,axis);rows.extend(q);print('CONTACT','XYZ'[axis],q,flush=True)
 ns={'X':[1,0,0],'Y':[0,1,0],'Z':[0,0,1]}
 # Exactly 3-2-1 independent isolated normal contacts, no extras.
 counts={k:sum(x['axis']==k for x in rows) for k in ns};print('CONTACT COUNTS',counts,flush=True)
 result=dict(rows=rows,counts=counts)
 if counts!={'X':2,'Y':1,'Z':3}:return result
 N=np.asarray([ns[x['axis']] for x in rows],float);P=np.asarray([x['center'] for x in rows]);M=np.vstack([N.T,np.cross(P,N).T])
 n=np.array(p.n.toTuple());s=np.array(p.s.toTuple());r=s+n*(p.grip+p.insert_len/2)+np.asarray(pose)
 rhs=np.r_[n,np.cross(r,n)];w=np.linalg.solve(M,rhs)
 result.update(rank=int(np.linalg.matrix_rank(M)),reaction_fractions=w.tolist(),wrench_residual=float(np.linalg.norm(M@w-rhs)),force_components=n.tolist(),insert_centroid=r.tolist(),all_compressive=bool(min(w)>0))
 print('WRENCH',result['rank'],result['reaction_fractions'],result['wrench_residual'],result['all_compressive'],flush=True)
 return result
if __name__=='__main__':
 p=P();a,b=parts(p);h,sh,pi,*_=hardware(p);a=a.cut(h,sh).clean();b=b.cut(pi).clean();r=audit(p,a,b);Path('datum-report.json').write_text(json.dumps(r,indent=2))
