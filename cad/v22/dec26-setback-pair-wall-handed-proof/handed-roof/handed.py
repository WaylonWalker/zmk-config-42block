"""Bounded native fully reflected handed source proof and existing upper-root diagnostic.
No changes to original floor witness, no freeze/coupon edits, no secondary float adoption."""
from pathlib import Path
import argparse,sys,json,math,hashlib
import numpy as np
import cadquery as cq
from cadquery import Vector as V
from dataclasses import replace
A=argparse.ArgumentParser();A.add_argument('--coupon',type=Path,required=True);A.add_argument('--prior',type=Path,required=True);A.add_argument('--wall',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args();d=a.out.resolve();d.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(a.prior.resolve()),str(a.coupon.resolve()/'source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import parts,hardware,box,ex_xz
from datum_audit import audit
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def checked(q,n):assert q.isValid(),n;return q
def cut(a,b):return checked(a.cut(b).clean(),'cut')
def common(a,b):return checked(a.intersect(b).clean(),'common')
def ov(a,b):return vol(common(a,b))
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def remains(a,qs):
 for q in qs:
  if not a.Solids():break
  a=cut(a,q)
 return a
def load(n):return cq.importers.importStep(str(a.wall/(n+'.step'))).val()
def mir(q):return q.mirror('XZ')
def put(n,q):
 if q.Solids() and vol(q)>1e-10:cq.exporters.export(q,str(d/(n+'.step')))
rep={'scope':'frozen source local fully handed Y reflection and conceptual existing upper root guard; no case edit and no secondary Y-float qualification, no physical approval of new reflection','retained_lower_floor_sha256':{n:sha(a.wall/n) for n in ['source-original-center-floor.step','source-original-side-floor.step','center-floor-revised-LOCAL.step','side-floor-revised-LOCAL.step','independent-per-solid-wall.json','union-root-proof.json']}}
F=native_feature_tools();p=F['p'];A0,B0=parts(p);h,sh,pi,g,bg,s,dr,heat=hardware(p)
# Reflect complete source native positive owners AND cutters, hardware, all
# insertion paths, seat origin and directional vector. Do not use P(yaw=-20)
# with original sy=-.95 and original guide, which was invalid.
keys=[k for k,v in F.items()if isinstance(v,cq.Shape)]
R={k:mir(F[k])for k in keys}
A2,B2=mir(A0),mir(B0);assert A2.isValid()and B2.isValid()and len(A2.Solids())==len(B2.Solids())==1
# Exact positive shape reflection involution, all feature tools and native
# axis/seat reflection, preserving geometry dimensions (not a new coupon).
r={}
for k in keys:
 q=F[k];m=R[k]
 # empty receiver cut may have no solid but volume0; no false material check
 if not q.Solids():r[k]={'original_volume':0.,'mirrored_volume':0.,'roundtrip_directed_mm3':[0.,0.]};continue
 z=mir(m);r[k]={'original_volume':vol(q),'mirrored_volume':vol(m),'volume_delta':vol(m)-vol(q),'roundtrip_directed_mm3':[vol(cut(q,z)),vol(cut(z,q))]}
 assert max(r[k]['roundtrip_directed_mm3'])<1e-7,k
rep['reflection_tools']=r
S=p.s;N=p.n;ns=V(N.x,-N.y,N.z);ss=V(S.x,-S.y,S.z)
rep['source_pose']={'seat_original':S.toTuple(),'axis_original':N.toTuple(),'seat_reflected':ss.toTuple(),'axis_reflected':ns.toTuple(),'grip':p.grip,'insert_len':p.insert_len,'insert_od':p.insert_od,'pilot_r':p.pilot_r,'shaft_r':p.shaft_r,'tip_extra':p.tip_extra}
# Actual pre-hole guard belongs center bearing and side insert/roof.
guards={}
for n,owner in [('insert_positive_guard','side'),('roof_guard','side'),('bearing_positive_guard','center')]:
 q=R[n];b=B2 if owner=='side'else A2;orig=B0 if owner=='side'else A0
 guards[n]={'owner':owner,'baseline_missing_mm3':vol(cut(F[n],orig)),'reflected_missing_mm3':vol(cut(q,b))}
assert max(x['reflected_missing_mm3']for x in guards.values())<1e-7
rep['native_prehole_guard']=guards
# Actual mirrored drilled local source, not a printed new coupon.
ac=cut(cut(A2,R['access_cut']),R['shaft_cut']);bc=cut(B2,R['insert_pilot_cut']);assert len(ac.Solids())==len(bc.Solids())==1
origA=cut(cut(A0,h),sh);origB=cut(B0,pi)
rep['drilled_reflection_equivalence_mm3']={'center':[vol(cut(ac,mir(origA))),vol(cut(mir(origA),ac))],'side':[vol(cut(bc,mir(origB))),vol(cut(mir(origB),bc))]}
rep['hardware_collisions_mm3']={'mate':ov(ac,bc),'screw_center':ov(R['screw_positive'],ac),'screw_side':ov(R['screw_positive'],bc),'driver':ov(R['driver_access'],ac),'insert_tool':ov(R['insert_tool_access'],bc)}
assert max(rep['hardware_collisions_mm3'].values())<1e-7
# Native physical contact witnesses use the correct reflected motion +Y
# toward negative-normal Y plane, not original negative-Y probing.
def contact(A,B,axis,sign,e=.005):
 v=[0.,0.,0.];v[axis]=-e*sign;q=common(A,B.translate(v));out=[]
 for z in q.Solids():
  if vol(z)<1e-11:continue
  c=list(z.Center().toTuple());c[axis]+=e*sign/2
  n=[0.,0.,0.];n[axis]=sign
  out.append(dict(axis='XYZ'[axis],normal=n,area_mm2=vol(z)/e,centroid_mm=c,bounds_mm=bb(z),volume_mm3=vol(z)))
 return out
rows=[]
for ax,sg in [(2,1),(0,1),(1,-1)]:rows+=contact(ac,bc,ax,sg)
counts={u:sum(x['axis']==u for x in rows)for u in 'XYZ'};assert counts=={'X':2,'Y':1,'Z':3}
Nn=np.asarray([x['normal']for x in rows]);Pp=np.asarray([x['centroid_mm']for x in rows]);M=np.vstack([Nn.T,np.cross(Pp,Nn).T]);n=np.asarray(ns.toTuple());seat=np.asarray(ss.toTuple());loc=seat+n*(p.grip+p.insert_len/2);rhs=np.r_[n,np.cross(loc,n)]
w=np.linalg.solve(M,rhs)
rep['reflected_datum']={'counts':counts,'rank':int(np.linalg.matrix_rank(M)),'rows':rows,'reaction_fractions':w.tolist(),'wrench_residual':float(np.linalg.norm(M@w-rhs)),'all_compressive':bool(min(w)>0),'scope':'native infinitesimal contacts/frictionless ideal, not physical strength'}
assert rep['reflected_datum']['rank']==6 and rep['reflected_datum']['all_compressive']
put('reflected-center-before-hole',A2);put('reflected-side-before-hole',B2);put('reflected-center-local-drilled-witness',ac);put('reflected-side-local-drilled-witness',bc)
for k in ('insert_positive_guard','bearing_positive_guard','roof_guard','access_cut','shaft_cut','insert_pilot_cut','screw_positive','driver_access','insert_tool_access','center_positive','side_positive','center_receiver_cut'):put('reflected-'+k,R[k])
(d/'handed-root-audit.json').write_text(json.dumps(rep,indent=2));print('HAND REFLECTION PASS',guards,counts,w.tolist(),flush=True)
# Independent existing upper root mask and best 45-degree full-height plane
# return analytical bound. Actual lower floor source files are never modified.
Z=json.loads((a.prior/'search-proof/internal-setback-mandatory-map.json').read_text());st=sorted([v for v in Z['stations']if v.get('conditional_survivor')],key=lambda v:v['xy_mm'][1]);x,y=st[0]['xy_mm'];theta=st[0]['yaw'];D=math.dist(st[0]['xy_mm'],st[1]['xy_mm'])
local=lambda q:q.translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
rp=local(load('prospective-45deg-root-positive-mask'));rc=local(load('prospective-45deg-root-center-transfer-mask'))
res=[]
for i,yy in enumerate((0.,D)):
 T=F if not i else R;hostS=box(4.05,12,-9,9,0,23);hostC=box(-22.5,3.95,-9,9,0,23)
 rpos=common(rp.translate((0,-yy,0)),box(-20,20,-9,9,0,23))
 rcut=common(rc.translate((0,-yy,0)),box(-23,20,-9,9,0,23))
 aux=T['side_positive'];auxtrim=cut(aux,box(-20,20,-15,15,22.5,23.1))
 center=[cut(cut(hostC,rcut),T['center_receiver_cut']),*T['center_positive'].Solids()]
 sides=[hostS,*rpos.Solids(),*auxtrim.Solids()]
 # Maximal single-plane 45-degree taper returning to exterior original
 # x4.05 at z23 (0.5mm later than existing root); analytic feasibility only.
 ideal=ex_xz([(.05,0),(4.15,0),(4.15,23.),(4.05,23.),(.05,19.)],-9,9)
 ideal_side=[hostS,*ideal.Solids(),*auxtrim.Solids()]
 row={'station':i,'hand':'reflected-Y'if i else'original','guards':{}}
 for name,owner,mask in [('insert_positive_guard','side',sides),('roof_guard','side',sides),('bearing_positive_guard','center',center)]:
  q=T[name];missing=remains(q,mask);row['guards'][name]={'owner':owner,'existing_mask_missing_mm3':vol(missing),'optimistic_full_height_45_missing_mm3':vol(remains(q,ideal_side))if owner=='side'else 'not tested center against optimistic root'}
  if missing.Solids() and vol(missing)>1e-10:
   row['guards'][name]['missing_bbox_mm']=bb(missing);put(f'station-{i}-{name}-existing-root-missing',missing)
   if name=='roof_guard':
    # Determine a necessary geometric upper return height for 45-degree
    # retraction in local X in a narrow native z section: missing root
    # guard in x>=.05 would need local x_min material at that z.
    # Side-positive overhang x<.05 is already accounted by subtracting aux.
    need=remains(q,[hostS,*auxtrim.Solids()]);nsamples=[]
    b=need.BoundingBox()
    for j in range(1,20):
     z=b.zmin+(b.zmax-b.zmin)*j/20
     sl=common(need,box(.05,4.05,-10,10,z,z+.001))
     if sl.Solids()and vol(sl)>1e-9:
      mn=sl.BoundingBox().xmin;nsamples.append(dict(z=z,x_min=mn,required_return_z=z+(4.05-mn)))
    row['guards'][name]['necessary_45_return_z_sample_max']=max((q['required_return_z']for q in nsamples),default=None)
    row['guards'][name]['native_section_witness']=nsamples
    put(f'station-{i}-roof-support-requiring-root',need)
 res.append(row)
rep['existing_root']=res
rep['secondary_Y_float']='not attempted: conceptual upper root still fails at least one positive guard; preserve fixed physical source geometry'
rep['full_root_adoption']=False
(d/'handed-root-audit.json').write_text(json.dumps(rep,indent=2));print('ROOT DIAGNOSTIC',json.dumps(res),flush=True)
