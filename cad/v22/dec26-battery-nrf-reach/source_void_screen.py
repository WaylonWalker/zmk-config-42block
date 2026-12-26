"""Optimistic native cavity connectivity screen, no mesh modifications.
Actual native center + current source right with actual controller cutter. Restrict
inside native outer stock AND z>=0 (installed broad plate is solid to z=0).
No reuse of matrix logical channels authorized: first optimistic test includes
ALL source voids, then clearance screens. No physical/electrical certification.
"""
import sys,json,time,math,heapq
from pathlib import Path
import numpy as np
import cadquery as cq
from scipy.ndimage import label,distance_transform_edt,generate_binary_structure
sys.path.insert(0,'../center-regular-u')
from support_screen import load,mask_at
D=Path('out');R=Path('..');P=R/'porta-geometry';C=R/'center-thumb-u';B=R/'center-battery-m4-successor';H=R/'power-holder';S=R/'broad-plate-service-v2';N=R/'recovered-positive-hardware/out/nrf-v2-refined'
def tshape(path):
 s=cq.importers.importStep(str(path)).val();out=[]
 for q in s.Solids():
  v,t=q.tessellate(.05,.14);out.append(np.array([tuple(a)for a in v]) [np.array(t)])
 return out
def mask(tris,z,x,y):
 m=np.zeros((len(y),len(x)),dtype=bool)
 for t in tris:
  if t[:,:,2].min()<z<t[:,:,2].max():m|=mask_at(t,z,x,y)
 return m
stock=load(P/'deliver/native-outer-stock.stl');center=load(C/'out/center-u-m4-thumb-RAW-CLEAN-REVIEW.stl')
f=D/'right-source-routes-controller-RAW-CLEAN-REVIEW.stl'
if f.exists():right=load(f);rightmode='actual direct raw source right+controller';controller=[]
else:
 right=load(P/'wiring-native/out/right-regular-thumb-stacked-miter.stl');controller=tshape(R/'right-controller/out-v3/controller-positioned.step');rightmode='diagnostic raw right minus actual native controller tool raster (independent actual BRep cut already valid, direct mesh pending)'
positive=[]
for path in [B/'out-measured-battery/clearance-world.step',B/'out-flush-door/door-flush-world.step',S/'out/plate-0-M4-service.step',S/'out/plate-1-M4-service.step',H/'out/power-holder-installed.step',H/'out/power-grip-installed.step',H/'out/power-switch-body-envelope.step',R/'reset-hardware/out/reset-holder-installed.step',R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step']:
 positive.extend(tshape(path));print('actual positive guard loaded',path.name,flush=True)
# Conservative entire representative PCB rectangular volume in its installed location;
# actual B pads are geometric proxy and not terminal/connector certification.
board=cq.Solid.makeBox(33.,18.,1.6,cq.Vector(144.4,-69.,2.6));v,t=board.tessellate(.05);positive.append(np.array([tuple(a)for a in v])[np.array(t)])
# Original current native raw source center/side, plate top z=0. Full stock exterior excludes
# false escape to atmosphere at top/side; side gap allowed only inside unsplit native stock.
pix=.5;xs=np.arange(-34.75,180,pix);ys=np.arange(-108.75,77,pix);zs=np.arange(.25013,10.6,pix);shape=(len(zs),len(ys),len(xs));free=np.zeros(shape,bool)
for k,z in enumerate(zs):
 st=mask([stock],z,xs,ys);cm=mask([center],z,xs,ys);rt=mask([right],z,xs,ys)
 if controller:rt &= ~mask(controller,z,xs,ys)
 pm=mask(positive,z,xs,ys);free[k]=st&~cm&~rt&~pm
 print('layer',round(float(z),5),'free voxels',int(free[k].sum()),flush=True)
# Pouch starts partial pair at tape and exits validated partial segment at (7,8.2,4.1 +/- .605).
# Seed in existing native chamber via actual partial route endpoint; target neighborhoods around placeholders.
starts=[(7.,8.2,4.1-.605),(7.,8.2,4.1+.605)];targets={'power-switch-pin-proxy':[(x,-37.4,6.)for x in (-2.54,0,2.54)],'nrf-representative-battery-pad-proxy':[(175.95,-65.3,2.57),(175.95,-54.7,2.57)]}
# Radius neighborhood in physical world coordinates; seed within 2mm, target within 3mm.
def near(point,r):
 x,y,z=point;ix=np.where(abs(xs-x)<=r)[0];iy=np.where(abs(ys-y)<=r)[0];iz=np.where(abs(zs-z)<=r)[0];zz,yy,xx=np.meshgrid(iz,iy,ix,indexing='ij');d=(xs[xx]-x)**2+(ys[yy]-y)**2+(zs[zz]-z)**2;keep=d<=r*r;return zz[keep],yy[keep],xx[keep]
def endpoint_labels(lab,points,r):
 labels=set();counts=[]
 for p in points:
  i=near(p,r);v=lab[i];q=set(v[v>0].tolist());labels.update(q);counts.append({'point':p,'candidate_voxels':int((v>0).sum()),'labels':sorted(q)})
 return labels,counts
rep={'scope':'native actual source stock interior z=.25013..10.25013, latest center+right source rows and controller, actual door/service plates/holder/pack clearance positives, no final M4 body merge; optimistic all source voids including matrix traces, not an electrically valid route','rightmode':rightmode,'voxel_mm':pix,'shape':shape,'wire_observation':'1mm assumed nominal insulation diameter; radius .5 and .65 screens are sampled not exact; 26-neighbor radius0 is optimistic contact','partial_seed_points':starts,'target_proxies':targets,'samples':[]}
d=distance_transform_edt(free,sampling=pix)
for radius,conn in [(0,3),(.5+pix*math.sqrt(3)/2,1),(.65+pix*math.sqrt(3)/2,1),(1.2+pix*math.sqrt(3)/2,1)]:
 m=free if radius==0 else free&(d>=radius);lab,n=label(m,structure=generate_binary_structure(3,conn));src,sd=endpoint_labels(lab,starts,2.);row={'requested_distance_threshold_mm':radius,'connectivity':26 if conn==3 else 6,'components':int(n),'seed_free_components':sd,'results':{}}
 for name,points in targets.items():
  tgt,td=endpoint_labels(lab,points,3.);row['results'][name]={'target_candidates':td,'same_component_labels':sorted(src&tgt),'connected':bool(src&tgt)}
 print('connectivity',row,flush=True);rep['samples'].append(row)
(D/'source-void-screen.json').write_text(json.dumps(rep,indent=2))
# Native actual slice occupancy plot with source seed/targets (representative), no inferred wire path.
np.savez_compressed(D/'source-void-raster.npz',free=free,xs=xs,ys=ys,zs=zs)
