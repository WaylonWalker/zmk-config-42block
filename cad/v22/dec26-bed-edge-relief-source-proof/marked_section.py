"""Exact native analytic BRep line intersections across marked palm lobe at
owner-marked world location. Render actual measured cross-section, not fake
bevel illustration. Shows bed-edge relief and plate top mating datum unchanged.
"""
import argparse,json,math
from pathlib import Path
import numpy as np
import cadquery as cq
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Lin,gp_Pnt,gp_Dir
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt

def load(p):q=cq.importers.importStep(str(p)).solids().val();assert q.isValid();return q
def main():
 a=argparse.ArgumentParser();a.add_argument('--proof',type=Path,required=True);a.add_argument('--plate',type=Path,required=True);k=a.parse_args();p=k.proof
 # Actual pixel hit source world x=-105.547002 y=-90.188009; calculate exact
 # authored straight edge from palm outline x=-110 at y=-108, slope .25.
 y=-90.18800858853392;x=-110+(y+108)*.25;nx=4/math.sqrt(17);ny=-1/math.sqrt(17)
 def intersector(shape):
  it=IntCurvesFace_ShapeIntersector();it.Load(shape.wrapped,1e-8);return it
 def rays(it,z):
  it.Perform(gp_Lin(gp_Pnt(x,y,float(z)),gp_Dir(nx,ny,0)), -3.,3.);return sorted(set(round(it.WParameter(i),10)for i in range(1,it.NbPnt()+1)))
 before=intersector(load(p/'marked-left-case-before.step'));after=intersector(load(p/'marked-left-case-after.step'));plate=intersector(load(k.plate));rows=[]
 for z in np.arange(.005,.505,.005):
  u=rays(before,z);v=rays(after,z);assert u and v,(z,u,v);a0=max(u);a1=max(v);expected=max(0.,.3-z);err=abs((a0-a1)-expected);rows.append(dict(z_mm=float(z),before_edge_mm=a0,after_edge_mm=a1,measured_inset_mm=a0-a1,nominal_chamfer_inset_mm=expected,error_mm=err))
 assert max(r['error_mm']for r in rows)<1e-5;plates=[]
 for z in np.arange(-.495,-.0005,.005):
  t=rays(plate,z)
  if t:plates.append(dict(z_mm=float(z),plate_edge_mm=max(t)))
 assert plates
 r=dict(world_anchor=[x,y],world_outward_normal=[nx,ny],max_chamfer_inset_error_mm=max(q['error_mm']for q in rows),rows=[q for q in rows if abs(q['z_mm']*100-round(q['z_mm']*100))<1e-8],plate_rows=[q for q in plates if abs(q['z_mm']*100-round(q['z_mm']*100))<1e-8],source='exact native BRep face rays along authored straight palm lobe normal, before/after actual local source-native CAD, plate separate actual native 2mm source CAD')
 (p/'marked-edge-analytic-section.json').write_text(json.dumps(r,indent=2))
 fig,ax=plt.subplots(figsize=(10.8,7.1));fig.subplots_adjust(top=.73,bottom=.14,left=.12,right=.97);fig.patch.set_facecolor('#101b27');ax.set_facecolor('#192b38');Z=np.array([q['z_mm']for q in rows]);a=np.array([q['before_edge_mm']for q in rows]);b=np.array([q['after_edge_mm']for q in rows]);zz=np.array([q['z_mm']for q in plates]);pp=np.array([q['plate_edge_mm']for q in plates]);ax.fill_betweenx(Z,-1.15,b,color='#83cbd0',label='Case after true native relief');ax.fill_betweenx(Z,b,a,color='#f5b96d',alpha=.8,label='Removed .30 ×45° edge');ax.plot(a,Z,'--',color='#fffaf7',lw=2, label='Before: square bed edge');ax.fill_betweenx(zz,-1.15,pp,color='#929fb6',label='Actual 2mm plate edge, world position');ax.axhline(0,color='#dfe8ef',lw=1.2);ax.annotate('Bed-facing / plate seating Z=0',(-.96,.005),(-1.05,.15),color='white',arrowprops=dict(arrowstyle='->',color='#dce6e8'));ax.set_xlim(-1.1,.15);ax.set_ylim(-.5,.5);ax.set_aspect('equal');ax.set_xlabel('Outward distance from original outer wall (mm)',color='white');ax.set_ylabel('World Z (mm)',color='white');ax.tick_params(colors='white');ax.grid(alpha=.15);leg=ax.legend(loc='lower left',bbox_to_anchor=(0.,1.01),ncol=2,facecolor='#192b38',labelcolor='white',frameon=False,fontsize=9);fig.suptitle('Marked native palm lobe · 0.30 mm first-layer relief',color='#8de7d1',fontsize=17,fontweight='bold',y=.98);fig.text(.5,.02,'Exact analytic source CAD section · not exaggerated geometry · plate contact datum remains unchanged',ha='center',color='#e5e7ea',fontsize=9);fig.savefig(p/'marked-native-edge-section.png',dpi=170,bbox_inches='tight',facecolor=fig.get_facecolor());print('exact ray max error',r['max_chamfer_inset_error_mm'],flush=True)
if __name__=='__main__':main()
