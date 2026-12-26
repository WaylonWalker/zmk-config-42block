"""Final actual refined native wedge stability and measured pack service screen.
Source-native body/cover/door retained; exact desk-support convex hull from
actual contact face edges. No claim of physical mass, friction or connector fit."""
from build_wedge_family import *
from scipy.spatial import ConvexHull
model=sys.argv[1];ANGLE=float(sys.argv[2]);FRONT=float(sys.argv[3]) if len(sys.argv)>3 else 4.5;small=model=='macro9-wireless';D=Path('macro9-src/macro9/compact-native/wireless-modular/service-plate')if small else Path('t3-macro15/cad');O=Path('angle-family/out')/(str(int(ANGLE))+('-raised' if FRONT>4.5 else ''))/model/'preview'
w=ld(O/'wedge-replacement-cover.step');door=ld(D/'battery-door.step');body=[ld(D/'upper-key-module-M4-service.step'),ld(D/'lower-electronics-base-M4-service.step')]if small else [ld(D/'case.step')]
s=math.sin(math.radians(ANGLE));c=math.cos(math.radians(ANGLE));tz=FRONT-((-42 if small else -91)*s-2*c)
def rot(q):return q.rotate((0,0,0),(1,0,0),ANGLE).translate((0,0,tz))
# True contact hull sampled from real analytic native face edge curves;
# no actual triangle alteration. Contact envelope convex for wedge.
floor=[f for f in w.Faces()if f.BoundingBox().zlen<1e-6 and abs(f.BoundingBox().zmin)<1e-6]
pts=np.array([[q.x,q.y]for f in floor for e in f.outerWire().Edges()for q in [e.positionAt(t)for t in np.linspace(0,1,101)]])
hull=pts[ConvexHull(pts).vertices]
def margin(q):
 v=np.roll(hull,-1,axis=0)-hull;d=np.array(q)-hull;return float(np.min((v[:,0]*d[:,1]-v[:,1]*d[:,0])/np.linalg.norm(v,axis=1)))
bp=[rot(q)for q in body];dp=rot(door);parts=[w,*bp,dp];vol=np.array([q.Volume()for q in parts]);cen=np.array([q.Center().toTuple()for q in parts]);com=np.sum(vol[:,None]*cen,axis=0)/vol.sum()
cap=ld(Path('native-standard-cap.step'));ctop=cap.BoundingBox().zmax;z=(28 if small else 17)+ctop
keys=[(x,y)for x in ((-10,9,28)if small else(-38,-19,0,19,38))for y in ((-19,0,19)if small else(-8,11,30))]
scenarios=[]
# Model relative effective solid fill fractions independently (not physical
# material mass). Fixed door dense1.0, body .25..8, wedge .15..4. Tests
# uniform 200/400g device and normal/vertical 3N press, actual source keycap.
for wf in [.15,.4,1.]:
 for bf in [.25,.8,1.]:
  factors=np.array([wf]+[bf]*len(bp)+[1.]);q=np.sum((factors*vol)[:,None]*cen,axis=0)/sum(factors*vol)
  for mass in [.2,.4]:
   worst=[]
   for x,y in keys:
    p=np.array([x,y*c-z*s,y*s+z*c+tz]);pnormal=p[:2]+[0,p[2]*s/c]
    for mode,p0,Fz in [('vertical',p[:2],3.),('switch-normal',pnormal,3*c)]:
     pressure=(mass*9.81*q[:2]+Fz*p0)/(mass*9.81+Fz)
     worst.append({'mode':mode,'key_xy':[x,y],'center_of_pressure_mm':pressure.tolist(),'hull_margin_mm':margin(pressure)})
   scenarios.append({'wedge_effective_fill':wf,'body_effective_fill':bf,'device_mass_kg':mass,'COM':q.tolist(),'COM_hull_margin_mm':margin(q[:2]),'worst_3N_press':min(worst,key=lambda a:a['hull_margin_mm'])})
r={'scope':'actual refined CAD geometric stability and measured pack extraction after disconnected battery lead; physical mass/COM, friction, soldered lead/plug and print unverified','actual_desk_contact_area_mm2':sum(f.Area()for f in floor),'sampled_analytic_support_hull_points_mm':hull.tolist(),'uniform_source_solid_COM_mm':com.tolist(),'uniform_source_COM_hull_margin_mm':margin(com[:2]),'native_standard_cap_top_local_mm':ctop,'cap_placement_local_z_mm':28 if small else 17,'case_cap_key_press_height_local_mm':z,'scenarios':scenarios,'minimum_scenario_hull_margin_mm':min(a['worst_3N_press']['hull_margin_mm']for a in scenarios),'required_static_friction_mu_3N_normal_200g':3*s/(.2*9.81+3*c),'required_static_friction_mu_3N_normal_400g':3*s/(.4*9.81+3*c)}
# Actual source mechanical port and control exterior candidate envelopes.
if small:guards={'USB-proposed-mouth':box(-39.6,-62,-.8,13.2,20,8.0),'future-right-power-guard':box(46,-8.2,.9,6,16.4,10.2)}
else:guards={'USB-source-envelope':box(-42.6,-109,-1,13.2,18,8),'power-source-exterior-travel-envelope':box(21.9,-97,.9,16.2,6,10.2)}
r['port_guard_overlap_mm3']={k:overlap(w,rot(q))for k,q in guards.items()}
r['exterior_guard_minimum_desk_clearance_mm']={k:rot(q).BoundingBox().zmin for k,q in guards.items()}
r['angle_deg']=ANGLE;r['front_height_mm']=FRONT
# Measured pack actual source envelope and body-clearance motion. Compact
# wedge is removed first; macro15 door removed through actual tapered hatch.
if small:
 Q=D.parent;pack=ld(Q/'measured-pack-clearance.step');b=body[1];shifts=[0,-.5,-1,-2,-4,-8,-15,-30]
else:
 Q=Path('macro9-src/center-battery-m4-successor/out-measured-battery');pack=ld(Q/'clearance-local.step').rotate((0,0,0),(0,0,1),-90).translate((12,-53.5,0));b=body[0];shifts=[0,-.5,-1,-2,-4,-8,-15,-25,-40,-60,-90]
pb=bbox(pack);roi=box(pb[0]-1,pb[2]-1,-.1,pb[1]-pb[0]+2,pb[3]-pb[2]+2,12);bc=b.intersect(roi)
r['measured_noncompression_pack_motion']=[]
for dz in shifts:
 p=pack.translate((0,0,dz));q={'local_drop_mm':dz,'actual_source_case_overlap_mm3':overlap(p,bc) if bc.Solids() else 0.0,'wedge_overlap_mm3':None if small else overlap(rot(p),w)};r['measured_noncompression_pack_motion'].append(q);print(model,q,flush=True)
r['pack_clearance_motion_sample_pass']=all(max(a['actual_source_case_overlap_mm3'],a['wedge_overlap_mm3']or 0)<1e-6 for a in r['measured_noncompression_pack_motion'])
(O/'final-refined-stability-pack-service.json').write_text(json.dumps(r,indent=2));print('final',model,r['minimum_scenario_hull_margin_mm'],r['pack_clearance_motion_sample_pass'],r['port_guard_overlap_mm3'],flush=True)
