"""Bounded source-native protected U-route wall and local root concept.
No edits to canonical case or frozen coupon, no screw hole or fully integrated case.
"""
from pathlib import Path
import argparse,sys,json,math,time
from dataclasses import replace
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--repo',type=Path,required=True);A.add_argument('--coupon',type=Path,required=True);A.add_argument('--prior',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args()
r=a.repo.resolve()/'cad/v22';c=a.coupon.resolve();d=a.out.resolve();d.mkdir(parents=True,exist_ok=True)
base=r/'dec26-joined-family-full-source-ci';wiring=r/'dec26-wire-plate-guard/wiring-native';row=r/'dec26-front-transverse'
sys.path[:0]=[str(a.prior.resolve()),str(c/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(base),str(base/'lower_v9'),str(row),str(row/'wiring-native'),str(wiring),str(r/'dec26-source-battery-corridor')]
from reusable_joint import native_feature_tools,place
from determinate import parts,hardware,box,ex_xz,ex_xy,guide
from datum_audit import audit
from case_outer import build as stock_build
from layout_exact import build as layout
from assemble_negative_v9 import build as key_build
from center_return_native import tool as utool,CenterReturn
from center_thumb_return_native import tool as thumb_utool,ThumbReturn
from right_regular_miter_all import make_tool as rightrow
from thumb_row_native import tools as thumb_rows
from thumb_column_native import tool as thumb_col
from source_battery_corridor import branch,curved,connector
from source_front_transverse_groove import tool as broad_groove
from serial_ops import cut,intersect,fuse
TOL=1e-7
def vol(q):return sum(x.Volume(1e-8) for x in q.Solids())
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def boxes(a,b):
 x,y=a.BoundingBox(),b.BoundingBox();return x.xmax>=y.xmin and x.xmin<=y.xmax and x.ymax>=y.ymin and x.ymin<=y.ymax and x.zmax>=y.zmin and x.zmin<=y.zmax
def checked(q,what,one=False):
 if not q.isValid()or(one and len(q.Solids())!=1):raise RuntimeError((what,'invalid native result',len(q.Solids())))
 return q
def common(a,b):
 if not boxes(a,b):return None
 q=checked(intersect(a,b).clean(),'native common')
 return q if vol(q)>1e-10 else None
def ov(a,b):
 q=common(a,b);return 0. if q is None else vol(q)
def minus(a,b,label):
 if b is None or not boxes(a,b):return a
 q=checked(cut(a,b).clean(),label)
 return q
def add(a,b,label):
 if b is None:return a
 q=checked(fuse(a,b).clean(),label)
 return q
def each(q):return [] if q is None else q.Solids()
def U(qs):return cq.Compound.makeCompound([s for q in qs for s in each(q)])
def exact_delta(a,b):
 return [vol(minus(a,b,'directed a-b')),vol(minus(b,a,'directed b-a'))]
def trim(q,tools,label):
 for n,t in tools:
  if t is not None:q=minus(q,t,label+' '+n)
 return q
def put(name,q):
 if q is not None and vol(q)>1e-10:cq.exporters.export(q,str(d/(name+'.step')))
rep={'scope':'bounded source-native lower-slab ownership and authored U0/U1 material-sleeve proof with native 45 root MASK only; no upper case, screw bores, rear access or physical release','stages':[]}
def save():(d/'wall-root-audit.json').write_text(json.dumps(rep,indent=2))
C=json.loads((a.prior/'search-proof/internal-setback-mandatory-map.json').read_text())
ss=sorted([v for v in C['stations']if v.get('conditional_survivor')],key=lambda v:v['xy_mm'][1]);assert len(ss)==2
x,y=ss[0]['xy_mm'];theta=ss[0]['yaw'];D=math.dist(ss[0]['xy_mm'],ss[1]['xy_mm']);assert abs(theta-ss[1]['yaw'])<1e-7
tr=lambda q:place(q,x,y,theta)
local=lambda q:q.translate((-x,-y,0)).rotate((0,0,0),(0,0,1),-theta)
assert (local(cq.Vertex.makeVertex(*ss[1]['xy_mm'],0)).Center()-V(0,D,0)).Length<1e-7
# Lower slab ends above the guarded Ø3.6 U return roof z2.7. Exact source
# local stock through both stations and ownership root ends; original outer
# seam is x=4 in this new local reference (0.1 mm gap).
roi=tr(box(-12,5.2,-13,D+13,0,3.2));stock,_=stock_build();raw=common(stock,roi);assert raw is not None
rep['source_roi']={'local_mm':[-12,5.2,-13,D+13,0,3.2],'missing_from_native_stock_mm3':vol(roi)-vol(raw),'stations':ss,'source_pair_sep_mm':D}
assert abs(vol(roi)-vol(raw))<1e-6
# Source native authored center U miter and side exact source-miter tools;
# source R1 blend not reconstructed; actual route Ø2 and guard Ø3.6
# produced by the original exact authored source parameterization.
orig=[]
for i in range(3):orig.append((f'center-U{i}',utool(i)));orig.append((f'right-row{i}',rightrow(i)[0]))
orig.append(('center-thumb-U',thumb_utool()))
# Include actual original side thumb return components in any overlap.
t,bs=thumb_rows(side='right');orig.extend([('right-thumb-row',t)]+[(f'right-thumb-row-{k}',b)for k,b in bs])
for i in range(3):orig.append((f'right-thumb-col-{i}',thumb_col(i,'right')))
orig.extend([('battery-diagonal',branch()[0]),('battery-curve',curved()[0]),('battery-connector',connector())])
g,meta=broad_groove();orig.append(('source-broad-front-groove',g))
neg=key_build(marker_diameter=.05);assert neg.isValid() and len(neg.Solids())==1
for i,k in enumerate(layout()):
 q=neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))
 if boxes(raw,q):orig.append((f'right-key{i+1}-native-negative',q))
src=raw;used=[]
for n,t in orig:
 rt=common(raw,t)
 if rt is not None:
  before=vol(src);src=minus(src,rt,'source local original '+n);used.append(dict(name=n,tool_common_mm3=vol(rt),removed_mm3=before-vol(src)))
rep['original_clipped_tools']=used;rep['source_material_valid']=src.isValid();rep['source_material_solids']=len(src.Solids());save()
put('source-local-unsplit-floor',src);print('SOURCE SLAB',vol(src),len(src.Solids()),used,flush=True)
# Exact original seam partition as current true authored straight segment.
C0=common(src,tr(box(-12,3.95,-13,D+13,-.1,3.3)));S0=common(src,tr(box(4.05,5.2,-13,D+13,-.1,3.3)))
assert C0 is not None and S0 is not None;assert ov(C0,S0)<TOL
original_union=U([C0,S0]);put('source-original-center-floor',C0);put('source-original-side-floor',S0)
guards=[]
for i in (0,1):
 g=common(raw,utool(i,replace(CenterReturn(),diameter=3.6)))
 if g is not None:guards.append((f'U{i}-radius1.8',g));put(f'original-U{i}-guard-local',g)
W=[]
for n,g in guards:
 cm=common(C0,g);sm=common(S0,g);W.append((n,g,cm,sm))
 rep['stages'].append({'wall':n,'center_original_material_mm3':0 if cm is None else vol(cm),'side_original_material_mm3':0 if sm is None else vol(sm),'guard_original_union_mm3':ov(original_union,g)})
 put(n+'-center-original-wall',cm);put(n+'-side-original-wall',sm)
save()
# Candidate root strip preserves visible original source slit at top z>=22.5,
# transfers only original lower material and intentional former slit fill. 45°
# side root recedes toward +X with Z; complementary center growth <=1:1.
# Plan ends also taper 45° to original seam. Root tool itself is NOT a case.
endY=D+9.
root_pos=ex_xz([(.05,0),(4.15,0),(4.15,22.5),(4.05,22.5),(.05,18.5)],-13,D+13)
root_pos=common(root_pos,ex_xy([(.05,-9),(4.05,-13),(4.15,-13),(4.15,endY+4),(4.05,endY+4),(.05,endY)],0,23.))
root_cut=ex_xz([(-.05,0),(4.05,0),(4.05,22.5),(3.95,22.5),(-.05,18.5)],-13,D+13)
root_cut=common(root_cut,ex_xy([(-.05,-9),(3.95,-13),(4.05,-13),(4.05,endY+4),(3.95,endY+4),(-.05,endY)],0,23.))
assert root_pos is not None and root_cut is not None
put('prospective-45deg-root-positive-mask',tr(root_pos));put('prospective-45deg-root-center-transfer-mask',tr(root_cut))
# Root masks are separate conceptual geometry, not full case fit. In low slab
# preserve entire original U guard volume ownership; do not replace original
# wall by a weaker new thin web. Transfer positive is source local material
# only, never plugs authored source corridor void.
rootP=common(src,tr(root_pos));rootC=common(C0,tr(root_cut));assert rootP is not None and rootC is not None
rootP=trim(rootP,guards,'root positive keeps original guard')
rootC=trim(rootC,guards,'root cut preserves original guard')
# actual frozen native contact, guide and hardware guard before any new relief
pa=native_feature_tools();pb=native_feature_tools(secondary_yaw=True);p=pa['p'];ca,cb=parts(p);h,sh,pi,*_=hardware(p)
da=audit(p,ca.cut(h,sh).clean(),cb.cut(pi).clean());assert da['counts']=={'X':2,'Y':1,'Z':3} and da['rank']==6 and da['all_compressive']
contact={}
for i,j in enumerate(da['rows']):
 u,Ux,v,Vy,z,Z=j['bounds'];contact[f'datum-{i}-{j["axis"]}']=box(u-.8,Ux+.8,v-.8,Vy+.8,z-.8,Z+.8)
contact['whole-guide']=guide(p)
positive=[];receivers=[]
for i,(s,F)in enumerate(zip(ss,(pa,pb))):
 T=lambda q:place(q,*s['xy_mm'],s['yaw'])
 fullP=T(F['side_positive']);fullC=T(F['center_receiver_cut'])
 lp=common(fullP,src);lc=common(fullC,C0);assert lp is not None and lc is not None
 # Exact lower slab source-positive relief only of NEW auxiliary tongue, not
 # original source wall. Receiver clearance excludes original center sleeve.
 beforeP=lp;beforeC=lc
 lp=trim(lp,guards,'aux positive U relief')
 for n,g,cm,sm in W:
  if cm is not None:lc=minus(lc,cm,'receiver preserves original U wall')
  # Whole original guard ownership maintained in this lower model even where
  # authored source slit/route void lies in it.
  lc=minus(lc,g,'receiver excludes full authored U guard')
 lossP=minus(beforeP,lp,'exact auxiliary material relief');lossC=minus(beforeC,lc,'receiver excluded')
 protect={**contact,**{n:F[n] for n in ('insert_positive_guard','bearing_positive_guard','roof_guard')}}
 val={n:ov(lossP,T(q)) for n,q in protect.items()};valC={n:ov(lossC,T(q))for n,q in protect.items()}
 rep['stages'].append({'station':i,'positive_auxiliary_removed_mm3':vol(lossP),'receiver_cutter_excluded_mm3':vol(lossC),'protected_contact_guide_hardware_loss_mm3':val,'protected_contact_guide_hardware_receiver_change_mm3':valC,'relieved_positive_solids':len(lp.Solids()),'receiver_solids':len(lc.Solids())});save()
 print('STATION LOSSES',rep['stages'][-1],flush=True)
 if max([*val.values(),*valC.values()])>TOL:raise RuntimeError('protected contact/guide/hardware loss')
 positive.append(lp);receivers.append(lc);put(f'station{i}-aux-relieved-positive-floor',lp);put(f'station{i}-receiver-wall-excluded-floor',lc)
# Apply only to isolated source-derived floor proof (never actual full case).
Cn=C0;Sn=S0
Cn=minus(Cn,rootC,'center ownership transfer clearing')
for i,(p,cq1)in enumerate(zip(positive,receivers)):
 Cn=minus(Cn,cq1,f'center receiver {i}')
 Cn=minus(Cn,p,f'center positive ownership {i}')
Sn=add(Sn,rootP,'side root connection')
for i,p in enumerate(positive):Sn=add(Sn,p,f'side tongue {i}')
assert Cn.isValid() and Sn.isValid()
put('center-floor-revised-LOCAL',Cn);put('side-floor-revised-LOCAL',Sn)
rep['new_local_parts']={'center_solids':len(Cn.Solids()),'side_solids':len(Sn.Solids()),'common_mm3':ov(Cn,Sn),'new_part_center_volume':vol(Cn),'new_part_side_volume':vol(Sn)}
new_union=U([Cn,Sn]);assert rep['new_local_parts']['common_mm3']<TOL
rep['wall_exact']=[]
for n,g,cm,sm in W:
 a0=common(C0,g);a1=common(Cn,g);b0=common(S0,g);b1=common(Sn,g)
 def dd(a,b):
  if a is None or b is None:return [0 if a is None else vol(a),0 if b is None else vol(b)]
  return exact_delta(a,b)
 a_diff=dd(a0,a1);b_diff=dd(b0,b1)
 rec={'name':n,'center_directional_wall_mm3':a_diff,'side_directional_wall_mm3':b_diff,'source_guard_union_volume_mm3':ov(original_union,g),'new_guard_union_volume_mm3':ov(new_union,g)}
 rep['wall_exact'].append(rec);print('WALL EXACT',rec,flush=True);save()
 assert max(a_diff+b_diff)<TOL
rep['actual_route_residual_mm3']={n:ov(new_union,t)for n,t in orig if n.startswith(('center-U','right-row','center-thumb'))}
print('ROUTES',rep['actual_route_residual_mm3'],flush=True);save()
assert max(rep['actual_route_residual_mm3'].values())<TOL
# Source union material change may be intentional only near relocated slit
# and receiver, outside exact source U guards. Verify against protected
# guard and explicit native local operation envelopes, no external addition.
rep['union_changes']={'original_mm3':vol(original_union),'new_mm3':vol(new_union),'added_outside_source_unsplit_material_mm3':vol(minus(new_union,src,'source union outside known material'))}
removed=minus(original_union,new_union,'net original material loss');added=minus(new_union,original_union,'net new material')
rep['union_changes'].update(net_removed_mm3=vol(removed),net_added_mm3=vol(added),guard_removed_mm3={n:ov(removed,g)for n,g in guards},guard_added_mm3={n:ov(added,g)for n,g in guards})
put('actual-local-floor-net-loss',removed);put('actual-local-floor-net-add',added)
save()
assert rep['union_changes']['added_outside_source_unsplit_material_mm3']<TOL and max([*rep['union_changes']['guard_removed_mm3'].values(),*rep['union_changes']['guard_added_mm3'].values()])<TOL
# Native root cross-section analytic width by Z, independently verify root mask
# growth/shrink rate at middle plane, not claim full-case mesh support.
values=[]
for z in (0.2,2.8,18.5,18.7,19.3,20.3,21.3,22.3,22.49):
 t=common(root_pos,box(-10,10,-.01,.01,z,z+.001));values.append({'z':z,'min_x':t.BoundingBox().xmin,'max_x':t.BoundingBox().xmax})
rep['root_45_section']=values
slopes=[abs(y['min_x']-x['min_x'])/(y['z']-x['z'])for x,y in zip(values,values[1:])]
rep['root_45_max_horizontal_mm_per_z_mm']=max(slopes)
rep['pass_only_wall_local_floor']=True
rep['unresolved']='actual upper ownership/roof and final local extrusion/driver wall, full root guard, 2mm cover actual aperture, secondary Y float and physical support-free proof not qualified'
save();print('LOWER WALL LOCAL PASS',rep['new_local_parts'],rep['union_changes'],flush=True)
