"""Per-solid native material conservation and separate 45deg prospective root section.
All input BReps are source-derived diagnostic local pieces. No canonical case edit."""
import argparse,sys,json,math
from pathlib import Path
import cadquery as cq
from cadquery import Vector as V
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
A=argparse.ArgumentParser();A.add_argument('--repo',type=Path,required=True);A.add_argument('--coupon',type=Path,required=True);A.add_argument('--prior',type=Path,required=True);A.add_argument('--proof',type=Path,required=True);a=A.parse_args();d=a.proof
r=a.repo.resolve()/'cad/v22';c=a.coupon.resolve();base=r/'dec26-joined-family-full-source-ci';sys.path[:0]=[str(a.prior.resolve()),str(c/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(base),str(base/'lower_v9'),str(r/'dec26-front-transverse'),str(r/'dec26-front-transverse/wiring-native'),str(r/'dec26-wire-plate-guard/wiring-native')]
from reusable_joint import native_feature_tools
from determinate import box,parts
from center_return_native import tool as utool
from center_thumb_return_native import tool as thumb_utool
from right_regular_miter_all import make_tool as rightrow
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def bb(a):b=a.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def boxes(a,b):
 x,y=a.BoundingBox(),b.BoundingBox();return x.xmax>=y.xmin and x.xmin<=y.xmax and x.ymax>=y.ymin and x.ymin<=y.ymax and x.zmax>=y.zmin and x.zmin<=y.zmax
def op(a,b,k):
 if not boxes(a,b):return (a if k=='cut' else None),None
 cls=BRepAlgoAPI_Cut if k=='cut' else BRepAlgoAPI_Common
 try:
  q=a._bool_op((a,),(b,),cls(),parallel=False).clean()
  if not q.isValid():return None,dict(error='invalid',nsolids=len(q.Solids()),untrusted_volume=vol(q))
  return q,None
 except Exception as e:return None,dict(error=repr(e))
def diff(source,target):
 results=[];pieces=[]
 for i,x in enumerate(source):
  w=x
  for j,y in enumerate(target):
   if not w.Solids():break
   q,err=op(w,y,'cut')
   if err:results.append(dict(source=i,target=j,**err));w=None;break
   w=q
  if w is not None:results.append(dict(source=i,remaining_mm3=vol(w)));pieces+=w.Solids()
 return results,pieces
def ov(a,b):
 records=[]
 for i,x in enumerate(a.Solids()):
  for j,y in enumerate(b.Solids()):
   q,e=op(x,y,'common')
   records.append(dict(first=i,second=j,**(e if e else {'volume_mm3':0 if q is None else vol(q)})))
 return records
def total(rows,k):return sum(r[k]for r in rows)if all(k in r for r in rows)else 'ERROR'
C0,S0,C1,S1=map(load,['source-original-center-floor','source-original-side-floor','center-floor-revised-LOCAL','side-floor-revised-LOCAL'])
old=C0.Solids()+S0.Solids();new=C1.Solids()+S1.Solids()
l,L=diff(old,new);g,G=diff(new,old)
rpt={'scope':'independent exact local-floor per-solid material-loss/gain audit plus separate conceptual 45deg root mask and mandatory upper guard test. No full case or drilled geometry.','net_source_loss_rows':l,'net_source_gain_rows':g,'net_loss_mm3':total(l,'remaining_mm3'),'net_gain_mm3':total(g,'remaining_mm3'),'source_volume':sum(s.Volume(1e-8)for s in old),'new_volume':sum(s.Volume(1e-8)for s in new)}
if L:cq.exporters.export(cq.Compound.makeCompound(L),str(d/'independent-actual-floor-net-loss.step'))
if G:cq.exporters.export(cq.Compound.makeCompound(G),str(d/'independent-actual-floor-net-gain.step'))
print('UNION DIFF',rpt,flush=True)
(d/'union-root-proof.json').write_text(json.dumps(rpt,indent=2))
# Exact original native passage against each revised piece/solid separately.
routes=[(f'center-U{i}',utool(i))for i in range(3)]+[(f'right-row{i}',rightrow(i)[0])for i in range(3)]+[('center-thumb-U',thumb_utool())]
rpt['route_intrusion_per_owner']={n:{'center':total(ov(C1,q),'volume_mm3'),'side':total(ov(S1,q),'volume_mm3')} for n,q in routes}
print('ROUTES',rpt['route_intrusion_per_owner'],flush=True);(d/'union-root-proof.json').write_text(json.dumps(rpt,indent=2))
# Original 45deg root mask transformed back to local datum orientation.
C=json.loads((a.prior/'search-proof/internal-setback-mandatory-map.json').read_text());ss=sorted([s for s in C['stations']if s.get('conditional_survivor')],key=lambda s:s['xy_mm'][1]);x,y=ss[0]['xy_mm'];theta=ss[0]['yaw'];D=math.dist(ss[0]['xy_mm'],ss[1]['xy_mm'])
root=load('prospective-45deg-root-positive-mask').translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
rows=[]
for z in (.2,2.8,18.5,18.7,19.3,20.3,21.3,22.3,22.49):
 q,e=op(root,box(-10,10,-.02,.02,z,z+.001),'common')
 if e:rows.append(dict(z=z,**e));continue
 rows.append(dict(z=z,x_min=bb(q)[0],x_max=bb(q)[1]))
rpt['root_section']=rows
rpt['max_root_x_growth_per_z']=max(abs(b['x_min']-a['x_min'])/(b['z']-a['z'])for a,b in zip(rows,rows[1:]))
# Separate conceptual upper root shape only: original side host x>=4.05 and
# new root transfer mask plus frozen tongue, trimmed only top 0.5mm to let
# original visible seam remain. Check full protected frozen hardware guard
# containment; if missing, cannot adopt upper root. This is not actual stock.
rpt['upper_root_hardware_guard_witness']=[]
for i,yy in enumerate((0.,D)):
 F=native_feature_tools(secondary_yaw=bool(i));P=F['p'];A0,B0=parts(P)
 aux=F['side_positive'];auxTop,e=op(aux,box(-20,20,-15,15,22.5,23.1),'common')
 keep,e2=op(aux,box(-20,20,-15,15,22.5,23.1),'cut');assert not e and not e2
 R0=root.translate((0,-yy,0));host=box(4.05,12,-9,9,0,23)
 rr,e=op(R0,box(-20,20,-9,9,0,23),'common');assert not e
 # Source root mask overlap and frozen aux native material may be separate
 # but can combine via exact per-solid subtraction to guard.
 mask=[host,*rr.Solids(),*keep.Solids()]
 for n in ('insert_positive_guard','bearing_positive_guard','roof_guard'):
  rec,pieces=diff(F[n].Solids(),mask)
  rpt['upper_root_hardware_guard_witness'].append(dict(station=i,name=n,missing_native_material_mm3=total(rec,'remaining_mm3'),rows=rec,top_aux_trim_overlap=total(ov(auxTop,F[n]),'volume_mm3')))
print('ROOT',rpt['root_section'],rpt['upper_root_hardware_guard_witness'],flush=True)
(d/'union-root-proof.json').write_text(json.dumps(rpt,indent=2))
