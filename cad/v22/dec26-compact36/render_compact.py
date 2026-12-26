"""Actual native compact vs prior joined narrow36 plan, real seam path and hardware envelope."""
from family import *
from compact_screen import candidate
from render_family import boundary_from_stock,rect
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle
from pathlib import Path
fig,axs=plt.subplots(2,1,figsize=(12,11),facecolor='#f4f3ef');fig.suptitle('PORTA JOHN / Compact joined 36',fontsize=25,fontweight='bold',color='#1b2932')
for ax,d in zip(axs,[0,16.5]):
 f=candidate(d);o=stock_parameters(f);s=family_spec(f);path=(Path('../variant-family/proof/narrow36/stock.step') if d==0 else Path('proof-16.5/narrow36/stock.step'));ps=boundary_from_stock(path);assert ps
 a=Polygon(ps,closed=True,facecolor='#dce4e7',edgecolor='#344e60',lw=1.2);ax.add_patch(a)
 for k in locations(f):ax.add_patch(Polygon(rect(k),closed=True,facecolor='#aabcc6' if k['profile']=='standard' else '#d5a66c',edgecolor='#243947',linewidth=.75))
 for hand in [-1,1]:
  for e in seam_path(f)[1]:
   pts=e.sample(max(2,int(e.Length()/.8)+1))[0];l=ax.plot([hand*q.x for q in pts],[q.y for q in pts],color='#b44956',lw=1.0,ls='--')[0];l.set_clip_path(a)
 # Source native positive battery bounds and conservative overall cutter bounds.
 ax.add_patch(Rectangle((-24,10),48,30,facecolor='#98bd9b',edgecolor='#397b56',alpha=.8));ax.add_patch(Rectangle((-29.5,5),69.25,38.5,facecolor='none',edgecolor='#397b56',linestyle=':',lw=1.1));ax.text(0,25,'Battery\n48 × 30',ha='center',va='center',fontsize=9,color='#2b5a3c')
 # source M4 right battery retaining lobe; actual native exact distance annotation from audit.
 from matplotlib.patches import Circle
 ax.add_patch(Circle((32.5,25),7.25,facecolor='#a6cbb1',edgecolor='#397b56',alpha=.6));
 if d:ax.text(53,55,'1.355 mm measured\nlimiting seam-to-battery clearance',ha='left',va='bottom',fontsize=8,color='#2b5a3c');ax.annotate('',(39,25),(axisx:=43,48),arrowprops=dict(arrowstyle='->',color='#397b56',lw=1.1))
 w=o.half_width*2;gap=140-2*d;yy=-122;ax.annotate('',(-w/2,yy),(w/2,yy),arrowprops=dict(arrowstyle='<->',lw=1.2,color='#334957'));ax.text(0,yy-6,f'{w:g} mm overall',ha='center',fontsize=11,fontweight='bold',color='#334957')
 ax.text(-172,91,'Prior narrow36' if not d else 'Preferred narrow36 / compact',fontsize=15,fontweight='bold',color='#243947');ax.text(-172,81,f'19 mm pitch unchanged • shoulder datum {gap:g} mm',fontsize=9,color='#53616b');ax.set_xlim(-177,180);ax.set_ylim(-138,101);ax.set_aspect('equal');ax.axis('off')
fig.text(.5,.02,'Actual native stock sections and seam curves  /  green battery positive footprint and conservative native tool bounds  /  hardware mounting and wiring still need final integrated proof',ha='center',fontsize=9,color='#344e60');fig.tight_layout(rect=(0,.045,1,.955));fig.savefig('porta-john-compact-joined36-comparison.png',dpi=180,bbox_inches='tight',facecolor=fig.get_facecolor())
