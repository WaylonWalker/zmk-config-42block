"""Actual native stacked source cavity and native two-height wire guards.
Section from generated BRep tessellation, no rendering-side geometry changes.
Provisional static guard geometry, not installation, bend, terminal, or print.
"""
from pathlib import Path
import numpy as np,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from row_route_native import R,load,fuse
from thumb_row_native import ThumbTrace,tools as row_tools
from thumb_column_native import ThumbColumn,tool as col_tool
from thumb_wire_height_guards import WirePacking
out=R/'out';p=WirePacking();side='right';tool=load(out/'right-thumb-all-stacked-miter-tool.step');angle=math.radians(-6);c,s=math.cos(angle),math.sin(angle)
def triangles(shape):
 vs,fs=shape.tessellate(.012,.08);v=np.asarray([q.toTuple() for q in vs]);x=v[:,0].copy();y=v[:,1].copy();v[:,0]=x*c-y*s;v[:,1]=x*s+y*c;return v[np.asarray(fs)]
def section(shape,x0=75.000137):
 t=triangles(shape);tr=t[(t[:,:,0].min(1)<x0)&(t[:,:,0].max(1)>x0)];ls=[]
 for u in tr:
  p=[]
  for i in range(3):
   a,b=u[i],u[(i+1)%3];d,e=a[0]-x0,b[0]-x0
   if d*e<0:p.append((a+(b-a)*(-d)/(e-d))[[1,2]])
  if len(p)==2:ls.append(p)
 return np.asarray(ls)
def row_shape(d,z):
 t,bs=row_tools(ThumbTrace(diameter=d,z=z),side=side);return fuse(t,*[b for _,b in bs])
def col_shape(d,z):return col_tool(1,side,ThumbColumn(diameter=d,z=z))
fig,ax=plt.subplots(figsize=(8,5),layout='constrained');ax.add_collection(LineCollection(section(tool),colors='#303b42',lw=2.2,label='Actual native stacked source cavity'))
for lab,color,fn,z in [('Row wire','#26876d',row_shape,p.row_center_z),('Column wire','#d77133',col_shape,p.column_center_z)]:
 ax.add_collection(LineCollection(section(fn(p.diameter,z)),colors=color,lw=1.5,linestyle='--',label=f'{lab} 1.30mm guard'))
 ax.add_collection(LineCollection(section(fn(p.wire_od,z)),colors=color,lw=3,label=f'{lab} nominal Ø1mm'))
ax.axhline(0,color='#64676a',ls=':',lw=1.5,label='Nominal case floor Z=0');ax.axhline(3,color='#a66b30',ls=':',lw=1.2,label='Protected switch seat Z≥3');ax.axhspan(1.15,1.45,color='#7a9caa',alpha=.1);ax.set(xlim=(-8,-2),ylim=(-.35,3.2),aspect='equal',xlabel='Local Y (mm)',ylabel='Z (mm)',title='Native stacked thumb cavity at X=75mm (actual source-tool section)');ax.grid(alpha=.2);ax.annotate('0.30mm nominal vertical separation',xy=(-5.6,1.3),xytext=(-7.8,2.95),fontsize=9,arrowprops=dict(arrowstyle='->',color='#666'));ax.annotate('0.15mm nominal wire above floor',xy=(-5.0,.15),xytext=(-3.4,-.15),fontsize=8,ha='right',arrowprops=dict(arrowstyle='->',color='#666'));ax.legend(loc='upper left',bbox_to_anchor=(1.02,1),fontsize=8);fig.suptitle('PORTA JOHN · source thumb wiring height proof\nActual cavity and parametric wire envelopes; no bend/plate/install certification',fontsize=13,fontweight='bold');fig.savefig(out/'thumb-two-height-native-section.png',dpi=180)
