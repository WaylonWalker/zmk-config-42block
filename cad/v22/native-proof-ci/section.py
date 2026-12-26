"""Two actual source-key-local XZ diagnostic sections from the raw V9a side STL.
No geometry editing, repair, original reference or exported body cut.
"""
import struct,math,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
source=Path('../right-native-v9a.stl')
key=next(p for p in json.load(open('../cap-layout.json'))['placements'] if p['hand']=='right' and p['key']==1)
dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attr','<u2')])
with source.open('rb') as f:f.seek(80);n=struct.unpack('<I',f.read(4))[0]
t=np.fromfile(source,dtype=dt,offset=84,count=n)['pts'].astype(float)
a=math.radians(key['rotation']);c,s=math.cos(a),math.sin(a);x=t[:,:,0]-key['x'];y=t[:,:,1]-key['y'];t[:,:,0]=x*c+y*s;t[:,:,1]=-x*s+y*c
xs=np.linspace(-12.5,12.5,1000);zs=np.linspace(-.25,12.2,520)
def section(plane):
 ss=t[(t[:,:,1].min(1)<plane)&(t[:,:,1].max(1)>plane)];pts=[];ids=[]
 for i,j in [(0,1),(1,2),(2,0)]:
  A,B=ss[:,i],ss[:,j];m=((A[:,1]<plane)&(B[:,1]>plane))|((B[:,1]<plane)&(A[:,1]>plane));ids.append(np.where(m)[0]);pts.append((A[m]+((plane-A[m,1])/(B[m,1]-A[m,1]))[:,None]*(B[m]-A[m]))[:,[0,2]])
 pts=np.concatenate(pts);assert len(pts)==2*len(ss);seg=pts[np.argsort(np.concatenate(ids))].reshape(-1,2,2);A,B=seg[:,0],seg[:,1]
 mask=np.zeros((len(zs),len(xs)),bool)
 for j,z in enumerate(zs):
  hit=((A[:,1]<=z)&(B[:,1]>z))|((B[:,1]<=z)&(A[:,1]>z));a,b=A[hit],B[hit];xx=a[:,0]+(z-a[:,1])/(b[:,1]-a[:,1])*(b[:,0]-a[:,0]);mask[j]=np.searchsorted(np.sort(xx),xs,side='right')%2==1
 return seg,mask
def void_near(mask,xy,region):
 xx,zz=np.meshgrid(xs,zs); good=(~mask)&(xx>=region[0])&(xx<=region[1])&(zz>=region[2])&(zz<=region[3]);d=np.where(good,(xx-xy[0])**2+(zz-xy[1])**2,np.inf);j,i=np.unravel_index(np.argmin(d),d.shape);assert np.isfinite(d[j,i]);return float(xs[i]),float(zs[j])
fig,axs=plt.subplots(1,2,figsize=(17,8.6),facecolor='#101b27')
meta=[]
for ax,plane,title in zip(axs,[.101,5.101],['A · Near-center pin / rail section','B · Rear socket / web section']):
 seg,mask=section(plane);meta.append({'local_y_mm':plane,'section_segments':len(seg)})
 ax.set_facecolor('#172936');ax.imshow(mask,origin='lower',extent=[xs[0],xs[-1],zs[0],zs[-1]],aspect='equal',interpolation='nearest',cmap=ListedColormap(['#162b3a','#7cd0d2']))
 for p,q in seg:
  if max(p[0],q[0])>=xs[0] and min(p[0],q[0])<=xs[-1]:ax.plot([p[0],q[0]],[p[1],q[1]],color='#c7f6eb',lw=.6)
 ax.set_xlim(xs[0],xs[-1]);ax.set_ylim(zs[0],zs[-1]);ax.grid(color='#7898ab',alpha=.16,linewidth=.55);ax.set_xticks([-12,-8,-4,0,4,8,12]);ax.set_yticks([0,3.35,7.35,8.35,10.1,12]);ax.tick_params(colors='#bed4e3',labelsize=10)
 for s in ax.spines.values():s.set_color('#526c7d')
 ax.set_title(title+f'  |  Y={plane} mm',fontsize=15,color='#c5deeb',fontweight='bold',pad=12,loc='left')
 ax.set_xlabel('Key-local X (mm)',color='#bed4e3',labelpad=7,fontsize=12);ax.set_ylabel('Z above stock base (mm)',color='#bed4e3',labelpad=7,fontsize=12)
 ax.axhline(10.1,color='#f5bb72',lw=.9,ls='--',alpha=.8);ax.axhline(3.35,color='#f5bb72',lw=.8,ls=':',alpha=.8)
 def label(text,xy,xytext):
  ax.annotate(text,xy=xy,xytext=xytext,textcoords='data',color='#f2d6aa',fontsize=9.5,fontweight='bold',ha='left',va='center',arrowprops={'arrowstyle':'->','color':'#f0be80','lw':1},bbox={'boxstyle':'round,pad=.35','facecolor':'#132333','edgecolor':'#7d654d','alpha':.95})
 label('Cap clearance\nZ ≥ 10.1',void_near(mask,(0,11.1),(-3,3,10.4,12)),(-1.6,11.3))
 if plane<1:
  label('Upper MX seat\nclip / housing',(7.15,7.5),(2.7,9.4))
  label('Rail cut',void_near(mask,(-9,4),(-10,-8,2.2,6)),(-11.9,7.2))
  label('Lower pin reliefs',void_near(mask,(0,1.4),(-5,5,.3,2.8)),(-4.6,4.4))
 else:
  label('Upper seat\nZ3.35–10.1',(7.15,7.5),(2.6,9.3))
  label('Rail/web zone',void_near(mask,(-9,4),(-10,-8,2.2,6)),(-11.9,7.3))
  label('Lower socket relief\n(provisional V9a)',void_near(mask,(0,2.5),(-7,7,.3,3.2)),(-3.6,5.0))
fig.text(.055,.94,'PORTA JOHN · ACTUAL NATIVE V9a SECTIONS',color='#8de7d1',fontsize=16,fontweight='bold')
fig.text(.055,.89,'Full switch cutter: upper + lower in one solid side',color='#edf6fa',fontsize=27,fontweight='bold')
fig.text(.055,.85,f'Right key 1 · actual {n:,} STL triangles · exact source-local transform, yaw {key["rotation"]:.0f}° · two diagnostic planes only',color='#acc2d0',fontsize=12)
fig.text(.055,.10,'TEAL = actual solid material',color='#7cd0d2',fontsize=14,fontweight='bold')
fig.text(.33,.10,'DARK = actual section void / cavity',color='#acc2d0',fontsize=14)
fig.text(.055,.05,'No physical fit, support-free print or exact original lower-shape certification. Sections are visualization only; no repo geometry cut.',color='#acc2d0',fontsize=11)
fig.subplots_adjust(left=.075,right=.96,bottom=.20,top=.79,wspace=.18)
fig.savefig('portajohn-v9a-native-section-proof.png',dpi=145,facecolor=fig.get_facecolor());plt.close(fig)
json.dump({'source':source.name,'triangles':n,'source_key':key,'sections':meta,'scope':'actual STL plane intersection parity material trace, visualization only'},open('section-proof.json','w'),indent=2)
print(meta)
