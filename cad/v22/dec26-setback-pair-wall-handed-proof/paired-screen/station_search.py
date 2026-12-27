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
F=[native_feature_tools(),native_feature_tools(secondary_yaw=True)]
maxstock=box(-180,180,-108,77,0,23)
# Exact source tangent samples at <=6.5mm along original wire; short arc
# segments included to map changes around bends without pretending a continuous
# station sweep. Native curve evaluated in arc-length fraction.
allpos=[]
for i,e in enumerate(edges):
 n=max(1,math.ceil(e.Length()/6.5))
 for j in range(n):
  f=(j+.5)/n;v=e.positionAt(f);t=e.tangentAt(f);ang=math.degrees(math.atan2(-t.x,t.y))
  if -47<=v.y<=77:allpos.append((i,f,v.x,v.y,ang))
print('STATIONS',len(allpos),flush=True)
rows=[]
def hits(q,guards,stop=False):
 h={}
 for n,t in guards.items():
  x=ov(q,t)
  if bad(x):
   h[n]=x
   if stop:return h
 return h
def save():
 (d/'native-station-map.json').write_text(json.dumps({'scope':'native source station rejection map; positive feature/native guards vs broad stock, source nominal keys, actual original broad groove/access67/battery tools and right row .8 walls. Exact native collision evidence, no full case acceptance. No original reference or full body cut. Samples are not exhaustive continuous yaw/pose search.','source_groove_method':meta,'stations':rows},indent=2))
for idx,f,x,y,yaw in allpos:
 row={'edge':idx,'frac':f,'xy_mm':[x,y],'local_yaw_deg':yaw}
 # The frozen positive ownership material does not change with screw yaw.
 feature=place(F[0]['side_positive'],x,y,yaw)
 b=feature.BoundingBox();stock_out=(b.xmin< -180-1e-7 or b.xmax>180+1e-7 or b.ymin< -108-1e-7 or b.ymax>77+1e-7 or b.zmin< -1e-7 or b.zmax>23+1e-7)
 if stock_out:
  x0=ov(feature,maxstock);row.update(reject='source stock maximum',outside_mm3=(vol(feature)-x0 if not isinstance(x0,dict) else x0));rows.append(row);save();print('station',idx,round(f,3),'stock reject',row['outside_mm3'],flush=True);continue
 row['tongue_key_hit']=hits(feature,ks,True)
 if row['tongue_key_hit']:row['reject']='frozen side-positive tongue intersects nominal key or marker';rows.append(row);save();print('station',idx,round(f,3),'key reject',row['tongue_key_hit'],flush=True);continue
 row['tongue_route_hit']=hits(feature,routes,True)
 if row['tongue_route_hit']:row['reject']='frozen side-positive tongue intersects authored source wiring';rows.append(row);save();print('station',idx,round(f,3),'route reject',row['tongue_route_hit'],flush=True);continue
 row['hardware']=[]
 for p,F1 in zip((20,-20),F):
  res={'screw_yaw_deg':p,'hits':{}}
  for n in ('center_positive','insert_positive_guard','bearing_positive_guard','roof_guard'):
   q=place(F1[n],x,y,yaw);res['hits'][n]=hits(q,{**ks,**routes},True)
   b=q.BoundingBox()
   if b.ymax>77+1e-7 or b.ymin< -108-1e-7 or b.zmax>23+1e-7 or b.zmin< -1e-7:
    x1=ov(q,maxstock);res['hits'][n]['max_stock']=vol(q)-x1 if not isinstance(x1,dict)else x1
  row['hardware'].append(res)
 row['conditional_survivor']=any(all(not h for h in j['hits'].values())for j in row['hardware']);rows.append(row);save();print('station',idx,round(f,3),'conditional survivor',row['conditional_survivor'],row['hardware'],flush=True)
print('COMPLETE',len(rows),sum(r.get('conditional_survivor',False)for r in rows),flush=True)
