"""Native parametric 15-30-45-degree continuous replacement-cover tilt wedge.
Source inputs: actual committed/CI-native case, cover, door STEP. Original
case body and its mating cover remain unmodified. Actual native cover itself
is extended from its existing source bottom outline, not a copied mesh.
Geometry is desk-down, true solid with slicer infill; no protruding feet/ribs.
"""
from pathlib import Path
import argparse,math,json,sys,cadquery as cq
import numpy as np
from raw_mesh_audit_vector import audit as raw
V=cq.Vector
ANGLE=30.;FRONT=4.5;OVERLAP=.075;EDGE_CHAMFER=.75
def ld(p):return cq.importers.importStep(str(p)).val()
def valid(q,label):
 assert q.isValid() and len(q.Solids())==1,(label,q.isValid(),len(q.Solids()))
 return q
def bbox(q):b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def overlap(a,b):
 aa,bb=a.BoundingBox(),b.BoundingBox()
 if aa.xmax<bb.xmin or aa.xmin>bb.xmax or aa.ymax<bb.ymin or aa.ymin>bb.ymax or aa.zmax<bb.zmin or aa.zmin>bb.zmax:return 0.
 return a.intersect(b).Volume()
def prism(w,v):return cq.Solid.extrudeLinear(w,[],v)
def box(x,y,z,w,d,h):return cq.Solid.makeBox(w,d,h,V(x,y,z))
def circle(r,x,y,z,h,vec=(0,0,-1)):return cq.Solid.makeCylinder(r,h,V(x,y,z),V(*vec))
def roundwire(w,d,cx,cy,z,rad):
 f=cq.Sketch().rect(w,d).vertices().fillet(rad)._faces.Faces()[0]
 return f.outerWire().translate((cx,cy,z))
def bottomface(q):
 fs=[f for f in q.Faces()if f.BoundingBox().zlen<1e-6 and abs(f.BoundingBox().zmin+2)<1e-6]
 assert fs;return max(fs,key=lambda f:f.Area())
def mr(p):return [round(a,8) for a in p]
def pose_door15(d,a,dy,dz):
 return d.translate((-12,53.5,0)).rotate((0,0,0),(0,0,1),90).rotate((0,-27,1.5),(1,-27,1.5),a).translate((0,dy,dz)).rotate((0,0,0),(0,0,1),-90).translate((12,-53.5,0))
def build(model,folder,preview=False,angle=30.,front=4.5):
 global ANGLE,FRONT
 ANGLE=float(angle);FRONT=float(front);assert ANGLE in (15.,30.,45.) and FRONT>=4.5
 folder=Path(folder);out=Path('angle-family/out')/(str(int(ANGLE))+('-raised' if FRONT>4.5 else ''))/model;out=out/'preview' if preview else out;out.mkdir(parents=True,exist_ok=True)
 compact=model=='macro9-wireless';cover=ld(folder/'bottom-cover.step');door=ld(folder/'battery-door.step')
 bodies=[ld(folder/'upper-key-module-M4-service.step'),ld(folder/'lower-electronics-base-M4-service.step')] if compact else [ld(folder/'case.step')]
 f=bottomface(cover);outer=f.outerWire();bb=outer.BoundingBox();s=math.sin(math.radians(ANGLE));c=math.cos(math.radians(ANGLE))
 tz=FRONT-(bb.ymin*s-2*c)
 def rot(q):return q.rotate((0,0,0),(1,0,0),ANGLE).translate((0,0,tz))
 def unrot(q):return q.translate((0,0,-tz)).rotate((0,0,0),(1,0,0),-ANGLE)
 coverp=rot(cover);doorp=rot(door);bodyp=[rot(q)for q in bodies]
 stock=valid(prism(rot(outer),V(0,0,-160)).intersect(box(-200,-200,0,400,400,200)),'continuous native vertical-wall sloped wedge')
 # Existing source circular screw and control opening centers from native
 # bottom face. Wedge tunnels below cover only; original seats remain intact.
 inner=[w for w in f.Wires()if cq.Face.makeFromWires(w).Area()<cq.Face.makeFromWires(outer).Area()-1e-6]
 holes=[];screw_axes=[];reset_axes=[];hatch_wire=None
 for w in inner:
  a=cq.Face.makeFromWires(w).Area();p=w.Center();b=w.BoundingBox()
  if a>500:hatch_wire=w;continue # actual independent battery hatch handled below
  rad=math.sqrt(a/math.pi)
  if abs(rad-4.15)<.08:role='M4';r=4.15;screw_axes.append((p.x,p.y))
  else:role='control';r=rad+.4;reset_axes.append((p.x,p.y,rad))
  q=rot(circle(r,p.x,p.y,-2+OVERLAP+.05,200));holes.append(q)
 # Macro15 source door actual accepted alternate tilt/slide sequence. The
 # wedge opening uses conservative true motion envelope XY bounds + .8 mm.
 # Compact source door straight withdrawal tab extends near rear edge; keep
 # smooth continuous rear wall by using open-top local relief and remove
 # wedge (same original cover screws) before battery servicing.
 if compact:poses=[door.translate((0,0,z))for z in [0,-.25,-.5,-1,-2,-4,-8,-15]];service='remove wedge replacement cover, then original independent battery hatch; top relief only';relief_depth=.8
 else:
  seq=[(0,0,0),(-2.5,0,0),(-5,0,0),(-7.5,0,0)]+[(-7.5,y,0)for y in [.0625,.125,.1875,.25]]+[(a,.25,0)for a in [-8.125,-8.75,-9.375,-10]]+[(-10,y,0)for y in [.5,.75,1]]+[(-10,1,z)for z in [-1,-2,-3,-4,-8,-15,-25,-45,-70,-100]]
  poses=[pose_door15(door,*a)for a in seq];service='through native bottom service viewport; lift device off desk to withdraw independent actual battery door';relief_depth=200.
 bbs=[bbox(q)for q in poses[:(16 if not compact else 1)]]
 x0=min(b[0]for b in bbs)-.8;x1=max(b[1]for b in bbs)+.8;y0=min(b[2]for b in bbs)-.8;y1=max(b[3]for b in bbs)+.8
 # Rounded native XY profile conservatively encloses the actual door body.
 # Use tiny corner radius relative to .8mm margin so corners remain included.
 def offset(w,d):
  if d==0:return w
  q=max(w.offset2D(d,kind='arc'),key=lambda a:cq.Face.makeFromWires(a).Area())
  assert cq.Face.makeFromWires(q).Area()>cq.Face.makeFromWires(w).Area();return q
 if compact:
  # actual rounded tab profile, .45 radial and .8 downward clearance;
  # no broad rectangular overhang ring and no pressure against hatch.
  dw=offset(bottomface(door).outerWire(),.45).translate((0,0,.04))
  holes.append(rot(prism(dw,V(0,0,-.84))))
  relief_method='actual source door contour +.45, .8 shallow relief, cover removal service'
 else:
  assert hatch_wire is not None
  # Source aperture opens from exact actual contour into gently relieved
  # source-normal throat; only .206mm lateral growth per mm depth, with
  # 30deg pose this geometric wall remains within ~42deg from vertical.
  near,far=(.8,.8) if ANGLE==45 else (.15,1.8)
  wa=offset(hatch_wire,near).translate((0,0,.05))
  wb=offset(hatch_wire,far).translate((0,0,-8))
  tr=valid(cq.Solid.makeLoft([wa,wb],ruled=True),'native gradual aperture throat')
  down=prism(wb.translate((0,0,.025)),V(0,0,-200))
  zz=valid(tr.fuse(down).clean(),'native contoured through service viewport')
  holes.append(rot(zz))
  relief_method=f'native actual hatch profile +{near}→+{far} over8mm source-normal service throat then full open continuation'
 ext=stock
 for i,h in enumerate(holes):ext=valid(ext.cut(h),'native open service/driver geometry '+str(i));print(model,'cut',i+1,flush=True)
 # Edge treatment confined to desk-facing perimeter; actual source cover
 # mating face and its native upper bosses untouched. All desk entries receive
 # small round-free chamfer if native simultaneous operation succeeds.
 es=[e for e in ext.Edges()if abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6]
 print(model,'desk edges',len(es),flush=True)
 chamfer_mode='none';chamfer_failure=None
 if es:
  try:ext=valid(ext.chamfer(EDGE_CHAMFER,None,es),'native desk perimeter + service lips chamfer');chamfer_mode='all desk perimeter/opening edges .75×45°'
  except Exception as e:
   chamfer_failure=str(e)
   # Largest desk-facing outer face outer-wire edges are genuine perimeter;
   # opening lips are not modified in this fallback, explicitly report.
   fs=[f for f in ext.Faces()if f.BoundingBox().zlen<1e-6 and abs(f.BoundingBox().zmin)<1e-6];fa=max(fs,key=lambda q:q.Area());ee=list(fa.outerWire().Edges())
   try:ext=valid(ext.chamfer(EDGE_CHAMFER,None,ee),'native desk exterior chamfer');chamfer_mode='exterior perimeter .75×45°; service lips unchamfered'
   except Exception as e2:
    # Real source feature chronology: chamfer continuous outer blank BEFORE
    # the native service cuts; avoids intersecting corner edge operations.
    sedges=[e for e in stock.Edges()if abs(e.BoundingBox().zmin)<1e-6 and abs(e.BoundingBox().zmax)<1e-6]
    ext=valid(stock.chamfer(EDGE_CHAMFER,None,sedges),'native outer blank pre-cut desk chamfer')
    for i,h in enumerate(holes):ext=valid(ext.cut(h),'native source service after outer desk chamfer')
    chamfer_mode='exterior blank pre-cut .75×45°; service lips unchamfered'
 wedge=valid(coverp.fuse(ext).clean(),'one continuous native wedge replacement cover');print(model,'wedge valid',wedge.Volume(),flush=True)
 if preview:
  for n,q in [('wedge-replacement-cover',wedge),('door-installed',doorp),*(('body-'+str(i+1),q)for i,q in enumerate(bodyp))]:
   cq.exporters.export(q,str(out/(n+'.step')));q.exportStl(str(out/(n+'.stl')),.025,.1)
  print(model,'actual native preview raw',raw(out/'wedge-replacement-cover.stl'),flush=True);return
 # Source cover itself is intact (seats, pilot bosses and mating material).
 source_missing=coverp.cut(wedge).Volume();wlocal=unrot(wedge)
 actual_above=wlocal.intersect(box(-200,-200,-2+1e-6,400,400,80)).cut(cover).Volume()
 rep={'scope':'actual native one-piece angle family wedge replacement cover on committed source geometry, no new case mods; actual fit geometry not physical print certification','model':model,'angle_deg':ANGLE,'front_height_mm':FRONT,'rear_height_at_source_perimeter_mm':FRONT+(bb.ymax-bb.ymin)*s,'desk_footprint_dimensions_mm':[wedge.BoundingBox().xlen,wedge.BoundingBox().ylen],'wedge_bbox_world':bbox(wedge),'source_cover_missing_mm3':source_missing,'new_material_above_source_outer_cover_plane_mm3':actual_above,'extension_volume_mm3':ext.Volume(),'complete_wedge_volume_mm3':wedge.Volume(),'edge_chamfer':chamfer_mode,'edge_chamfer_initial_failure':chamfer_failure,'source_outer_corner_retained':True,'service_method':service,'door_relief_source_bounds_mm':[x0,x1,y0,y1],'door_relief_method':relief_method,'body_interference_mm3':[overlap(wedge,q)for q in bodyp],'door_installed_interference_mm3':overlap(wedge,doorp),'M4':[]}
 print(model,'static',source_missing,actual_above,rep['body_interference_mm3'],rep['door_installed_interference_mm3'],flush=True)
 assert max(abs(source_missing),abs(actual_above),rep['door_installed_interference_mm3'],*rep['body_interference_mm3'])<1e-5
 # Actual M4×8 nominal screws, original flat head bearing at local z2.45.
 # Screw heads seat in retained cover geometry; long coaxial access from
 # exterior is checked as a continuous cylinder and classified by exit face.
 ss=[]
 for x,y in screw_axes:
  q=circle(3.5,x,y,-1.55,4,(0,0,1)).fuse(circle(2,x,y,2.45,8,(0,0,1))).clean();q=rot(q);ss.append(q)
  driver=rot(circle(3.6,x,y,2.45-.0001,200));op=rot(V(x,y,-2)) if False else rot(circle(.1,x,y,-2,.1)).Center()
  ztop=y*s-2*c+tz
  desk_dist=ztop/c
  rear_dist=(bb.ymax-y)*c/s if s else 1e9
  exit_role='desk underside' if desk_dist<rear_dist else 'discreet rear service opening'
  axis_access=min(desk_dist,rear_dist)
  data={'source_xy_mm':[x,y],'original_head_seat_local_z':2.45,'screw_length_mm':8.,'head_overlap_wedge_mm3':overlap(wedge,q),'case_screw_overlap_mm3':[overlap(a,q)for a in bodyp],'continuous_coaxial_driver_3p6radius_mm3':overlap(wedge,driver),'exit':exit_role,'axis_distance_from_source_cover_underside_to_exterior_mm':axis_access}
  rep['M4'].append(data);print(model,'M4',data,flush=True)
  assert max(data['head_overlap_wedge_mm3'],data['continuous_coaxial_driver_3p6radius_mm3'],*data['case_screw_overlap_mm3'])<1e-5
 # Actual source door pose validation, with original cover/body immutability.
 rep['door_motion']=[]
 if compact:
  # Wedge cover removed along same source-normal direction with actual
  # door still attached to lower body; verify all sampled wedge poses.
  for z in [0,-.5,-1,-2,-4,-8,-15,-30,-70]:
   p=rot(wlocal.translate((0,0,z)));r={'local_cover_removal_z_mm':z,'door_overlap_mm3':overlap(p,doorp),'body_overlap_mm3':sum(overlap(p,b)for b in bodyp)};rep['door_motion'].append(r);print(model,'cover service',r,flush=True)
 else:
  # Actual source door moves through native service viewport after release.
  for i,p in enumerate(poses):
   pp=rot(p);r={'source_pose_index':i,'wedge_overlap_mm3':overlap(wedge,pp),'case_overlap_mm3':sum(overlap(pp,b)for b in bodyp)};rep['door_motion'].append(r);print(model,'door service',r,flush=True)
 rep['door_motion_sample_pass']=all(max(v for k,v in r.items()if k.endswith('mm3'))<1e-5 for r in rep['door_motion'])
 # Native conservative exterior port and power envelopes. Actual Macro15
 # source hardware placement; compact source build has no committed power/
 # reset integration, report proposed port bounds separately, do not claim.
 if compact:
  guards={'USB-proposed-mouth':box(-39.6,-62,-.8,13.2,20,8.0),'future-right-power-guard':box(46,-8.2,.9,6.0,16.4,10.2)}
 else:
  guards={'USB-source-envelope':box(-42.6,-109,-1,13.2,18,8.0),'power-source-exterior-travel-envelope':box(21.9,-97,.9,16.2,6,10.2)}
 rep['port_control_guard_overlap_mm3']={k:overlap(wedge,rot(q))for k,q in guards.items()}
 rep['reset_source_extension_coaxial_driver']=[{'source_xy':[x,y],'guard_radius_mm':min(3.0,rad-.2),'wedge_overlap_mm3':overlap(wedge,rot(circle(min(3.0,rad-.2),x,y,-2+.05,200)))}for x,y,rad in reset_axes]
 # Static geometric stability with source solids uniform volume. Actual
 # infill, component mass and friction unmeasured; key press force scenarios.
 masses=[wedge]+bodyp+[doorp];total=sum(q.Volume()for q in masses);com=sum((np.array(q.Center().toTuple())*q.Volume()for q in masses),np.zeros(3))/total
 floor=[f for f in wedge.Faces()if f.BoundingBox().zlen<1e-6 and abs(f.BoundingBox().zmin)<1e-6];floorbox=max(floor,key=lambda q:q.Area()).BoundingBox();lo=np.array([floorbox.xmin,floorbox.ymin]);hi=np.array([floorbox.xmax,floorbox.ymax])
 keyxy=[(x,y)for x in ((-10,9,28) if compact else (-38,-19,0,19,38))for y in ((-19,0,19)if compact else(-8,11,30))]
 ztop=max(q.BoundingBox().zmax for q in bodies)+12.;press=[]
 for x,y in keyxy:
  pos=np.array([x,y*c-ztop*s,y*s+ztop*c+tz]);world_normal_point=pos[:2]+np.array([0,pos[2]*math.tan(math.radians(ANGLE))]);vv=[]
  for mode,p0 in [('vertical',pos[:2]),('switch-normal',world_normal_point)]:
   margin=min(*(p0-lo),*(hi-p0));outside=max(0,-margin);cg_margin=min(*(com[:2]-lo),*(hi-com[:2]));req_force=3*outside/max(cg_margin,1e-9);vv.append({'mode':mode,'desk_force_line_xy_mm':p0.tolist(),'conservative_rectangular_margin_mm':margin,'minimum_device_mass_g_if_3N_press_outside':req_force/9.81*1000})
  press.append({'key_source_xy':(x,y),'assumed_cap_press_height_local_mm':ztop,'cases':vv})
 rep['stability']={'desk_contact_area_mm2':sum(f.Area()for f in floor),'desk_support_outer_bounds_mm':[*lo,*hi],'uniform_solid_source_COM_world_mm':com.tolist(),'uniform_COM_rectangular_margin_mm':min(*(com[:2]-lo),*(hi-com[:2])),'key_press_scenarios':press,'required_friction_mu_for_3N_switch_normal_press_200g':3*s/(.2*9.81+3*c),'required_friction_mu_for_3N_switch_normal_press_400g':3*s/(.4*9.81+3*c),'caution':'source solids uniform mass, actual infill/controller/battery/device mass, friction and impact unmeasured; rectangular bound excludes corner rounding and all source key X far inside; physical press/tip and nonslip sheet recommended'}
 for n,q in [('wedge-replacement-cover',wedge),('door-installed',doorp),*(('body-'+str(i+1),q)for i,q in enumerate(bodyp)),('common-M4-envelope',cq.Compound.makeCompound(ss))]:
  cq.exporters.export(q,str(out/(n+'.step')));q.exportStl(str(out/(n+'.stl')),.025,.1)
 rep['raw']=raw(out/'wedge-replacement-cover.stl');print(model,'raw',rep['raw'],flush=True)
 (out/'audit.json').write_text(json.dumps(rep,indent=2));print(model,'done',rep['door_motion_sample_pass'],flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--model',choices=['macro15','macro9-wireless'],required=True);p.add_argument('--folder',required=True);p.add_argument('--preview',action='store_true');p.add_argument('--angle',type=float,choices=[15,30,45],required=True);p.add_argument('--front',type=float,default=4.5);a=p.parse_args();build(a.model,a.folder,a.preview,a.angle,a.front)
