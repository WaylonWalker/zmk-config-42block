from family import *
from render_family import rect,boundary_from_stock
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
f,ax=plt.subplots(1,2,figsize=(13,7),facecolor='#f4f3ef');f.suptitle('PORTA JOHN  /  Straight standalone split',fontsize=24,fontweight='bold',color='#1b2932')
for a,mode in zip(ax,['before','after']):
 old=mode=='before';folder=Path('../variant-family/split-proof' if old else 'split-proof')/'original42'/'right-stock.step';ps=boundary_from_stock(folder) if folder.exists() else None
 s=family_spec('original42',electronics=Electronics(mode='joined' if old else 'split'));keys=s['keys'][:21]
 if ps:a.add_patch(Polygon(ps,closed=True,facecolor='#dce4e7',edgecolor='#344e60',linewidth=1.2))
 for k in keys:
  a.add_patch(Polygon(rect(k),closed=True,facecolor='#aabcc6' if k['profile']=='standard' else '#d5a66c',edgecolor='#243947',linewidth=.8));a.text(k['x'],k['y'],'T' if k['profile']=='saddle' else '',ha='center',va='center',fontsize=8)
 a.set_title('Prior split • built-in 6° yaw' if old else 'Revised split • 0° finger yaw',fontsize=15,fontweight='bold',color='#243947')
 a.set_xlim(22,187);a.set_ylim(-112,85);a.set_aspect('equal');a.axis('off')
 a.text(105,-105,'Same thumb distances and relative angles',ha='center',fontsize=9,color='#344e60')
 if ps:a.text(105,-112,'Actual native stock section',ha='center',fontsize=8,color='#53616b')
 f.text(.5,.035,'Revised outer stock +3mm for 1mm cap rim. Physical split position and angle are chosen by the user.  •  Thumb yaw remains −8°, 0°, +8°.  •  Joined models are unchanged.',ha='center',fontsize=10,color='#344e60')
f.tight_layout(rect=(0,.06,1,.91));f.savefig('porta-john-split-zero-yaw-comparison.png',dpi=180,bbox_inches='tight',facecolor=f.get_facecolor())
