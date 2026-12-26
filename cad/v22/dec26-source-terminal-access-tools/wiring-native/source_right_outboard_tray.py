"""Native source outboard wire bus: FS Plane12/Sketch27 source spline,
Plane13/Sketch28 6×3 profile, Sweep7, Chamfer2 R1 equal offsets, Boolean13.
Source 3 interpolation points and authored endpoint handle-derived parameter
and derivatives, true native interpolated spline (no reference surfaces).
Source access slot Sketch69/Extrude42 R2 stadium/Chamfer8 Boolean25, source
right row terminal extensions Extrude40/41 5.1/6.52mm. No original CAD operand.
"""
from dataclasses import dataclass
from pathlib import Path
import math,json
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Curve
from row_route_native import R,P,V,load,cut,intersect,fuse,fastover,world,layout,marker,rotate
@dataclass(frozen=True)
class Bus:
 outer_wall_x:float=180.
 source_wall_offset:float=5.
 z_axis:float=2.
 world_y0:float=-33.
 world_y_mid:float=1.951060242474767
 world_y1:float=62.
 source_start_handle_dx:float=.51616258909564
 source_end_handle_dx:float=.14336881353607
 source_start_derivative_xy:tuple=(3.5781803911452137,57.4304739443319)
 source_end_derivative_xy:tuple=(-.7582421169586295,69.05703095854115)
 profile_width:float=6.
 profile_height:float=3.
 upper_chamfer:float=1.
 access_center_x:float=175.
 access_center_y:float=37.
 access_length:float=42.
 access_width:float=4.
 access_depth:float=3.5
 access_top_chamfer:float=1.
 source_middle_extension:float=5.1
 source_top_extension:float=6.52
 @property
 def x(self):return self.outer_wall_x-self.source_wall_offset
 @property
 def middle_parameter(self):return 3*self.source_start_handle_dx/self.source_start_derivative_xy[0]

def spine(p=Bus()):
 pts=[V(p.x,y,p.z_axis) for y in (p.world_y0,p.world_y_mid,p.world_y1)];a=V(*p.source_start_derivative_xy,0);b=V(*p.source_end_derivative_xy,0)
 # Exact cubic source interpolation parameter recovered from authored endpoint
 # handle and derivative t=3*handle_dx/derivative_dx; complementary end handle.
 t=p.middle_parameter;assert abs(t+3*p.source_end_handle_dx/(-p.source_end_derivative_xy[0])-1)<1e-10
 e=cq.Edge.makeSpline(pts,tangents=[a,b],parameters=[0,t,1],scale=False);assert e.isValid();curve=BRepAdaptor_Curve(e.wrapped);actual=curve.Value(t);assert math.hypot(actual.X()-p.x,actual.Y()-p.world_y_mid)<1e-7
 return e

def profile(e,p=Bus(),beveled=False):
 start=e.startPoint();t=e.tangentAt(0);n=V(t.y,-t.x,0).normalized();h=p.profile_height/2;w=p.profile_width/2;d=p.upper_chamfer
 # Profile local transverse horizontal coordinate and global Z; exact named
 # source rectangle or equal-offset chamfer equivalent alternative.
 pts=[(-w,-h),(w,-h),(w,h),(-w,h)] if not beveled else [(-w,-h),(w,-h),(w,h-d),(w-d,h),(-w+d,h),(-w,h-d)]
 pp=[start+n.multiply(x)+V(0,0,z) for x,z in pts];return cq.Wire.assembleEdges([cq.Edge.makeLine(a,b) for a,b in zip(pp,pp[1:]+pp[:1])])
def tray(p=Bus(),native_chamfer=True):
 e=spine(p);path=cq.Wire.assembleEdges([e]);a=cq.Solid.sweep(profile(e,p),[],path,makeSolid=True,isFrenet=False,transitionMode='transformed');assert a.isValid() and len(a.Solids())==1
 top=p.z_axis+p.profile_height/2;edges=[x for x in a.Edges() if x.Length()>50 and abs(x.BoundingBox().zmin-top)<1e-5 and abs(x.BoundingBox().zmax-top)<1e-5];assert len(edges)==2,len(edges)
 if native_chamfer:
  try:
   q=a.chamfer(p.upper_chamfer,None,edges);assert q.isValid() and len(q.Solids())==1;return q,dict(method='actual native BRep 1mm Chamfer2 both upper longitudinal source sweep edges',source_edge_count=len(edges))
  except Exception as ex:failure=repr(ex)
 else:failure='explicit profile alternative'
 q=cq.Solid.sweep(profile(e,p,beveled=True),[],path,makeSolid=True,isFrenet=False,transitionMode='transformed');assert q.isValid() and len(q.Solids())==1
 return q,dict(method='native equal-offset 1mm bevel in source profile, equivalent authored section, body-edge operator failed or explicitly chose profile',native_chamfer_failure=failure)

def access(p=Bus()):
 a=cq.Workplane('XY').center(p.access_center_x,p.access_center_y).slot2D(p.access_length,p.access_width,angle=90).extrude(p.access_depth).val();assert a.isValid();top=[e for e in a.Edges() if abs(e.BoundingBox().zmin-p.access_depth)<1e-7 and abs(e.BoundingBox().zmax-p.access_depth)<1e-7]
 try:q=a.chamfer(p.access_top_chamfer,None,top);assert q.isValid() and len(q.Solids())==1;return q,dict(method='native Sketch69 stadium R2 (analytic rounded rectangle) Extrude42 3.5 and Chamfer8 actual upper cap',top_edges=len(top))
 except Exception as ex:raise RuntimeError(('access chamfer failure',str(ex)))

def authored_extensions(p=Bus()):
 # Native exact source terminal face extensions Extrude40/41. Already measured
 # interim final right candidate to x175.489492811491/179.72; use authored
 # nominal full source extensions, overlaps existing source bores deliberately.
 from row_route_native import pts,Trace
 result=[]
 for row,length in [(1,p.source_middle_extension),(2,p.source_top_extension)]:
  x,y,z=pts(row=row)[-1];result.append((row,world(cq.Solid.makeCylinder(1.,length+.1,V(x-.1,y,z),V(1,0,0)))))
 return result

def guard_tools(t):
 marks=[dict(key=i+1,mm3=fastover(t,marker(k,'right'))) for i,k in enumerate(layout())];seat=[]
 for i,k in enumerate(layout()):
  # Protective switch seat center box (14mm nominal opening plus .1 margin)
  # only from actual lower switch seat at z3.35 above; observed original tray
  # not assumed safe for fit unless this true native guard remains disjoint.
  g=cq.Solid.makeBox(14.2,14.2,2.0,V(-7.1,-7.1,3.35)).rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0));seat.append(dict(key=i+1,mm3=fastover(t,g)))
 return dict(marker_guard_overlaps=marks,nominal_switch_seat_boxes_overlaps=seat)

if __name__=='__main__':
 out=R/'out';p=Bus();t,meta=tray(p);a,am=access(p);ext=authored_extensions(p);result=dict(source='Sketch27/28 Sweep7 Chamfer2 Boolean13; Sketch69 Extrude42 Fillet23 Chamfer8 Boolean25; source Extrude40/41 cap extension',middle_parameter=p.middle_parameter,tray=meta,access=am,tray_valid=t.isValid(),tray_volume_mm3=t.Volume(),access_valid=a.isValid(),access_volume_mm3=a.Volume(),authored_extensions=[dict(row=r,volume=x.Volume()) for r,x in ext]);u=fuse(t,a,*[x for _,x in ext]);assert u.isValid() and len(u.Solids())==1;g=guard_tools(u);result.update(combined_valid=True,combined_solids=1,combined_volume_mm3=u.Volume(),**g);result['strict_nominal_box_guard_pass']=max(x['mm3'] for x in g['marker_guard_overlaps'])==0 and max(x['mm3'] for x in g['nominal_switch_seat_boxes_overlaps'])<1e-8;print('source tool guard classification (no case cut)',g,flush=True)
 for name,shape in [('source-right-outboard-tray-tool',t),('source-right-outboard-access-tool',a),('source-right-outboard-bus-combined-tool',u)]:cq.exporters.export(shape,str(out/(name+'.step')));shape.exportStl(str(out/(name+'.stl')),.025,.1)
 (out/'right-outboard-bus-native-tool-proof.json').write_text(json.dumps(result,indent=2));print(result,flush=True)
