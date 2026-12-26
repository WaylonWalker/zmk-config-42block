from family import *
from split_stock import placed_envelope,inner_path,rear_path
from render_family import rect,boundary_from_stock
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
f,axs=plt.subplots(1,2,figsize=(13,7.2),facecolor='#f4f3ef');f.suptitle('PORTA JOHN / Slim standalone 36',fontsize=24,fontweight='bold',color='#1b2932')
keys=build_split_layout('wide36');spec=family_spec('wide36',electronics=Electronics(mode='split'));ls=spec['keys'][:len(keys)];o=split_stock_parameters('wide36');old=boundary_from_stock(Path('../split-family-flat-v2/split-proof/wide36/right-stock.step'));new=boundary_from_stock(Path('stock-proof/wide36/right-stock.step'))
for i,(ax,ps) in enumerate(zip(axs,[old,new])):
 ax.set_facecolor('#f4f3ef');ax.add_patch(Polygon(ps,closed=True,facecolor='#dce4e7',edgecolor='#344e60',linewidth=1.25));
 if i:ax.add_patch(Polygon(old,closed=True,fill=False,edgecolor='#9c6460',linewidth=1.1,linestyle='--'))
 for k in ls:ax.add_patch(Polygon(rect(k),closed=True,facecolor='#aabcc6' if k['profile']=='standard' else '#d5a66c',edgecolor='#243947',linewidth=.8));
 if i:
  for p in placed_envelope(keys):ax.add_patch(Polygon(p,closed=True,fill=False,edgecolor='#699f89',linewidth=.45,linestyle=':'))
  ax.annotate('',(52,30),(60,30),arrowprops=dict(arrowstyle='<->',lw=1.2,color='#30785f'));ax.text(56,33,'8',ha='center',fontsize=9,color='#30785f',fontweight='bold')
  ax.annotate('',(156,29),(164,29),arrowprops=dict(arrowstyle='<->',lw=1.2,color='#30785f'));ax.text(160,32,'8',ha='center',fontsize=9,color='#30785f',fontweight='bold')
  ax.annotate('',(112,57.78),(112,65.78),arrowprops=dict(arrowstyle='<->',lw=1.2,color='#30785f'));ax.text(115,62,'8',fontsize=9,color='#30785f',fontweight='bold')
  ax.text(107,-102,'19mm outer stock removed; 11.22mm maximum rear depth reduced',ha='center',fontsize=8,color='#344e60')
 else:ax.text(107,-102,'Previous full-width 36 standalone stock',ha='center',fontsize=8,color='#344e60')
 ax.set_title('Prior straight split' if not i else 'Key-envelope driven slim split',fontsize=15,fontweight='bold',color='#243947');ax.set_aspect('equal');ax.set_xlim(22,192);ax.set_ylim(-117,87);ax.axis('off')
f.text(.5,.025,'Green dashed rectangles = conservative full cutter plan bounds, not just cap faces. 8 mm nominal margin; actual chamfer/rim land verified separately. Red dashed = removed old stock.',ha='center',fontsize=9,color='#344e60');f.tight_layout(rect=(0,.065,1,.92));f.savefig('porta-john-slim-split-margin-diagram.png',dpi=180,bbox_inches='tight',facecolor=f.get_facecolor())
