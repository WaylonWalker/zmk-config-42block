#!/usr/bin/env python3
"""Actual native raw STL section visualization at X=0 and Z=1.3 mm.
No authored silhouettes or AI images: raster occupancy from the delivered raw
CAD tessellations. Same axis scale for before/after. Red is identified sampled
unsupported continuous island; teal is retained physical material.
"""
import argparse,hashlib
from pathlib import Path
import numpy as np
from scipy.ndimage import label
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def mesh(p):
 r=vtk.vtkSTLReader();r.SetFileName(str(p));r.Update();return r.GetOutput()
def yz(poly):
 # Right-handed cyclic permutation of coordinates for cross-sectional display only.
 m=vtk.vtkMatrix4x4();m.Zero();m.SetElement(0,1,1);m.SetElement(1,2,1);m.SetElement(2,0,1);m.SetElement(3,3,1)
 t=vtk.vtkTransform();t.SetMatrix(m);f=vtk.vtkTransformPolyDataFilter();f.SetInputData(poly);f.SetTransform(t);f.Update();return f.GetOutput()
def sample(poly,z,extent,d=.025):
 x0,x1,y0,y1=extent;nx=round((x1-x0)/d);ny=round((y1-y0)/d)
 st=vtk.vtkPolyDataToImageStencil();st.SetInputData(poly);st.SetOutputOrigin(x0+d/2,y0+d/2,z);st.SetOutputSpacing(d,d,1);st.SetOutputWholeExtent(0,nx-1,0,ny-1,0,0)
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(st.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update()
 return vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(ny,nx).astype(bool)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()[:12]
def draw(a,data,extent,title,xlabel,ylabel):
 a.imshow(data,origin='lower',extent=extent,interpolation='nearest',aspect='equal',cmap=ListedColormap(['#f4f1e9','#214c58','#f47460','#a6d7ba']),vmin=0,vmax=3)
 a.set_title(title,loc='left',fontweight='bold',fontsize=13,color='#214c58');a.set_xlabel(xlabel);a.set_ylabel(ylabel);a.grid(alpha=.16,linewidth=.5)
 for s in a.spines.values():s.set_color('#d5d4ca')

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('before',type=Path);p.add_argument('after',type=Path);p.add_argument('--variant',choices=('paired','ramp'),default='paired');p.add_argument('--output',required=True,type=Path);a=p.parse_args()
 B=mesh(a.before);A=mesh(a.after);section=(-77.4,-71.9,0,5 if a.variant=='ramp' else 3.6);plan=(-14,8,-77.,-72.)
 b=sample(yz(B),0,section);c=sample(yz(A),0,section)
 before=b.astype(np.uint8);after=c.astype(np.uint8);after[b&~c]=3
 # Highlight actual material in the particular reported strip at the sampled midplane.
 xarr=section[0]+.0125+np.arange(before.shape[1])*.025;yarr=section[2]+.0125+np.arange(before.shape[0])*.025
 strip=(xarr[None,:]>=-74.6)&(xarr[None,:]<=-74.2)&(yarr[:,None]>=1.275)&(yarr[:,None]<=1.325)&b
 before[strip]=2
 b2=sample(B,1.3,plan);c2=sample(A,1.3,plan);prior=sample(B,1.1,plan);labels,n=label(b2)
 overlap=np.bincount(labels[b2&prior],minlength=n+1);counts=np.bincount(labels.ravel(),minlength=n+1)
 xs=plan[0]+.0125+np.arange(b2.shape[1])*.025;ys=plan[2]+.0125+np.arange(b2.shape[0])*.025
 target=(xs[None,:]>=-8.8)&(xs[None,:]<=2.2)&(ys[:,None]>=-74.65)&(ys[:,None]<=-74.15)
 ids=[k for k in np.unique(labels[target])if k and overlap[k]==0];assert ids,'expected actual floating strip from verified before'
 q=max(ids,key=lambda k:counts[k]);island=labels==q
 bimg=b2.astype(np.uint8);bimg[island]=2;cimg=c2.astype(np.uint8);cimg[b2&~c2]=3
 fig,ax=plt.subplots(2,2,figsize=(14,10),gridspec_kw={'height_ratios':[1,1]});fig.patch.set_facecolor('#faf8f3')
 draw(ax[0,0],before,section,'BEFORE · actual native X=0 section','World Y (mm)','Print Z (mm)')
 draw(ax[0,1],after,section,'AFTER · native one-sided ramp' if a.variant=='ramp' else 'AFTER · native merged roof','World Y (mm)','Print Z (mm)')
 for aa in ax[0]:aa.axhline(1.3,color='#f47460',linestyle='--',linewidth=.9);aa.axhline(.8,color='#547b73',linestyle=':',linewidth=.8)
 ax[0,0].annotate('Separate roofs leave\nfloating ridge',xy=(-74.4,1.3),xytext=(-77.2,2.95),arrowprops={'arrowstyle':'->','color':'#f47460'},color='#a53626',fontsize=10)
 if a.variant=='ramp':
  ax[0,1].annotate('One-sided 45° roof\nopens into existing void',xy=(-73.55,4.15),xytext=(-77.2,4.55),arrowprops={'arrowstyle':'->','color':'#287550'},color='#287550',fontsize=10)
 else:
  ax[0,1].annotate('45° merged roof\npeak Z3.1',xy=(-74.6,3.1),xytext=(-77.2,3.35),arrowprops={'arrowstyle':'->','color':'#287550'},color='#287550',fontsize=10)
 draw(ax[1,0],bimg,plan,f'BEFORE · Z1.3 island ≈ {island.sum()*.025**2:.2f} mm²','World X (mm)','World Y (mm)')
 draw(ax[1,1],cimg,plan,'AFTER · native relieved region','World X (mm)','World Y (mm)')
 fig.suptitle('Macro15 · exact local native raceway roof correction',x=.07,y=.98,ha='left',fontsize=23,fontweight='bold',color='#214c58')
 fig.text(.07,.93,'Dark teal = actual retained material   ·   red = sampled isolated strip   ·   green = new local void',fontsize=12,color='#214c58')
 fig.text(.07,.035,f'Actual native STL section sampling, XY 0.025 mm. Before SHA {digest(a.before)} · After SHA {digest(a.after)}. Geometric proof only; physical print still pending.',fontsize=10,color='#214c58')
 fig.tight_layout(rect=[.04,.07,.98,.90]);fig.savefig(a.output,dpi=170,facecolor=fig.get_facecolor());plt.close(fig)
if __name__=='__main__':main()
