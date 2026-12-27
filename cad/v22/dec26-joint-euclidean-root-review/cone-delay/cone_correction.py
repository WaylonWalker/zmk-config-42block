"""One bounded native Euclidean seed-front delay of unsupported center only.
No new side material, no receiver fill, no production case/coupon changes."""
from pathlib import Path
import argparse,sys,json,math,hashlib
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--inputs',type=Path,required=True);A.add_argument('--prior',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args();d=a.out.resolve();d.mkdir(parents=True,exist_ok=True);R=a.inputs.resolve();p=a.prior.resolve()
sys.path[:0]=[str(R/'porta-tested-joint-placement/alternatives-bundle'),str(R/'compact-label-r04/bundle/source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import box,parts,hardware,guide
from datum_audit import audit
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def checked(q,n):assert q.isValid(),n;return q
def cut(a,b):return checked(a.cut(b).clean(),'native cut')
def com(a,b):return checked(a.intersect(b).clean(),'native common')
def ov(a,b):return vol(com(a,b))
def diff(a,b):return [vol(cut(a,b)),vol(cut(b,a))]
def put(n,q):
 if q.Solids()and vol(q)>1e-10:cq.exporters.export(q,str(d/(n+'.step')))
def load(n):return cq.importers.importStep(str(p/(n+'.step'))).val()
def bnd(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
prev=json.loads((p/'auxiliary-correction-audit.json').read_text());st=json.loads((p/'staged-root-audit.json').read_text());trial=st['selected_transition']
F=native_feature_tools();M={k:v.mirror('XZ')for k,v in F.items()if isinstance(v,cq.Shape)}
pa=F['p'];AA,BB=parts(pa);h,sh,pi,*_=hardware(pa);da=audit(pa,AA.cut(h,sh).clean(),BB.cut(pi).clean())
contacts={}
for i,j in enumerate(da['rows']):
 u,U,v,W,z,Z=j['bounds'];contacts[f'contact{i}-{j["axis"]}']=box(u-.8,U+.8,v-.8,W+.8,z-.8,Z+.8)
contacts['whole-guide']=guide(pa)
report={'scope':'one bounded center-only native expanding-cone negative delay, actual saved conceptual upper owner BRep; no production case, source routes, side or tested coupon edit','prior_center_side_sha256':{f'station-{i}-concept-corrected-{k}.step':hashlib.sha256((p/f'station-{i}-concept-corrected-{k}.step').read_bytes()).hexdigest()for i in range(2)for k in ('center','side')},'stations':[]}
def save():(d/'cone-correction-audit.json').write_text(json.dumps(report,indent=2))
def negative_delay(zone,seeds):
 # zone minus exact 45 expanding cones from prior supported corners.
 q=zone
 for xx,yy,z0 in seeds:
  hh=23.01-z0
  cone=cq.Solid.makeCone(0.,hh,hh,V(xx,yy,z0),V(0,0,1));assert cone.isValid()
  q=cut(q,cone)
 return q
def support(S,seeds):
 # Exact native point in original preceding owner at seed height (tiny
 # outward inset reserved in proposed anchor itself); point status only,
 # no material created if failure. Source native section witness.
 return [bool(S.isInside(V(xx,yy,zz),1e-8))for xx,yy,zz in seeds]
for i,T in enumerate((F,M)):
 A0=load(f'station-{i}-concept-corrected-center');B0=load(f'station-{i}-concept-corrected-side')
 c=prev['attempts'][i]['clearance_mask'];f=(15.-12.)/7
 ylo=c['y_start'][0]+f*(c['y_at19'][0]-c['y_start'][0]);yhi=c['y_start'][1]+f*(c['y_at19'][1]-c['y_start'][1])
 cy=trial['stations'][i]['hip_cy_local'];zlate=22.65;hw=trial['stations'][i]['center_cut_close_z']-zlate;yl=cy-hw;yh=cy+hw
 xl=c['xmin_start']+(zlate-12);xr=c['xmax']
 # Use inward material seed offsets (outward from receiver clearance) to
 # avoid falsely accepting a boundary-only vertex. All coordinates in
 # original local datum frame. Same reflected construction each hand.
 eps=.0005
 e1=[(-.05-eps,ylo-eps,15.),(-.05-eps,yhi+eps,15.)]
 # This later corner must already lie inside the first allowable cone at
 # z15.35. Use x=.2990 (< .2995 threshold) and same y.
 e2=[(.30-2*eps,ylo-eps,15.35),(.30-2*eps,yhi+eps,15.35)]
 e3=[(xx,yy,zlate)for xx in (xl-eps,xr+eps)for yy in (yl-eps,yh+eps)]
 zones=[box(-.05,.30,ylo,yhi,15.,23.),box(.30,3.95,ylo,yhi,15.35,23.),box(xl,xr,yl,yh,zlate,23.)]
 # Exact analytic closure radius for each set by original visible Z23.
 closure=[15+math.hypot(.30-e1[0][0],(yhi-ylo)/2+eps),15.35+math.hypot(3.95-e2[0][0],(yhi-ylo)/2+eps),zlate+math.hypot((xr-xl)/2+eps,hw+eps)]
 assert max(closure)<22.99,closure
 rec={'station':i,'seeds':[e1,e2,e3],'zone_bboxes':[bnd(q)for q in zones],'analytic_latest_closure_z':closure,'stages':[]};report['stations'].append(rec);save()
 center=A0;ops=[]
 for n,(z,seeds)in enumerate(zip(zones,(e1,e2,e3))):
  current_support=support(center,seeds)
  rec['stages'].append({'n':n,'actual_native_seed_inside':current_support});save()
  print('SEEDS',i,n,current_support,flush=True)
  assert all(current_support),('actual predecessor seed absent',i,n,current_support)
  q=negative_delay(z,seeds);ops.append(q);before=vol(center);center=cut(center,q)
  rec['stages'][-1].update({'negative_delay_mask_mm3':vol(q),'actual_center_removed_mm3':before-vol(center),'center_solids':len(center.Solids())})
  put(f'station-{i}-delay{n}-negative',q);save()
  print('DELAY',i,n,rec['stages'][-1],flush=True)
 # Side exact unchanged, all old receiver voids preserved because this
 # operation only cuts center. No receiver filler, no new side material.
 loss=cut(A0,center);gain=cut(center,A0)
 assert vol(gain)<1e-7
 ref=contacts if i==0 else{k:q.mirror('XZ')for k,q in contacts.items()}
 lower=box(-25,20,-12,12,0,12.)
 oldc=box(-22.5,3.95,-9,9,22.99,23);olds=box(4.05,12,-9,9,22.99,23)
 Ac=com(center,box(-23,13,-9,9,22.99,23));Bc=com(B0,box(-23,13,-9,9,22.99,23))
 rec.update({'source_native_center_loss_mm3':vol(loss),'source_native_center_gain_mm3':vol(gain),'protected_contact_guide_removed_mm3':{n:ov(loss,q)for n,q in ref.items()},'owner_guard_missing_mm3':{'insert':vol(cut(T['insert_positive_guard'],B0)),'roof':vol(cut(T['roof_guard'],B0)),'bearing':vol(cut(T['bearing_positive_guard'],center))},'lower_z0_to12_owner_directional_mm3':diff(com(A0,lower),com(center,lower)),'top_slit_directional_mm3':{'center':diff(oldc,Ac),'side':diff(olds,Bc)},'owner_overlap_mm3':ov(center,B0),'center_solids':len(center.Solids()),'side_solids':len(B0.Solids())})
 gate=max([*rec['protected_contact_guide_removed_mm3'].values(),*rec['owner_guard_missing_mm3'].values(),*rec['lower_z0_to12_owner_directional_mm3'],*[v for row in rec['top_slit_directional_mm3'].values()for v in row],rec['owner_overlap_mm3'],vol(gain)])
 rec['strict_geometry_pass']=gate<1e-7 and len(center.Solids())==len(B0.Solids())==1
 put(f'station-{i}-rounded-delay-center',center);put(f'station-{i}-unchanged-side',B0);put(f'station-{i}-rounded-delay-loss',loss);save();print('GEOMETRY',i,rec['strict_geometry_pass'],rec['source_native_center_loss_mm3'],rec['top_slit_directional_mm3'],flush=True)
 if not rec['strict_geometry_pass']:continue
 # Same exact native pre-hole section support screen as prior; multiple
 # .2mm phase offsets to catch numerical/sampling gaps. Export each actual
 # nonzero native unsupported face witness, no morph repair or tolerance.
 def faces(s,z):return [f for f in cq.Workplane(obj=s).section(z).val().Faces()if f.Area()>1e-9]
 def buffer(f,dist):
  out=[];inn=[]
  for w in f.innerWires():inn+=w.offset2D(-dist,kind='arc')
  for w in f.outerWire().offset2D(dist,kind='arc'):
   q=cq.Face.makeFromWires(w,inn);assert q.isValid();out.append(q)
  return out
 def growth(s,phase,name):
  rows=[];prev=None
  for n in range(58):
   z=11.85+phase+.2*n
   if z>=23:break
   fs=faces(s,z)
   if prev:
    z0,pfs=prev;dz=z-z0
    try:buf=[q for f in pfs for q in buffer(f.translate((0,0,dz)),dz)]
    except Exception as e:rows.append({'z':z,'error':repr(e)});break
    bad=[]
    for f in fs:
     q=f
     for b in buf:q=checked(q.cut(b).clean(),'native planar difference')
     bad+=q.Faces()
    residual=sum(q.Area()for q in bad)
    row={'z':z,'layer_height':dz,'new_area_beyond45_mm2':residual};rows.append(row)
    if residual>1e-7:
     row['patch_bbox_mm']=[bnd(q)for q in bad if q.Area()>1e-10]
     cq.exporters.export(cq.Compound.makeCompound(bad),str(d/f'station-{i}-{name}-phase{phase:.2f}-z{z:.2f}-residual.step'))
   prev=(z,fs)
  return rows
 rec['phases']=[]
 for phase in (0.,.05,.10,.15):
  row={'phase':phase}
  for name,s in [('center',center),('side',B0)]:
   try:
    vals=growth(s,phase,name)
    row[name]=vals
    row[name+'_max_mm2']=max((q.get('new_area_beyond45_mm2',0.)for q in vals),default=0.)
    row[name+'_strict_pass']=all('new_area_beyond45_mm2'in q and q['new_area_beyond45_mm2']<1e-7 for q in vals) and bool(vals)
   except Exception as e:row[name+'_error']=repr(e);row[name+'_strict_pass']=False
  rec['phases'].append(row);save();print('PHASE',i,phase,row.get('center_max_mm2'),row.get('side_max_mm2'),row['center_strict_pass'],row['side_strict_pass'],flush=True)
 rec['strict_section_pass']=all(q['center_strict_pass']and q['side_strict_pass']for q in rec['phases']);save()
report['adoption']=False
report['remaining']='Even a conceptual pass still requires actual native source upper routes/stock and mirrored lower wall integration plus true secondary Y-float. No case/print release.'
save()
