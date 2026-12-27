"""One bounded staged conceptual upper auxiliary/receiver closure candidate.
No final case or frozen coupon edits. Reject any native guard/interference/top or support growth failure."""
from pathlib import Path
import argparse,sys,json,math
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--inputs',type=Path,required=True);A.add_argument('--proof',type=Path,required=True);a=A.parse_args();r=a.inputs.resolve();d=a.proof.resolve()
C=r/'compact-label-r04/bundle';P=r/'porta-tested-joint-placement/alternatives-bundle'
sys.path[:0]=[str(P),str(C/'source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import box,ex_xz,guide,parts,hardware
from datum_audit import audit
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def checked(q,n):assert q.isValid(),n;return q
def cut(a,b):return checked(a.cut(b).clean(),'native cut')
def com(a,b):return checked(a.intersect(b).clean(),'native common')
def fuse(a,*b):return checked(a.fuse(*b).clean(),'native fuse')
def ov(a,b):return vol(com(a,b))
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def put(n,q):
 if q.Solids()and vol(q)>1e-10:cq.exporters.export(q,str(d/(n+'.step')))
old=json.loads((d/'staged-root-audit.json').read_text());trial=old['selected_transition'];assert trial['x_start_z']==15 and trial['x_end_z']==19
S=json.loads((P/'proof/internal-setback-mandatory-map.json').read_text());ss=sorted([x for x in S['stations']if x.get('conditional_survivor')],key=lambda x:x['xy_mm'][1]);x,y=ss[0]['xy_mm'];theta=ss[0]['yaw'];D=math.dist(ss[0]['xy_mm'],ss[1]['xy_mm'])
def local(q):return q.translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
rp=local(load('staged-pair-root-positive-LOCAL-mask'));rc=local(load('staged-pair-root-center-transfer-LOCAL-mask'))
F=native_feature_tools();M={n:q.mirror('XZ')for n,q in F.items()if isinstance(q,cq.Shape)}
p=F['p'];A0,B0=parts(p);h,sh,pi,*_=hardware(p);da=audit(p,A0.cut(h,sh).clean(),B0.cut(pi).clean())
contacts={}
for i,j in enumerate(da['rows']):
 u,U,v,Vv,z,Z=j['bounds'];contacts[f'contact{i}-{j["axis"]}']=box(u-.8,U+.8,v-.8,Vv+.8,z-.8,Z+.8)
contacts['whole-guide']=guide(p)
# Upper auxiliary (not frozen lower source) uses only native planar moving
# ownership boundaries. At z12 all original positive/receiver remains;
# upper X bound retracts 1:1, Y edges taper to the new hip plateau by z19
# then close 1:1. Receiver cut expanded by 0.25 normal at slope<=1.
start=12.;x0=-10.2;normal_clearance=.25;delta=.25*math.sqrt(2)
def capmask(cy,w,cl=False):
 dx=delta if cl else 0.;xmax=.05+.25 if cl else .07
 # ≥x0 at z12, moving to x0+11 at z23; receptor dies before original top
 x=ex_xz([(x0-dx,start),(xmax,start),(xmax,23.5),(x0-dx+23.5-start,23.5)],-20,20)
 # Polygon above apex can reverse x bounds; clip native X contour before
 # the exact crossing instead of degeneracy/inverted polygon.
 return x
def native_masks(cy,w,cl=False):
 dx=delta if cl else 0.;xm=.30 if cl else .06;xstart=x0-dx;zend=start+xm-xstart
 # Exact XZ triangle (starts z12, shrinks to zero at native apex)
 x=ex_xz([(xstart,start),(xm,start),(xm,zend)],-20,20)
 lo=-7.8-dx;hi=7.8+dx;ly=cy-w-dx;hy=cy+w+dx;yend=19.+w+dx
 pts=[V(-25,lo,start),V(-25,hi,start),V(-25,hy,19.),V(-25,cy,yend),V(-25,ly,19.),V(-25,lo,start)]
 wire=cq.Wire.makePolygon(pts);Y=cq.Solid.extrudeLinear(cq.Face.makeFromWires(wire),V(50,0,0));assert Y.isValid()
 return com(x,Y),{'xmin_start':xstart,'xmax':xm,'x_end_z':zend,'y_start':[lo,hi],'y_at19':[ly,hy],'y_end_z':yend}
rep={'scope':'single conceptual upper auxiliary and matching receiver closure proof against staged root, no actual full source case','attempts':[]}
def save():(d/'auxiliary-correction-audit.json').write_text(json.dumps(rep,indent=2))
for i,(T,yy)in enumerate(zip((F,M),(0.,D))):
 rr=trial['stations'][i];cy=rr['hip_cy_local'];w=rr['plateau_halfwidth_mm']
 mask,mp=native_masks(cy,w,False);cmask,mc=native_masks(cy,w,True)
 origP=T['side_positive'];origR=T['center_receiver_cut']
 lowP=com(origP,box(-25,20,-20,20,-.1,start));upperP=com(origP,mask);newP=fuse(lowP,upperP)
 lowR=com(origR,box(-25,20,-20,20,-.1,start));upperR=com(origR,cmask)
 # Old local slit X−.05..+.05 physically occupied by source auxiliary.
 # Add native clearance strip beyond X+.05 only inside same expanded
 # staged upper envelope; lower source transfer masks already clear it.
 strip=com(cmask,box(-.05,.30,-9,9,start,23.))
 newR=fuse(lowR,upperR,strip)
 loss=cut(origP,newP)
 cr_loss=cut(origR,newR);cr_gain=cut(newR,origR)
 ref=contacts if i==0 else{k:q.mirror('XZ')for k,q in contacts.items()}
 guards={**ref,**{n:T[n]for n in ('insert_positive_guard','bearing_positive_guard','roof_guard')}}
 rec={'station':i,'mask':mp,'clearance_mask':mc,'aux_material_loss_mm3':vol(loss),'receiver_removed_cutter_mm3':vol(cr_loss),'receiver_added_cutter_mm3':vol(cr_gain),'protected_aux_loss_mm3':{n:ov(loss,q)for n,q in guards.items()},'protected_receiver_change_mm3':{n:[ov(cr_loss,q),ov(cr_gain,q)]for n,q in guards.items()}}
 # Positive aux loss over insert/roof may be compensated by actual staged
 # root same owner; root task forbids loss of REQUIRED material, not necessarily
 # old arbitrary auxiliary volume. Guard losses before union recorded, no claim.
 pl=com(rp.translate((0,-yy,0)),box(-20,20,-9,9,0,23));cl=com(rc.translate((0,-yy,0)),box(-23,20,-9,9,0,23))
 side=fuse(box(4.05,12,-9,9,0,23),pl,newP)
 center=fuse(cut(cut(box(-22.5,3.95,-9,9,0,23),cl),newR),T['center_positive'])
 rec.update({'owner_guard_missing_mm3':{'insert':vol(cut(T['insert_positive_guard'],side)),'roof':vol(cut(T['roof_guard'],side)),'bearing':vol(cut(T['bearing_positive_guard'],center))},'owner_overlap_mm3':ov(side,center),'side_solids':len(side.Solids()),'center_solids':len(center.Solids())})
 oldc=box(-22.5,3.95,-9,9,22.99,23);olds=box(4.05,12,-9,9,22.99,23)
 Ac=com(center,box(-23,13,-9,9,22.99,23));Bc=com(side,box(-23,13,-9,9,22.99,23))
 rec['top_slit_directional_mm3']={'center':[vol(cut(oldc,Ac)),vol(cut(Ac,oldc))],'side':[vol(cut(olds,Bc)),vol(cut(Bc,olds))]}
 rep['attempts'].append(rec);save();print('AUX',rec,flush=True)
 put(f'station-{i}-corrected-aux-positive',newP);put(f'station-{i}-corrected-receiver',newR);put(f'station-{i}-concept-corrected-center',center);put(f'station-{i}-concept-corrected-side',side)
 # Hard guard, actual owner overlap/top exact. Local protected contact
 # windows and guide never change. No actual case source integration here.
 protected={k:v for k,v in rec['protected_aux_loss_mm3'].items()if k.startswith('contact')or k=='whole-guide'}
 protectedR={k:v for k,v in rec['protected_receiver_change_mm3'].items()if k.startswith('contact')or k=='whole-guide'}
 gate=max([*protected.values(),*[v for vs in protectedR.values() for v in vs],*rec['owner_guard_missing_mm3'].values(),rec['owner_overlap_mm3'],*[v for vs in rec['top_slit_directional_mm3'].values()for v in vs]])
 rec['strict_native_geometry_pass']=gate<1e-7 and len(side.Solids())==len(center.Solids())==1;save()
 if not rec['strict_native_geometry_pass']:continue
 # Analytical upper root masks pass their staged support. Corrected aux now
 # requires exact conservative native 2D layer screen of actual conceptual
 # owner shapes; generate independent section faces and 45 offset of prior
 # face boundary. No mesh repair/no unsupported area silently waived.
 def faces(s,z):
  fs=cq.Workplane(obj=s).section(z).val().Faces()
  return [f for f in fs if f.Area()>1e-9]
 def buffer_face(f,dist):
  outer=f.outerWire().offset2D(dist,kind='arc')
  inner=[]
  for w in f.innerWires():
   try:inner+=w.offset2D(-dist,kind='arc')
   except Exception:raise RuntimeError('native inward offset failed')
  out=[]
  for w in outer:
   # For these conceptual pre-hole shapes no nested holes expected; if
   # holes exist, preserve them explicitly rather than fill support.
   q=cq.Face.makeFromWires(w,inner);assert q.isValid();out.append(q)
  return out
 def growth(s,step=.2):
  rows=[];prev=None
  # Test actual sections at independent 0.2 layer mid-heights through
  # all modified region, with original print +Z orientation.
  for n in range(0,57):
   z=11.85+n*step
   if z>=23:break
   fs=faces(s,z)
   if prev is not None:
    Pz,Pfs=prev;delta=z-Pz
    # Move previous 2D section to current plane before actual offsets.
    old=[f.translate((0,0,delta))for f in Pfs]
    try:buf=[q for f in old for q in buffer_face(f,delta)]
    except Exception as e:
     rows.append({'z':z,'error':repr(e)});break
    residual=0.
    for f in fs:
     q=f
     for b in buf:
      q=q.cut(b).clean()
      if not q.isValid():raise RuntimeError('invalid native section difference')
     residual+=sum(x.Area()for x in q.Faces())
    rows.append({'z':z,'layer_height':delta,'new_area_beyond45_mm2':residual})
   prev=(z,fs)
  return rows
 try:
  rec['center_native_section_growth']=growth(center);rec['side_native_section_growth']=growth(side)
  vals=[q for k in ('center_native_section_growth','side_native_section_growth') for q in rec[k]]
  rec['strict_native_layer_pass']=all('new_area_beyond45_mm2'in q and q['new_area_beyond45_mm2']<1e-7 for q in vals) and bool(vals)
  print('LAYER',i,rec['strict_native_layer_pass'],max((q.get('new_area_beyond45_mm2',0)for q in vals),default=0),flush=True)
 except Exception as e:rec['layer_error']=repr(e);rec['strict_native_layer_pass']=False
 save()
rep['adoption']=False;rep['scope_limit']='only conceptual source-local owners; if exact geometry and layer screen pass still needs real native upper source stock/actual routes and secondary Y float'
save()
