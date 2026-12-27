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
# Internal ownership datum plane can be translated centerward only with an
# explicitly new integral transition back to original visible slit; no body
# integration claimed. Additional conservative center battery and source native
# regular U route guards added for this specific candidate.
sys.path.insert(0,str(r/'dec26-wire-plate-guard/wiring-native'))
from center_return_native import tool as center_u,CenterReturn
from dataclasses import replace
for i in range(3):routes[f'center-regular-U{i}-0.8wall']=center_u(i,replace(CenterReturn(),diameter=3.6))
routes['center-battery-conservative-reserved-envelope']=box(-29.5,39.75,5,43.5,-9,16)
F=[native_feature_tools(),native_feature_tools(secondary_yaw=True)]
from determinate import parts,hardware,guide
from datum_audit import audit
p=F[0]['p'];aa,bb=parts(p);h,sh,pi,*_=hardware(p);aa=aa.cut(h,sh).clean();bb=bb.cut(pi).clean()
da=audit(p,aa,bb);assert da['counts']=={'X':2,'Y':1,'Z':3} and da['rank']==6 and da['all_compressive']
# Preserve actual six contact windows plus a conservative .8mm native
# local surrounding structural envelope around each, and complete guide.
# The guard does not assert any print/strength rating.
contact={}
for i,j in enumerate(da['rows']):
 x,X,y,Y,z,Z=j['bounds'];contact['datum-'+j['axis']+str(i)]=box(x-.8,X+.8,y-.8,Y+.8,z-.8,Z+.8)
contact['entire-guide']=guide(p)
maxstock=box(-180,180,-108,77,0,23)
# Secondary still uses original full locator guard for candidate screen;
# actual secondary longitudinal relief has not been designed or validated.
# All original 33 sampled points, evaluating only true contact, guide, screw
# and positive wall/roof guards rather than auxiliary tongue.
prior=json.loads((d/'native-station-map.json').read_text())
oldstations=[]
for x in prior['stations']:
 if x['edge']==8 and x['frac'] in (.3125,.6875):
  for offset in (-2.,-4.):
   z=dict(x);z['setback_mm']=offset;ang=math.radians(z['local_yaw_deg']);q=z['xy_mm'];z['xy_mm']=[q[0]+offset*math.cos(ang),q[1]+offset*math.sin(ang)];oldstations.append(z)
prior['stations']=oldstations
rows=[]
def hits(q,guards):
 h={}
 for n,t in guards.items():
  x=ov(q,t)
  if bad(x):h[n]=x;return h
 return h
def save():
 (d/'internal-setback-mandatory-map.json').write_text(json.dumps({'scope':'offset internal new ownership datum plane (not true slit surface). Necessary contact/guide and measured hardware-only source-native guard test. .8 expanded native six actual datum window bbox and full native Y guide protected, actual g/bg/roof protected. Nominal key upper allowances conservative. Source route tools exact per known authorship, not full case guard. No case cut, no auxiliary material removal. Rejected station cannot claim preserved load path. Absence only candidate for further stock/physical checks.','native_contact_audit':da,'stations':rows},indent=2))
for old in prior['stations']:
 idx,f=old['edge'],old['frac'];x,y=old['xy_mm'];yaw=old['local_yaw_deg']
 row={'edge':idx,'frac':f,'xy_mm':[x,y],'yaw':yaw,'setback_mm':old['setback_mm'],'contact_guard_hits':{}}
 # First reject positive datum/root/guide collision before hardware.
 for n,t in contact.items():
  q=place(t,x,y,yaw);h=hits(q,{**ks,**routes})
  if h:row['contact_guard_hits'][n]=h;break
  b=q.BoundingBox()
  # Contact box can straddle source seam or original exterior hence use broad
  # stock only as geometric bound, not actual material coverage.
  if b.ymax>77+1e-7 or b.ymin< -108-1e-7 or b.zmin< -1e-7 or b.zmax>23+1e-7:
   row['contact_guard_hits'][n]={'stock_bound':'outside'};break
 if row['contact_guard_hits']:
  rows.append(row);save();print('CONTACT reject',idx,round(f,3),row['contact_guard_hits'],flush=True);continue
 row['hardware']=[]
 for pangle,F1 in zip((20,-20),F):
  res={'yaw':pangle,'hits':{}}
  for n in ('insert_positive_guard','bearing_positive_guard','roof_guard'):
   q=place(F1[n],x,y,yaw);h=hits(q,{**ks,**routes})
   b=q.BoundingBox()
   if b.ymax>77+1e-7 or b.ymin< -108-1e-7 or b.zmin< -1e-7 or b.zmax>23+1e-7:h['stock_bound']='outside'
   if h:res['hits'][n]=h;break
  row['hardware'].append(res)
 row['conditional_survivor']=any(not j['hits'] for j in row['hardware']);rows.append(row);save();print('MANDATORY',idx,round(f,3),row['conditional_survivor'],row['hardware'],flush=True)
print('COMPLETE',len(rows),sum(r.get('conditional_survivor',False)for r in rows),flush=True)
