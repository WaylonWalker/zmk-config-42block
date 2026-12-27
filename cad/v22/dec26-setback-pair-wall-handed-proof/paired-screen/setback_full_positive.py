"""Bounded exact source seam station map; rejects collisions, not acceptance.
Frozen source geometry with ±20-degree original fastening directions; source-specific
case adaptation is not performed here. No case cut, no new coupon.
"""
from pathlib import Path
import argparse,sys,json,math
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--repo',type=Path,required=True);A.add_argument('--coupon',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args()
r=a.repo.resolve()/'cad/v22';c=a.coupon.resolve();d=a.out.resolve();d.mkdir(exist_ok=True,parents=True)
base=r/'dec26-joined-family-full-source-ci';row=r/'dec26-front-transverse'
sys.path[:0]=[str(c/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(base),str(base/'lower_v9'),str(row),str(row/'wiring-native'),str(r/'dec26-source-battery-corridor'),str(r/'dec26-source-access-plugs-support/wiring-native')]
from reusable_joint import native_feature_tools,place
from seam_native import wire
from layout_exact import build as layout
from case_outer import Outer
from source_battery_corridor import branch,curved,connector
from source_front_transverse_groove import tool as groove_tool
from source_access_parallel_offset import parallel_tool,controls
from row_route_native import row_tools
from determinate import box
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def bounds(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def ov(a,b):
 x,y=a.BoundingBox(),b.BoundingBox()
 if x.xmin>=y.xmax or x.xmax<=y.xmin or x.ymin>=y.ymax or x.ymax<=y.ymin or x.zmin>=y.zmax or x.zmax<=y.zmin:return 0.
 try:
  t=a.intersect(b)
  if not t.isValid():return {'error':'invalid native common'}
  return vol(t)
 except Exception as e:return {'error':repr(e)}
def bad(x):return isinstance(x,dict) or x>1e-7
_,edges,_=wire();ks={}
for i,k in enumerate(layout()):
 tr=lambda q:q.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))
 ks[f'key{i+1}-cap20']=tr(box(-10,10,-10,10,10.1,23.))
 ks[f'key{i+1}-installed14']=tr(box(-7,7,-7,7,3.35,8.25))
 ks[f'key{i+1}-marker']=tr(cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35)))
routes={'battery-diagonal':branch()[0],'battery-curve':curved()[0],'battery-connector':connector()}
g,meta=groove_tool();routes['exact-authored-front-groove']=g
for ctl in [q for q in controls() if q.name=='sketch67']:routes['source-final-access67']=parallel_tool(ctl,mouth=True)[0]
for i in range(3):
 t,br=row_tools(i,radius=1.8);routes[f'right-row{i}-0.8wall']=t
 for k,col,t in br:routes[f'right-row{i}-key{k}-0.8wall']=t
sys.path.insert(0,str(r/'dec26-wire-plate-guard/wiring-native'))
from center_return_native import tool as center_u,CenterReturn
from dataclasses import replace
for i in range(3):routes[f'center-regular-U{i}-0.8wall']=center_u(i,replace(CenterReturn(),diameter=3.6))
routes['center-battery-reserved']=box(-29.5,39.75,5,43.5,-9,16)
from assemble_negative_v9 import build as key_build
neg=key_build(marker_diameter=.05);assert neg.isValid() and len(neg.Solids())==1
for i,k in enumerate(layout()):ks[f'key{i+1}-native-V9a-negative']=neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))
from case_outer import build as stock_build
stock,_=stock_build()
F=[native_feature_tools(),native_feature_tools(secondary_yaw=True)]
prior=json.loads((d/'internal-setback-mandatory-map.json').read_text())
rows=[]
for rr in prior['stations']:
 if not rr.get('conditional_survivor'):continue
 x,y=rr['xy_mm'];theta=rr['yaw']
 result={'station_xy':[x,y],'yaw':theta,'setback':rr['setback_mm'],'placements':[]}
 # Two positions, +20 primary and -20 secondary, exact same native feature
 # positive and tool dimensional sources. No secondary Y relief yet.
 A=F[0] if y<25 else F[1]
 for name in ['side_positive','center_positive','insert_positive_guard','bearing_positive_guard','roof_guard','center_receiver_cut','access_cut','shaft_cut','insert_pilot_cut']:
  q=place(A[name],x,y,theta);hits={}
  if name in ['side_positive','center_positive','insert_positive_guard','bearing_positive_guard','roof_guard']:
   # Native actual stock outside via common, not full case reconstruction.
   v=ov(q,stock);outside=vol(q)-v if not isinstance(v,dict)else v
  else:outside='void may open to underside; not positive stock guard'
  for n,t in {**ks,**routes}.items():
   z=ov(q,t)
   if bad(z):hits[n]=z
  result['placements'].append({'name':name,'stock_missing_mm3':outside,'overlaps_mm3':hits})
  print('SETBACK',round(x,3),round(y,3),name,'stock',outside,'hits',hits,flush=True)
  (d/'setback-full-positive-native-guard.json').write_text(json.dumps({'scope':'actual frozen positive/native tools and source stock+native 21 right V9a negatives+nominal cap and true source routes. No actual local root transition, no native body cut; void-vs-void overlaps not automatically a material failure. No final support/coverage.','stations':rows+[result]},indent=2))
 rows.append(result)
print('COMPLETE',len(rows),flush=True)
