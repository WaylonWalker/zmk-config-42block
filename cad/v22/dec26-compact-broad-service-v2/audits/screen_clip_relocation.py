from service_aperture import *
from broad_m4 import bcommon,bcut,vol
from pathlib import Path
import os,sys,json
os.environ['M4_FRONT_RELIEF']='1';root=Path.cwd();j=root.parent/'joint-m4/direct-seam-study';sys.path.insert(0,str(j));os.chdir(j);from integrate_full_direct import front_setup,rear_setup
os.chdir(root);stock=load('../joined-compact36/proof-16.5/narrow36/stock.step');ap=aperture();ps=[]
for h in ['left','right']:
 sg=1 if h=='right' else -1
 for name,fn in [('front',front_setup),('rear',rear_setup)]:
  t=fn(h)[3].translate((-sg*16.5,0,0));foot=bcommon(bcommon(t,stock),cq.Solid.makeBox(400,300,.05,V(-200,-150,0)));ps.append((h+'-'+name,foot))
q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);rows=[]
for y in [-38.,-36.,-35.,-34.,-33.,-32.,-31.]:
 r=dict(y=y,checks=[])
 for h in ['left','right']:
  for n,t in zip(['upper','lower'],cutters(Clip())):
   if h=='left':t=t.mirror('YZ')
   t=t.translate((q.split_x+q.split_gap/2,y,0));xy=cq.Solid.makeBox(20,20,4,V(q.split_x-10,y-10,-3));tr=[]
   for name,foot in ps:
    # Exact slab at upper/lower source clip depths. Test well within each pocket.
    atz=-.4 if n=='upper' else -1.5;f=foot.translate((0,0,atz-.025));tr.append(dict(station=name,overlap_mm3=vol(bcommon(t,f)),distance_mm=t.distance(f)))
   r['checks'].append(dict(hand=h,feature=n,aperture_distance_mm=t.distance(ap),distance_to_other_clip_min_mm=min(abs(y-v)-5 for v in Clip().slots_y if v!=-44),station=tr))
 rows.append(r);print(y,min(x['aperture_distance_mm'] for x in r['checks']),min(v['distance_mm'] for x in r['checks'] for v in x['station']),max(v['overlap_mm3'] for x in r['checks'] for v in x['station']),flush=True)
Path('compact-clip-relocation-screen.json').write_text(json.dumps(rows,indent=2))
