"""Native two-stage orthogonal ownership transition: X retreat first, Y closure second.
Exact actual measured6 native reflected guards, original lower mask and top slit preserved.
Conceptual source-local ownership masks only, not full production case."""
from pathlib import Path
import argparse,sys,json,math,hashlib
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--inputs',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args();r=a.inputs.resolve();d=a.out.resolve();d.mkdir(exist_ok=True,parents=True)
C=r/'compact-label-r04/bundle';P=r/'porta-tested-joint-placement/alternatives-bundle';W=r/'porta-setback-wall-proof/bundle/proof';H=r/'porta-handed-root-proof/bundle/proof'
sys.path[:0]=[str(P),str(C/'source-repo/cad/v22/dec26-determinate-alignment-coupon')]
from reusable_joint import native_feature_tools
from determinate import box,ex_xz,ex_xy,parts
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def checked(q,n):assert q.isValid(),n;return q
def cut(a,b):return checked(a.cut(b).clean(),'cut')
def com(a,b):return checked(a.intersect(b).clean(),'common')
def fuse(a,*b):return checked(a.fuse(*b).clean(),'fuse')
def remains(a,qs):
 for q in qs:
  if not a.Solids():break
  a=cut(a,q)
 return a
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def load(root,n):return cq.importers.importStep(str(root/(n+'.step'))).val()
def save(n,q):
 if q.Solids()and vol(q)>1e-10:cq.exporters.export(q,str(d/(n+'.step')))
def diff(a,b):return [vol(cut(a,b)),vol(cut(b,a))]
F=native_feature_tools();M={k:v.mirror('XZ')for k,v in F.items()if isinstance(v,cq.Shape)}
hands=[F,M]
prior=json.loads((H/'handed-root-audit.json').read_text());assert all(sha(W/n)==h for n,h in prior['retained_lower_floor_sha256'].items())
for n in ('side_positive','center_positive','center_receiver_cut','insert_positive_guard','bearing_positive_guard','roof_guard','access_cut','shaft_cut','insert_pilot_cut'):
 q=load(H,'reflected-'+n)
 check=diff(q,M[n]);assert max(check)<1e-6,(n,check)
S=json.loads((P/'proof/internal-setback-mandatory-map.json').read_text());ss=sorted([x for x in S['stations']if x.get('conditional_survivor')],key=lambda x:x['xy_mm'][1]);x,y=ss[0]['xy_mm'];theta=ss[0]['yaw'];D=math.dist(ss[0]['xy_mm'],ss[1]['xy_mm'])
local=lambda q:q.translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
world=lambda q:q.rotate((0,0,0),(0,0,1),theta).translate((x,y,0))
oldP=local(load(W,'prospective-45deg-root-positive-mask'));oldC=local(load(W,'prospective-45deg-root-center-transfer-mask'))
endY=D+9.
planP=ex_xy([(.05,-9),(4.05,-13),(4.15,-13),(4.15,endY+4),(4.05,endY+4),(.05,endY)],0,23.)
planC=ex_xy([(-.05,-9),(3.95,-13),(4.05,-13),(4.05,endY+4),(3.95,endY+4),(-.05,endY)],0,23.)
# exact source lower/root plan mask unchanged below former upper taper.
def base(start,cutowner=False):
 end=start+4.;xl,xr,xext=(-.05,3.95,4.05)if cutowner else(.05,4.05,4.15)
 q=ex_xz([(xl,0),(xext,0),(xext,end),(xr,end),(xl,start)],-13,D+13)
 return com(q,planC if cutowner else planP)
def hip(cy,w,start,cutowner=False):
 end=start+4.;width=w+(math.sqrt(2)*.1 if cutowner else 0.);top=end+width
 xl,xr=(-.05,4.05)if cutowner else(.05,4.15)
 pts=[V(xl,cy-width,start),V(xl,cy+width,start),V(xl,cy+width,end),V(xl,cy,top),V(xl,cy-width,end),V(xl,cy-width,start)]
 s=cq.Solid.extrudeLinear(cq.Face.makeFromWires(cq.Wire.makePolygon(pts)),V(xr-xl,0,0));assert s.isValid()
 return s,top
rep={'scope':'source-local native ownership mask with staged X then Y retreat, exact lower mask/roof containment; NOT actual full source case, no secondary Y float, no physical/slicer approval','source_retained_floor_hashes':prior['retained_lower_floor_sha256'],'source_handed_archive_guard_identity':True,'attempts':[]}
# Need actual enclosure in original 1.6 roof/insert, choosing plateau width
# from the BRep missing material bounds, not guessed.
selected=None
for start in (17.,16.5,16.,15.5,15.):
 p0=base(start);c0=base(start,True);end=start+4.
 trial={'x_start_z':start,'x_end_z':end,'stations':[]}
 hipsP=[];hipsC=[]
 for i,(Fh,yy)in enumerate(zip(hands,(0.,D))):
  host=box(4.05,12,-9,9,0,23)
  aux=cut(Fh['side_positive'],box(-20,20,-15,15,22.5,23.1))
  p0l=com(p0.translate((0,-yy,0)),box(-20,20,-9,9,0,23))
  needs=[]
  for n in ('insert_positive_guard','roof_guard'):
   missing=remains(Fh[n],[host,*p0l.Solids(),*aux.Solids()])
   if missing.Solids()and vol(missing)>1e-8:needs.append(missing)
  if needs:
   yl=min(bb(q)[2]for q in needs);yh=max(bb(q)[3]for q in needs);cy=(yl+yh)/2;w=(yh-yl)/2+.02
  else:cy=0.;w=.02
  hp,top=hip(cy+yy,w,start);hc,ctop=hip(cy+yy,w,start,True)
  # Native shape returned with true normal Y clearance on the 45 plane
  # (horizontal width offset sqrt2*0.1). Both finish below visible top.
  rec={'i':i,'hand':'original'if i==0 else'full-Y-reflection','missing_y_bounds_mm':[yl,yh]if needs else None,'plateau_halfwidth_mm':w,'hip_cy_local':cy,'side_hip_close_z':top,'center_cut_close_z':ctop}
  if ctop>=22.99:
   rec['reject']='fixed23mm top, insufficient Y closure height'
  else:
   # Actual native exact guard material support in conceptual root.
   hiplocal=hp.translate((0,-yy,0));mask=[host,*p0l.Solids(),*aux.Solids(),*hiplocal.Solids()]
   rec['guard_missing_mm3']={n:vol(remains(Fh[n],mask))for n in ('insert_positive_guard','roof_guard')}
   if max(rec['guard_missing_mm3'].values())>1e-7:rec['reject']='native guard missing'
  trial['stations'].append(rec);hipsP.append(hp);hipsC.append(hc)
 rep['attempts'].append(trial);print('TRIAL',trial,flush=True);(d/'staged-root-audit.json').write_text(json.dumps(rep,indent=2))
 if all('reject'not in x for x in trial['stations']):
  selected=(start,p0,c0,hipsP,hipsC,trial);break
assert selected is not None,'no feasible staged root with unchanged geometry/top'
start,p0,c0,hp,hc,trial=selected
newP=fuse(p0,*hp);newC=fuse(c0,*hc)
assert len(newP.Solids())==len(newC.Solids())==1
# Full pair unchanged original lower transfer masks at z0..3.2 and exact
# same original visible 23mm slit (no newly extended cut/positive at top).
lower=box(-20,20,-20,D+20,0,3.2)
rep['lower_original_mask_differences_mm3']={'positive':diff(com(oldP,lower),com(newP,lower)),'center_cut':diff(com(oldC,lower),com(newC,lower))}
assert max(rep['lower_original_mask_differences_mm3']['positive']+rep['lower_original_mask_differences_mm3']['center_cut'])<1e-7
rep['visible_top_change_mm3']={'positive':vol(com(newP,box(-20,20,-20,D+20,22.99,23.01))),'center_cut':vol(com(newC,box(-20,20,-20,D+20,22.99,23.01)))}
assert max(rep['visible_top_change_mm3'].values())<1e-7
save('staged-pair-root-positive-LOCAL-mask',world(newP));save('staged-pair-root-center-transfer-LOCAL-mask',world(newC))
# Individual actual native conceptual owner fit, pre-hole and unchanged
# source dimensions. Secondary remains fully reflected hard Y (not floated).
rep['local_ownership_guards']=[]
for i,(Fh,yy)in enumerate(zip(hands,(0.,D))):
 pl=com(newP.translate((0,-yy,0)),box(-20,20,-9,9,0,23))
 cl=com(newC.translate((0,-yy,0)),box(-23,20,-9,9,0,23))
 aux=cut(Fh['side_positive'],box(-20,20,-15,15,22.5,23.1))
 side=fuse(box(4.05,12,-9,9,0,23),pl,aux)
 center=fuse(cut(cut(box(-22.5,3.95,-9,9,0,23),cl),Fh['center_receiver_cut']),Fh['center_positive'])
 # May have tiny detached local conceptual source pieces if trim intersects
 # tangencies; retain and report, no component deletion.
 rec={'station':i,'pre_hole_owner_guards':{'insert_missing':vol(cut(Fh['insert_positive_guard'],side)),'roof_missing':vol(cut(Fh['roof_guard'],side)),'bearing_missing':vol(cut(Fh['bearing_positive_guard'],center))},'owner_overlap_mm3':vol(com(side,center)),'side_solids':len(side.Solids()),'center_solids':len(center.Solids())}
 print('OWNER',rec,flush=True);rep['local_ownership_guards'].append(rec);(d/'staged-root-audit.json').write_text(json.dumps(rep,indent=2))
 save(f'station-{i}-concept-upper-source-side',side);save(f'station-{i}-concept-upper-source-center',center)
 # Exact root mask standalone section: compare native area integral to
 # analytic X-only then Y-only retreat at all .2mm layers through taper.
 for cutowner,mask in [(False,pl),(True,cl)]:
  xl,xr=(-.05,3.95)if cutowner else(.05,4.05)
  rr=trial['stations'][i];w=rr['plateau_halfwidth_mm']+(math.sqrt(2)*.1 if cutowner else 0);end=start+4.
  samples=[]
  def X(z):return min(xr,max(xl,xl+z-start))
  def W(z):return w if z<=end else max(0.,w-(z-end))
  # Input native mask area at each slice through constant-width stage and
  # Y-only closure, integrated thin slab midpoint exact (piecewise linear).
  for zz in [start-.1]+[start+.1+.2*j for j in range(int((4+w)/.2)+1)]+[22.98]:
   if zz>=22.999:continue
   q=com(mask,box(xl,xr,-9,9,zz,zz+.001));z=zz+.0005
   area_pred=(xr-X(z))*18+(X(z)-xl)*2*W(z)
   area_act=vol(q)/.001
   err=area_act-area_pred
   samples.append({'z':z,'native_area_mm2':area_act,'analytic_area_mm2':area_pred,'error_mm2':err})
  worst=max(abs(q['error_mm2'])for q in samples);rec['center_cut_section_error_max_mm2'if cutowner else'side_section_error_max_mm2']=worst
  rec['center_cut_sections'if cutowner else'side_sections']=samples
  assert worst<1e-3,(i,cutowner,worst)
  # Each z step, only X or Y retreats; crossing phase boundary, the
  # required nearest previous center support is bounded by dx+dy <= dz,
  # hence Euclidean ≤dz. Side mask nested monotonically. No diagonal
  # simultaneous growth like prior hip; this is analytic MASK proof,
  # not complete case/slicer support.
  zz=np.arange(start-.3,23.,.2) if False else [start-.3+j*.2 for j in range(math.ceil((23.-start+.3)/.2))]
  vals=[]
  for z1 in zz:
   z2=min(23.,z1+.2)
   if z2<z1:continue
   dx=X(z2)-X(z1);dy=W(z1)-W(z2);bound=dx+dy
   vals.append(dict(z0=z1,z1=z2,dx=dx,dy=dy,euclidean_path_bound_mm=bound,layer_height_mm=z2-z1))
  margin=max(q['euclidean_path_bound_mm']-q['layer_height_mm']for q in vals);assert margin<1e-9
  rec['center_cut_growth'if cutowner else'side_complement_growth']={'max_bound_minus_dz_mm':margin,'layers':vals}
  (d/'staged-root-audit.json').write_text(json.dumps(rep,indent=2))
rep['selected_transition']=trial
rep['scope_limit']='native exact source geometry concept and ownership MASK support proof only; actual original case source upper key/route wall clipping and final printed owners, mirrored secondary lower source transfer and longitudinal-only Y float not qualified'
(d/'staged-root-audit.json').write_text(json.dumps(rep,indent=2));print('STAGED COMPLETE',trial,[(x['pre_hole_owner_guards'],x['owner_overlap_mm3'],x['side_solids'],x['center_solids'])for x in rep['local_ownership_guards']],flush=True)
