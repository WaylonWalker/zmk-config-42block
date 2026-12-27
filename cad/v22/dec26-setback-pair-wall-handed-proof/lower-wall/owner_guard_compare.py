"""Correct original center bearing ownership and distinguish baseline yaw geometry from new conceptual upper transition."""
from pathlib import Path
import argparse,sys,json,math
import cadquery as cq
A=argparse.ArgumentParser();A.add_argument('--coupon',type=Path,required=True);A.add_argument('--prior',type=Path,required=True);A.add_argument('--proof',type=Path,required=True);a=A.parse_args();d=a.proof
sys.path[:0]=[str(a.prior.resolve()),str(a.coupon/'source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import box,parts
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def cut(a,b):
 q=a.cut(b).clean();assert q.isValid();return q
def common(a,b):
 q=a.intersect(b).clean();assert q.isValid();return q
def remains(a,qs):
 for q in qs:
  if not a.Solids():break
  a=cut(a,q)
 return vol(a)
ss=sorted([s for s in json.loads((a.prior/'search-proof/internal-setback-mandatory-map.json').read_text())['stations']if s.get('conditional_survivor')],key=lambda s:s['xy_mm'][1]);x,y=ss[0]['xy_mm'];theta=ss[0]['yaw'];D=math.dist(ss[0]['xy_mm'],ss[1]['xy_mm'])
def local(q):return q.translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
rp=local(load('prospective-45deg-root-positive-mask'));rc=local(load('prospective-45deg-root-center-transfer-mask'))
out=[]
for i,yy in enumerate((0.,D)):
 F=native_feature_tools(secondary_yaw=bool(i));P=F['p'];A0,B0=parts(P)
 hostS=box(4.05,12,-9,9,0,23);hostC=box(-22.5,3.95,-9,9,0,23)
 rr=common(rp.translate((0,-yy,0)),box(-20,20,-9,9,0,23))
 rootC=common(rc.translate((0,-yy,0)),box(-23,20,-9,9,0,23))
 aux=F['side_positive'];keep=cut(aux,box(-20,20,-15,15,22.5,23.1))
 cc=cut(cut(hostC,rootC),F['center_receiver_cut'])
 # Center bearing support in correct owner; actual source local center not
 # represented above floor, this is only a conceptual native ownership test.
 center=[cc,*F['center_positive'].Solids()]
 side=[hostS,*rr.Solids(),*keep.Solids()]
 for n,owner,mask,orig in [('insert_positive_guard','side',side,B0),('roof_guard','side',side,B0),('bearing_positive_guard','center',center,A0)]:
  row={'station':i,'owner':owner,'name':n,'frozen_param_local_pre_hole_missing_mm3':vol(cut(F[n],orig)),'new_concept_owner_missing_mm3':remains(F[n],mask)}
  out.append(row);print(row,flush=True)
(d/'correct-owner-upper-guard.json').write_text(json.dumps({'scope':'conceptual root only; side/center appropriate owner, not actual case source wall; secondary yaw alone may fail frozen source original ownership. No case cut.','owners':out},indent=2))
