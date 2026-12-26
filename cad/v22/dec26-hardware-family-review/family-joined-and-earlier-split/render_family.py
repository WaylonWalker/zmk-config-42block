"""Dimensioned family comparison from native generated stock sections.
Source dimensions and native seam path, no original reference visuals.
"""
from family import *
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,FancyArrowPatch
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
def boundary_from_stock(path):
 s=cq.importers.importStep(str(path)).solids().val()
 # Actual source-generated native stock section near build-plane, preserving
 # R15 outside fillet outline. This STEP is our generated output, not reference.
 op=BRepAlgoAPI_Section(s.wrapped,gp_Pln(gp_Pnt(0,0,.1),gp_Dir(0,0,1)));op.Build()
 es=cq.Shape.cast(op.Shape()).Edges()
 if not es:return None
 # Native section edge list is not traversal ordered. Stitch endpoints
 # by exact adjacency before drawing; this does not edit any CAD.
 chains=[]
 for e in es:
  vs=e.sample(max(2,int(e.Length()/1.1)+1))[0]
  chains.append([(v.x,v.y) for v in vs])
 pts=chains.pop(0)
 while chains:
  idx,opt=min(((i,j) for i in range(len(chains)) for j in (0,-1)),
              key=lambda t:np.linalg.norm(np.array(pts[-1])-chains[t[0]][t[1]]))
  chain=chains.pop(idx)
  if opt==-1:chain=chain[::-1]
  gap=np.linalg.norm(np.array(pts[-1])-chain[0])
  assert gap<1e-4,gap
  pts.extend(chain[1:])
 assert np.linalg.norm(np.array(pts[-1])-pts[0])<1e-4
 return pts
def rect(k,w=18):
 a=np.array([[-w/2,-w/2],[w/2,-w/2],[w/2,w/2],[-w/2,w/2]])
 ang=np.deg2rad(k['rotation']);rot=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]])
 return a@rot.T+np.array([k['x'],k['y']])
def main():
 fig,axs=plt.subplots(2,2,figsize=(15,10),facecolor='#f4f3ef')
 fig.suptitle('PORTA JOHN  /  Native dimensional family',fontsize=24,fontweight='bold',color='#1b2932',y=.985)
 labels={'original42':('42 ORIGINAL','6 × 3 + 3 thumbs per hand'),
         'wide36':('36 FULL WIDTH','5 × 3 + 3 thumbs • +9.5 mm outward per hand'),
         'narrow36':('36 NARROW','5 × 3 + 3 thumbs • 19 mm shorter each side'),
         'extended54':('54 EXTENDED','6 × 4 + 3 thumbs • rear row added')}
 for ax,n in zip(axs.flat,PRESETS):
  s=family_spec(n);name,subtitle=labels[n];ax.set_facecolor('#f4f3ef')
  path=Path('proof')/n/'stock.step';actual=boundary_from_stock(path) if path.exists() else None
  outline=actual or s['nominal_outline_mm']
  stockpatch=Polygon(outline,closed=True,facecolor='#dce4e7',edgecolor='#344e60',linewidth=1.15);ax.add_patch(stockpatch)
  for k in s['keys']:
   ax.add_patch(Polygon(rect(k),closed=True,facecolor='#aabcc6' if k['profile']=='standard' else '#d5a66c',edgecolor='#243947',linewidth=.75))
   ax.text(k['x'],k['y'], 'T' if k['profile']=='saddle' else '',ha='center',va='center',fontsize=5,color='#553f26')
  if n=='wide36':
   # Outline omitted original outer column on full-size chassis.
   full=locations('original42');missing=[k for k in full if k['col']==5]
   for k in missing:ax.add_patch(Polygon(rect(k),closed=True,fill=False,edgecolor='#b76c43',linestyle='--',linewidth=.9))
   ax.text(149,66,'original outer\ncolumn removed',ha='center',fontsize=7,color='#8a4d32')
   ax.annotate('',(103,84),(93.5,84),arrowprops=dict(arrowstyle='->',color='#516270',lw=1.2))
   ax.annotate('',(-103,84),(-93.5,84),arrowprops=dict(arrowstyle='->',color='#516270',lw=1.2))
   ax.text(0,84,'+9.5 mm each',ha='center',va='center',fontsize=8,color='#516270')
  _,es,_=seam_path(n)
  for sign in (-1,1):
   for e in es:
    ps=e.sample(max(2,int(e.Length()/1.5)+1))[0];line=ax.plot([sign*v.x for v in ps],[v.y for v in ps],color='#b44956',lw=1.2,ls='--')[0];line.set_clip_path(stockpatch)
  w=s['stock_width_mm'];d=s['stock_depth_mm'];ymin=s['stock_parameters']['front_y']-s['stock_parameters']['wrist_depth'];ymax=s['stock_parameters']['back_y']
  yy=ymin-12;xx=w/2+7
  ax.annotate('',(-w/2,yy),(w/2,yy),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#334957'));ax.text(0,yy-7,f'{w:g} mm',ha='center',fontsize=11,fontweight='bold',color='#334957')
  ax.annotate('',(xx,ymin),(xx,ymax),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#334957'));ax.text(xx+5,(ymin+ymax)/2,f'{d:g} mm',ha='left',va='center',rotation=90,fontsize=10,color='#334957')
  ax.text(-185,106,name,ha='left',va='bottom',fontsize=16,fontweight='bold',color='#213a47')
  ax.text(-185,98,subtitle,ha='left',va='bottom',fontsize=9.4,color='#53616b')
  if actual is None:ax.text(-175,-105,'source-outline preview, stock proof pending',fontsize=7,color='#96392f')
  else:ax.text(-175,-105,'actual native stock section at z=0.1 mm',fontsize=7,color='#53616b')
  ax.set_xlim(-199,204);ax.set_ylim(-137,119);ax.set_aspect('equal');ax.axis('off')
 fig.text(.5,.018,'19 mm pitch • original 140 mm shoulder datum • 6° cluster yaw  |  18 mm cap envelopes • gold = thumb • red = seam proposal',ha='center',fontsize=11,color='#344e60')
 fig.tight_layout(rect=(0,.04,1,.955),pad=.8)
 fig.savefig('porta-john-family-dimensions.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
if __name__=='__main__':main()
