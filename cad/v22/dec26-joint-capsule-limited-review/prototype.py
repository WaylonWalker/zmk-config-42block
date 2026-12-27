"""One source-local finite native capsule trail experiment, no production cuts."""
import cadquery as cq, math, json, hashlib, sys
from pathlib import Path
from cadquery import Vector as V
root=Path(sys.argv[1]).resolve(); d=Path(sys.argv[2]).resolve();d.mkdir(exist_ok=True,parents=True)
S=root/'staged-root-proof/proof'; C=root/'staged-root-diagnosis/cone-proof'; I=root/'staged-root-proof/inputs'; H=I/'porta-handed-root-proof/bundle/proof'; W=I/'porta-setback-wall-proof/bundle/proof'
P=I/'porta-tested-joint-placement/alternatives-bundle'
sys.path[:0]=[str(P),str(I/'compact-label-r04/bundle/source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import parts,hardware,box,guide
from datum_audit import audit
def load(p,n):return cq.importers.importStep(str(p/(n+'.step'))).val()
def v(q):return sum(s.Volume(1e-8) for s in q.Solids())
def check(q):assert q.isValid();return q
def cut(a,b):return check(a.cut(b).clean())
def com(a,b):return check(a.intersect(b).clean())
def fuse(a,*b):return check(a.fuse(*b).clean())
def put(n,q):
 if q.Solids() or q.Faces():cq.exporters.export(q,str(d/(n+'.step')))
def diff(a,b):return [v(cut(a,b)),v(cut(b,a))]
def ar(q):return sum(f.Area() for f in q.Faces())
def section(q,z):return cq.Workplane(obj=q).section(z).val()
def disk(x,y,z,r):return cq.Face.makeFromWires(cq.Wire.makeCircle(r,V(x,y,z),V(0,0,1)))
base=load(C,'station-0-rounded-delay-center');side=load(C,'station-0-unchanged-side');orig=load(S,'station-0-concept-corrected-center');receiver=load(S,'station-0-corrected-receiver')
F=native_feature_tools();p=F['p'];aa,bb=parts(p);h,sh,pi,*_=hardware(p);da=audit(p,aa.cut(h,sh).clean(),bb.cut(pi).clean())
contact={}
for i,row in enumerate(da['rows']):
 x,X,y,Y,z,Z=row['bounds'];contact[f'contact{i}']=box(x-.8,X+.8,y-.8,Y+.8,z-.8,Z+.8)
contact['guide']=guide(p)
a=(-.4,8.6,12.);b=(3.1,6.4,12+math.hypot(3.5,2.2))
c=(3.3315513142025344,.7463095679012525,22.45);pts=(a,b,c)
# Native z sections of each segment are exactly the swept disk up to elapsed height.
# Full start cylinder, oblique face extrusion, triangular prism across width,
# and vertical accumulated capsule from endpoint onward; no raster.
def branch(a,b,r):
 dx,dy,dz=[b[k]-a[k] for k in range(3)];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
 assert L<=dz+1e-10
 A=V(*a);B=V(*b);N=V(nx*r,ny*r,0);A1=V(a[0],a[1],b[2])
 start=cq.Solid.makeCylinder(r,23-a[2],A)
 moving=cq.Solid.extrudeLinear(disk(*a,r),V(dx,dy,dz))
 tri=cq.Face.makeFromWires(cq.Wire.makePolygon([A-N,A1-N,B-N,A-N]))
 prism=cq.Solid.extrudeLinear(tri,2*N)
 end=cq.Solid.makeCylinder(r,23-b[2],B)
 rect=cq.Face.makeFromWires(cq.Wire.makePolygon([A1-N,B-N,B+N,A1+N,A1-N]))
 rectprism=cq.Solid.extrudeLinear(rect,V(0,0,23-b[2]))
 return fuse(start,moving,prism,end,rectprism)
def trail(r):return fuse(branch(a,b,r),branch(b,c,r))
report={'scope':'one station, source-local conceptual upper owners, actual finite native monotone capsule track. No full native stock integration, no case edit or printable release.','points':pts,'radius':.25,'halo_radius':.35,'adoption':False,'input_hashes':{str(x.relative_to(root)):hashlib.sha256(x.read_bytes()).hexdigest() for x in [C/'station-0-rounded-delay-center.step',C/'station-0-unchanged-side.step',S/'station-0-corrected-receiver.step']}}
def save(): (d/'audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
T=trail(.25);halo=trail(.35);put('native-capsule-center-trail',T);put('native-capsule-side-clearance',halo)
seed=disk(*a,.25);report['native_seed_missing_mm2']=seed.Area()-ar(com(section(orig,12),seed))
report['trail_volume_mm3']=v(T);report['halo_volume_mm3']=v(halo);report['trail_solids']=len(T.Solids());report['halo_solids']=len(halo.Solids())
report['whole_future_receiver_overlap_mm3']=v(com(T,receiver))
report['halo_side_required_material_overlap_mm3']={k:v(com(halo,F[k]))for k in ('roof_guard','insert_positive_guard')}
report['trail_hardware_overlap_mm3']={k:v(com(T,F[k]))for k in ('shaft_cut','insert_pilot_cut','access_cut','screw_positive','driver_access','insert_tool_access')}
report['trail_contact_overlap_mm3']={k:v(com(T,q))for k,q in contact.items()}
report['halo_contact_overlap_mm3']={k:v(com(halo,q))for k,q in contact.items()}
report['trail_limit_box_missing_mm3']=v(cut(T,box(-22.5,3.95,-9,9,12,23)))
report['halo_limit_box_missing_mm3']=v(cut(halo,box(-22.5,4.05,-9,9,12,23)))
report['whole_future_receiver_clearance_mm']=T.distance(receiver)
report['whole_future_halo_guard_distance_mm']={k:halo.distance(F[k])for k in ('roof_guard','insert_positive_guard')}
report['trail_halo_containment_missing_mm3']=v(cut(T,halo))
report['route_guard_overlap_mm3']={n:v(com(halo,load(W,n)))for n in ('original-U0-guard-local','original-U1-guard-local')}
patch=load(C,'station-0-center-phase0.00-z22.45-residual')
report['native_worst_patch_mm2']=ar(patch)
report['native_patch_outside_trail_mm2']=ar(cut(patch,section(T,22.45)))
put('native-worst-patch-uncovered',cut(patch,section(T,22.45)))
save()
# Hard preflight gate; do not fill protected void or unsafe mandatory material.
pre=max(report['whole_future_receiver_overlap_mm3'],*report['halo_side_required_material_overlap_mm3'].values(),*report['trail_hardware_overlap_mm3'].values(),*report['trail_contact_overlap_mm3'].values(),*report['halo_contact_overlap_mm3'].values(),report['trail_limit_box_missing_mm3'],report['halo_limit_box_missing_mm3'],*report['route_guard_overlap_mm3'].values(),report['trail_halo_containment_missing_mm3'])
report['preflight_pass']=pre<1e-7 and report['native_seed_missing_mm2']<1e-7 and len(T.Solids())==len(halo.Solids())==1
save()
if not report['preflight_pass']:
 report['stop']='Failed whole-height or mandatory native preflight; no owner changes or phase claim. Preserve rejected native finite trail.';save();sys.exit(0)
A=fuse(base,T);B=cut(side,halo)
put('conceptual-center-with-trail',A);put('conceptual-side-complement',B)
report['ownership']={'center_solids':len(A.Solids()),'side_solids':len(B.Solids()),'owner_overlap_mm3':v(com(A,B)),'lower_center':diff(com(base,box(-23,13,-9,9,0,12)),com(A,box(-23,13,-9,9,0,12))),'lower_side':diff(com(side,box(-23,13,-9,9,0,12)),com(B,box(-23,13,-9,9,0,12))),'top_center':diff(com(A,box(-23,13,-9,9,22.99,23)),box(-22.5,3.95,-9,9,22.99,23)),'top_side':diff(com(B,box(-23,13,-9,9,22.99,23)),box(4.05,12,-9,9,22.99,23)),'guard_missing':{k:v(cut(F[k],B if k!='bearing_positive_guard' else A))for k in ('roof_guard','insert_positive_guard','bearing_positive_guard')},'gain_outside_prior_owner_union_mm3':v(cut(T,fuse(base,side)))}
save()
def faces(s,z):return [f for f in section(s,z).Faces() if f.Area()>1e-9]
def growth(s,phase,name):
 vals=[];prev=None
 for n in range(58):
  z=11.85+phase+.2*n
  if z>=23:break
  fs=faces(s,z)
  if prev:
   pz,pfs=prev;dz=z-pz;buf=[]
   try:
    for f in pfs:
     f=f.translate((0,0,dz));inn=[]
     for w in f.innerWires():inn+=w.offset2D(-dz,kind='arc')
     for w in f.outerWire().offset2D(dz,kind='arc'):buf.append(check(cq.Face.makeFromWires(w,inn)))
    bad=[]
    for f in fs:
     for b in buf:f=cut(f,b)
     bad+=f.Faces()
    residual=sum(f.Area()for f in bad);vals.append({'z':z,'unsupported_mm2':residual})
    if residual>1e-7:put(f'{name}-phase{phase:.2f}-z{z:.2f}-residual',cq.Compound.makeCompound(bad))
   except Exception as e:vals.append({'z':z,'error':repr(e)});break
  prev=z,fs
 return vals
report['phases']=[]
for phase in (0.,.05,.1,.15):
 row={'phase':phase}
 for n,q in [('center',A),('side',B)]:
  row[n]=growth(q,phase,n)
  row[n+'_max_mm2']=max((r.get('unsupported_mm2',0)for r in row[n]),default=0)
  row[n+'_pass']=bool(row[n]) and all(r.get('unsupported_mm2',1)<1e-7 for r in row[n])
 report['phases'].append(row);save()
