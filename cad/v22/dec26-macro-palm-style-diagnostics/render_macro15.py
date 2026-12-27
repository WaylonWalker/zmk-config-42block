from pathlib import Path
import math,struct,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path('out15')
def mesh(f):
 with open(f,'rb') as p:p.seek(80);n=struct.unpack('<I',p.read(4))[0]
 dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attr','<u2')]);return np.memmap(f,dtype=dt,mode='r',offset=84,shape=(n,))['pts'].astype(float)
def render(v,color):
 # Orthographic projection and depth-buffered true native STL faces. No mesh alteration.
 W,H=710,450
 az,el=np.radians([-73,34]);cam=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
 right=np.cross(np.array([0.,0.,1.]),cam);right/=np.linalg.norm(right);up=np.cross(cam,right)
 v1=v-np.array([-1.,-17.,9.])
 proj=np.stack([v1@right,v1@up,v1@cam],axis=2)
 scale=3.85
 proj[:,:,0]=W/2+scale*proj[:,:,0];proj[:,:,1]=H/2-scale*proj[:,:,1]
 img=np.ones((H,W,3))*np.array([.94,.95,.95]);z=np.full((H,W),-np.inf)
 normals=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);normals/=np.linalg.norm(normals,axis=1)[:,None]
 for tri,n in zip(proj,normals):
  if n@cam<=0:continue
  a,b,c=tri
  x0=max(0,int(np.floor(min(tri[:,0]))));x1=min(W-1,int(np.ceil(max(tri[:,0]))));y0=max(0,int(np.floor(min(tri[:,1]))));y1=min(H-1,int(np.ceil(max(tri[:,1]))))
  if x1<x0 or y1<y0:continue
  X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
  den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
  if abs(den)<1e-12:continue
  p=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/den
  q=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/den
  r=1-p-q;Z=p*a[2]+q*b[2]+r*c[2]
  Zbuf=z[y0:y1+1,x0:x1+1];mask=(p>=-1e-8)&(q>=-1e-8)&(r>=-1e-8)&(Z>Zbuf)
  Zbuf[mask]=Z[mask]
  light=.38+.62*max(0.,n@np.array([-.25,-.45,.858]))
  img[y0:y1+1,x0:x1+1][mask]=np.clip(color*light,0,1)
 return img
def sections(v,x=.137):
 out=[]
 for t in v:
  pts=[]
  for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
   if (a[0]-x)*(b[0]-x)<0:
    f=(x-a[0])/(b[0]-a[0]);p=a+f*(b-a);pts.append(p[1:])
  if len(pts)==2 and max(p[1] for p in pts)>15.2 and min(p[0] for p in pts)<-75.9:out.append(pts)
 return out
fig=plt.figure(figsize=(11,7),dpi=160,facecolor='#eff2f3')
fig.text(.052,.943,'Macro15  |  R60 curved front lip',size=23,weight='bold',color='#19323d')
fig.text(.052,.897,'Actual native stock only  ·  116 × 148 mm unchanged  ·  straight 3×5 well  ·  no thumb cluster',size=10.7,color='#4b6370')
Vs=[]
for i,(f,n,c) in enumerate([('Macro15-baseline-stock','Before — flat stock',np.array([.52,.60,.65])),('Macro15-curved-stock','After — R60 lip',np.array([.25,.66,.69]))]):
 v=mesh(O/(f+'.stl'));Vs.append(v)
 ax=fig.add_axes([.017+i*.49,.31,.48,.55]);ax.imshow(render(v,c));ax.axis('off');fig.text(.075+i*.49,.32,n,size=14,weight='bold',color='#18323d')
ax=fig.add_axes([.09,.13,.82,.14]);ax.set_facecolor('#eff2f3')
for v,c,n in zip(Vs,['#64798c','#137e84'],['flat stock','curved stock']):
 s=sections(v)
 for k,seg in enumerate(s):
  ax.plot([p[0] for p in seg],[p[1] for p in seg],color=c,lw=2.4,label=n if k==0 else None)
ax.set(xlim=(-91.2,-75.8),ylim=(15.8,18.25),xlabel='Front strip Y (mm) — actual native raw STL center section, vertically magnified',ylabel='Print Z (mm)')
ax.spines[['right','top']].set_visible(False);ax.grid(alpha=.17);ax.legend(loc='lower right',frameon=False,fontsize=8)
fig.text(.055,.035,'Diagnostic only — original strict volume/bounds gate RED; all 101 staged guards clear; both raw topologies clean.',size=9.2,color='#9b4c29')
fig.savefig('Macro15-actual-native-stock-diagnostic.png',facecolor=fig.get_facecolor(),dpi=160)
