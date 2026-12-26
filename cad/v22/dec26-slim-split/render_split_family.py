"""Dimensioned true independent split comparison, actual native stock section."""
from family import *
from render_family import boundary_from_stock,rect
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
def main():
 fig,axs=plt.subplots(3,1,figsize=(11,15),facecolor='#f4f3ef')
 fig.suptitle('PORTA JOHN  /  Slim standalone split family / straight keys',fontsize=24,fontweight='bold',color='#1b2932',y=.985)
 for ax,n in zip(axs.flat,SPLIT_PRESETS):
  s=family_spec(n,electronics=Electronics(mode='split'));c=s['split_contract'];o=s['stock_parameters'];x=c['right_inside_x_mm'];width=c['half_width_mm'];w=o['half_width'];back=o['back_y'];front=o['front_y']-o['wrist_depth']
  ax.set_facecolor('#f4f3ef');actual=True
  for h in ['right','left']:
   path=Path('split-proof')/SPLIT_PROOF_ALIAS[n]/(h+'-stock.step')
   ps=boundary_from_stock(path) if path.exists() else None
   if not ps:
    native=Path('stock-proof')/SPLIT_PROOF_ALIAS[n]/'right-stock.step'
    if native.exists():
      ps=boundary_from_stock(native)
      if h=='left' and ps:ps=[(-a,b) for a,b in ps]
   if not ps:
    actual=False;ps=c['right_outline_mm'] if h=='right' else [(-a,b) for a,b in c['right_outline_mm']]
   ax.add_patch(Polygon(ps,closed=True,facecolor='#dce4e7',edgecolor='#344e60',linewidth=1.2))
  for k in s['keys']:
   ax.add_patch(Polygon(rect(k),closed=True,facecolor='#aabcc6' if k['profile']=='standard' else '#d5a66c',edgecolor='#243947',linewidth=.7))
  gap=2*x
  ax.annotate('',(-x,-7),(x,-7),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#516270'))
  ax.text(0,-1,f'{gap:.1f} mm\nillustrative spacing',fontsize=8,ha='center',color='#516270')
  ax.annotate('',(x,front-12),(w,front-12),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#334957'))
  ax.annotate('',(-x,front-12),(-w,front-12),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#334957'))
  ax.text((x+w)/2,front-19,f'{width:.1f} mm',ha='center',fontsize=10,fontweight='bold',color='#334957')
  ax.text(-(x+w)/2,front-19,f'{width:.1f} mm',ha='center',fontsize=10,fontweight='bold',color='#334957')
  ax.annotate('',(w+7,front),(w+7,back),arrowprops=dict(arrowstyle='<->',lw=1.1,color='#334957'));ax.text(w+13,(front+back)/2,f'{s["stock_depth_mm"]:g} mm',rotation=90,ha='center',va='center',fontsize=10,color='#334957')
  inner=c['inner_path_mm'];ax.plot([q[0] for q in inner],[q[1] for q in inner],color='#2d927b',lw=1.5,alpha=.65,ls='--');ax.plot([-q[0] for q in inner],[q[1] for q in inner],color='#2d927b',lw=1.5,alpha=.65,ls='--')
  # Highlight selected panel families, not hole positions. USB mount pending.
  rear0=x+24;rear1=w-24;front0=w-o['palm_tip_width']+18;front1=w-18
  for sign in [-1,1]:
   rp=c['rear_path_mm'];ax.plot([sign*q[0] for q in rp],[q[1] for q in rp],color='#c36b23',lw=1.3,ls=':',alpha=.7)
   ax.plot([sign*front0,sign*front1],[front,front],color='#c36b23',lw=3.2,solid_capstyle='round')
  ax.text(-185,106,{'split36':'36 SPLIT','original42':'42 SPLIT','extended54':'54 SPLIT'}[n],ha='left',va='bottom',fontsize=16,fontweight='bold',color='#213a47')
  ax.text(-185,98,'Key-envelope margin • zero finger yaw',ha='left',va='bottom',fontsize=9,color='#53616b')
  ax.text(-185,-105,'Actual native stock section' if actual else 'source outline preview',fontsize=7,color='#53616b')
  ax.set_xlim(-199,204);ax.set_ylim(-137,119);ax.set_aspect('equal');ax.axis('off')
 fig.text(.5,.018,'Green dashed = native inner edge design path  |  Orange = candidate rear path or palm-front edge (USB mount unresolved)',ha='center',fontsize=10,color='#344e60')
 fig.tight_layout(rect=(0,.04,1,.955),pad=.8)
 fig.savefig('porta-john-split-family-dimensions.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
if __name__=='__main__':main()
