"""Light source-only feasibility bounds from exact native guard/phase evidence.
Read existing BRep and analytic support functions, no body reconstruction or edits."""
from pathlib import Path
import argparse,json,math,hashlib
import cadquery as cq
from cadquery import Vector as V
from layout_exact import build as layout
A=argparse.ArgumentParser();A.add_argument('--inputs',type=Path,required=True);A.add_argument('--staged',type=Path,required=True);A.add_argument('--cone',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args();D=a.inputs.resolve();S=a.staged.resolve();C=a.cone.resolve();o=a.out.resolve();o.mkdir(parents=True,exist_ok=True)
H=D/'porta-handed-root-proof/bundle/proof';P=D/'porta-tested-joint-placement/alternatives-bundle/proof'
def load(root,n):return cq.importers.importStep(str(root/(n+'.step'))).val()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def box(x,X,y,Y,z,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,V(x,y,z))
def common(a,b):
 q=a.intersect(b).clean();assert q.isValid();return q
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
mirror=load(H,'reflected-roof_guard');mirinsert=load(H,'reflected-insert_positive_guard')
roof=mirror.mirror('XZ');insert=mirinsert.mirror('XZ');need=load(H,'station-0-roof-support-requiring-root')
# Nominal source regular cap20 box grid in native local axis. Existing
# exact seam segment x'=60; local station x'=60-setback, theta6°.
keys=layout();st=json.loads((P/'internal-setback-mandatory-map.json').read_text())
ss=sorted([x for x in st['stations'] if x.get('conditional_survivor')],key=lambda x:x['xy_mm'][1])
k0=[]
for k in keys:
 ca=math.cos(math.radians(6));si=math.sin(math.radians(6));lx=k['x']*ca+k['y']*si;ly=-k['x']*si+k['y']*ca
 if abs(lx-70)<1e-6 and abs(k['rotation']-6)<1e-6:k0.append((lx,ly-10,ly+10))
assert len(k0)==3
# exact no-planar-return conflict at same central seam and any modest
# +-15deg whole-hand yaw rotation, with nominal cap keepout retained.
rg=common(roof,box(-25,25,-25,25,10.1,30));ig=common(insert,box(-25,25,-25,25,10.1,30))
def bound_angle(deg):
 tr=lambda q:q.rotate((0,0,0),(0,0,1),deg)
 mn=max(tr(rg).BoundingBox().xmax,tr(ig).BoundingBox().xmax)
 # Native linear support function max(z-x') from actual required roof
 # material shape; visible slit x=s+.05,z23.
 mx=23-.05-math.sqrt(2)*tr(need).rotate((0,0,0),(0,1,0),45).BoundingBox().zmax
 return {'rotation_deg':deg,'min_setback_cap_mm':mn,'max_setback_45_return_mm':mx,'gap_feasibility_mm':mx-mn}
angles=[bound_angle(x)for x in range(-15,16)]
def radial_box(q):
 b=bb(q);return math.hypot(max(abs(b[0]),abs(b[1])),max(abs(b[2]),abs(b[3])))
# Support function in plane is Lipschitz in angle <= bounding radial
# support. This bounds unsampled gap between adjacent 1deg native samples.
L=max(radial_box(rg),radial_box(ig))+radial_box(need);half=math.radians(.5)*L
best=max(x['gap_feasibility_mm']for x in angles)
zero=angles[15];maxSetback=zero['max_setback_45_return_mm']
# True native volume intersects nominal cap box at planar allowed MAX.
g=common(rg,box(maxSetback,25,-25,25,10.1,30))
reloc={'source_cap_grid_local_x_inner_mm':60,'source_cap_grid_y_intervals_mm':k0,'candidate_local_y':[(-s['xy_mm'][0]*math.sin(math.radians(s['yaw']))+s['xy_mm'][1]*math.cos(math.radians(s['yaw'])))for s in ss],
       'zero_rotation_min_setback_mm':zero['min_setback_cap_mm'],'zero_rotation_max_setback_mm':maxSetback,'planar_disjoint_interval_mm':zero['min_setback_cap_mm']-maxSetback,'native_guard_cap_intrusion_at_max_setback_mm3':vol(g),'angles':angles,'angular_Lipschitz_mm_per_rad':L,'worst_halfstep_margin_mm':half,'continuous_gap_upper_bound_mm':best+half,'scope':'nominal cap20 guard (retained conservative), current same straight source seam, near original candidate positions. Modest independent opposite handed yaw ±15deg also cannot rescue planar return; not all remote seam geometry or nonplanar fronts.'}
# Exact roof support bbox upper release corridor. User required original
# source 1.6 roof and insert guard; true support material inside x<=3.95.
corr=[]
for z in (12.,13.,14.,15.,16.,17.,18.,19.):
 q=[common(v,box(-25,25,-25,25,z,24))for v in (roof,insert)]
 q=[v for v in q if v.Solids()]
 xx=max(v.BoundingBox().xmax for v in q)
 yl=min(v.BoundingBox().ymin for v in q);yh=max(v.BoundingBox().ymax for v in q)
 corr.append({'z_at_or_above':z,'mandatory_side_max_x':xx,'mandatory_side_y_min':yl,'mandatory_side_y_max':yh,'clear_center_corridor_width_to_x3.95':3.95-xx})
# Exact source actual corner phase residuals from saved STEP witnesses.
audit=json.loads((C/'cone-correction-audit.json').read_text());ref=json.loads((S/'auxiliary-correction-audit.json').read_text())
source_center=load(S,'station-0-concept-corrected-center');receiver=load(S,'station-0-corrected-receiver')
# Native exact support seed cross-section disk at z12, diameter .5, inset
# x−.4 y±8.6 from old receiver. This is mathematical source-center witness.
def faces(q,z):return cq.Workplane(obj=q).section(z).val()
seeds=[]
for sy in (-1,1):
 v=V(-.4,sy*8.6,12.)
 circle=cq.Face.makeFromWires(cq.Wire.makeCircle(.25,v,V(0,0,1)))
 sec=faces(source_center,12.)
 comface=sec.intersect(circle).clean()
 ar=sum(f.Area()for f in comface.Faces())
 seeds.append({'xyz':v.toTuple(),'seed_disk_area_mm2':circle.Area(),'supported_area_mm2':ar,'seed_exact_native_center':source_center.isInside(v,1e-8),'seed_disk_missing_mm2':circle.Area()-ar})
# Read exact representative failed patch native STEP (not bbox center) and
# evaluate direct/bypass path line-clearance against 3D required guard and receiver.
# These are path witnesses, not full continuous region/support certification.
obstacles={'side-roof':roof,'side-insert':insert,'receiver':receiver}
def segment(a,b):
 e=cq.Edge.makeLine(V(*a),V(*b))
 return {'xy_distance':math.hypot(b[0]-a[0],b[1]-a[1]),'dz':b[2]-a[2],'clearance_mm':{n:e.distance(q)for n,q in obstacles.items()}}
def path(seed,target,bypass=False):
 a=seed['xyz'];b=target
 if not bypass:pieces=[segment(a,b)]
 else:
  yy=math.copysign(6.4,a[1]);xy=(3.1,yy)
  z=a[2]+math.hypot(xy[0]-a[0],xy[1]-a[1])
  if b[2]<=z:return {'not_enough_time':True}
  w=(xy[0],xy[1],z);pieces=[segment(a,w),segment(w,b)]
 return {'segments':pieces,'speed_le1':all(q['xy_distance']<=q['dz']+1e-8 for q in pieces),'min_native_clearance_mm':min(v for q in pieces for v in q['clearance_mm'].values())}
targets=[]
# Worst native patch from each phase, plus earliest phase0 small residual
# near roof lower X, and latest representative. Use actual native centroids.
rows=audit['stations'][0]['phases']
for row in rows:
 vals=[q for q in row['center']if q.get('new_area_beyond45_mm2',0)>1e-7]
 for zz in ([max(vals,key=lambda q:q['new_area_beyond45_mm2'])]+([vals[0],vals[-1]] if row['phase']==0 else [])):
  z=zz['z'];name=f'station-0-center-phase{row["phase"]:.2f}-z{z:.2f}-residual'
  q=load(C,name)
  for f1 in q.Faces():
   if f1.Area()<1e-8:continue
   c=f1.Center().toTuple();t={'phase':row['phase'],'z':z,'patch_area':f1.Area(),'native_centroid':c,'bbox':bb(f1)}
   paths=[dict(seed=j,kind='direct',**path(s,c))for j,s in enumerate(seeds)]+[dict(seed=j,kind='right-corridor-bypass',**path(s,c,True))for j,s in enumerate(seeds)]
   t['paths']=paths;t['feasible_point_path']=any(q.get('speed_le1') and q.get('min_native_clearance_mm',-1)>1e-6 for q in paths)
   t['feasible_half_mm_diameter_tube_path']=any(q.get('speed_le1')and q.get('min_native_clearance_mm',-1)>=.25 for q in paths)
   targets.append(t)
out={'scope':'light exact native BRep guard support bounds and path witness analysis only; no actual root geometry or production case/coupon modifications. Nominal source cap guards retained; point/tube path existence is not full Euclidean reachable-front proof.','relocation_planar':reloc,'future_mandatory_side_guard_corridor':corr,'seed_native_center_section':seeds,'residual_point_paths':targets,'prior_phase_max_unsupported_mm2':{str(p['phase']):p['center_max_mm2']for p in rows},'input_sha256':{n:sha(H/n)for n in ['reflected-roof_guard.step','reflected-insert_positive_guard.step','station-0-roof-support-requiring-root.step']}}
(o/'source-feasibility-bounds.json').write_text(json.dumps(out,indent=2))
print('RELOCATION',zero,'continuous gap upper',best+half,'intrusion',vol(g))
print('CORRIDOR',corr)
print('SEEDS',seeds)
print('PATHS',[(t['z'],round(t['patch_area'],6),t['feasible_point_path'],t['feasible_half_mm_diameter_tube_path'])for t in targets])
