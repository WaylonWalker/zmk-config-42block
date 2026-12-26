"""Native BRep source row trace diagram over actual case underside section.
No image-inferred geometry. Route tools show genuine generated channel geometry.
"""
import numpy as np,json,math,pathlib,struct,matplotlib,sys
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection,PolyCollection
from row_route_native import R,P,Trace,pts,row_tools,layout,rotate
def tri(data):
 n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
 return np.frombuffer(data[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float)
def section(t,z):
 tr=t[(t[:,:,2].min(1)<z)&(t[:,:,2].max(1)>z)]
 ls=[]
 for u in tr:
  p=[]
  for i in range(3):
   a,b=u[i],u[(i+1)%3]
   if (a[2]-z)*(b[2]-z)<0:
    p.append((a+(b-a)*(z-a[2])/(b[2]-a[2]))[:2])
  if len(p)==2 and np.linalg.norm(p[0]-p[1])>1e-10:ls.append(p)
 return np.asarray(ls)
out=R/'out';z=.90013
before=tri((P/'rim-chamfer-proof/right-rim-chamfer-v1.stl').read_bytes())
fig,ax=plt.subplots(figsize=(11,8),layout='constrained')
ax.add_collection(LineCollection(section(before,z),colors='#9196a4',lw=.6,alpha=.75,label='Actual native underside section (before)'))
from dataclasses import replace
r=2;t,bs=row_tools(r,replace(Trace(),transition_mode='right') if len(sys.argv)>1 else Trace())
for shape,color,label in [(t,'#16876b','Original-axis row trunk')]+[(b,'#3766b2','Source branch') for _,_,b in bs]:
 vertices,faces=shape.tessellate(.03,.15);v=np.array([x.toTuple() for x in vertices]);triangles=v[np.array(faces)]
 ax.add_collection(LineCollection(section(triangles,z),colors=color,lw=2,alpha=.95,label=label))
for k,col,b in bs:
 key=layout()[k-1];ax.text(key['x'],key['y']-3,f'K{k}',fontsize=8,ha='center')
# Actual source seam curve from native analytic path; numerical plotting samples
# only for visualization. Mark M4 trial axes, not a clearance certification.
from seam_native import wire
w,_,_=wire();samples=[w.positionAt(s,'length') if False else w.positionAt(s) for s in np.linspace(0,1,300)];ax.plot([p.x for p in samples],[p.y for p in samples],'--',color='#666',lw=1,label='Original seam centerline')
ax.scatter([108.587827,57.4019],[72.35,-43],marker='x',color='#e36f2d',s=70,label='M4 candidate station (review)')
after_path=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else out/'right-top-row-integrated.stl'
status='SOURCE-AXIS CANDIDATE OVERLAY — not yet valid case cut'
if after_path.exists():
 after=tri(after_path.read_bytes());ax.add_collection(LineCollection(section(after,z),colors='#24416c',alpha=.45,lw=.75,label='Actual post-cut section'))
 status='ACTUAL NATIVE SOURCE-AXIS ROW CUT — review only'
ax.set(xlim=(42,182),ylim=(25,79),aspect='equal',xlabel='World X (mm)',ylabel='World Y (mm)',title='Top-right six-key underside row at Z=.90013mm\n'+status)
handles,labels=ax.get_legend_handles_labels();seen={};[(seen.setdefault(l,h)) for h,l in zip(handles,labels)];ax.legend(seen.values(),seen.keys(),loc='lower right',fontsize=8);ax.grid(alpha=.15)
fig.savefig(out/('right-top-row-miter-geometry.png' if len(sys.argv)>1 else 'right-top-row-geometry.png'),dpi=180)
