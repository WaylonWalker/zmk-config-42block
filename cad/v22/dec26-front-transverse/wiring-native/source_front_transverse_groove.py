"""Exact authored broad source front transverse groove: source Plane12 z2,
Sketch29 interpolated spline; Plane14 curve point/Sketch30 14×9 profile center
Z6.5 (source offset4.5), Sweep8, Chamfer3 4mm both upper long edges, Fillet9 R1
six long section corner edges, Boolean14 source cut across parts. Native source
points, derivatives and interpolation parameter recovered from authored handles;
no imported original surfaces/solids. Guard before actual case integration.
"""
from dataclasses import dataclass
import math,json
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Curve
from row_route_native import R,P,V,layout,marker,fastover
@dataclass(frozen=True)
class FrontGroove:
 source_start:tuple=(123.79981197571419,-56.55092341142631)
 source_middle:tuple=(-65.59692285547833,-31.698513855668485)
 source_end:tuple=(-173.9807277917862,-7.994472049176693)
 source_start_derivative_xy:tuple=(-215.95981815221704,176.07433616744084)
 source_end_derivative_xy:tuple=(-361.3878934793864,97.53274532211383)
 source_start_handle:tuple=(82.94721141213995,-23.243363762181876)
 source_end_handle:tuple=(-121.8809772231333,-22.055351772165867)
 path_z:float=2.
 profile_width:float=14.
 profile_height:float=9.
 profile_offset_z:float=4.5
 upper_chamfer:float=4.
 source_section_fillet:float=1.
 @property
 def middle_parameter(self):return 3*(self.source_start_handle[0]-self.source_start[0])/self.source_start_derivative_xy[0]

def spine(p=FrontGroove()):
 pts=[V(x,y,p.path_z) for x,y in [p.source_start,p.source_middle,p.source_end]];a=V(*p.source_start_derivative_xy,0);b=V(*p.source_end_derivative_xy,0);t=p.middle_parameter;assert abs(t+3*(p.source_end[0]-p.source_end_handle[0])/p.source_end_derivative_xy[0]-1)<1e-9
 e=cq.Edge.makeSpline(pts,tangents=[a,b],parameters=[0,t,1],scale=False);assert e.isValid();v=BRepAdaptor_Curve(e.wrapped).Value(t);assert math.hypot(v.X()-p.source_middle[0],v.Y()-p.source_middle[1])<1e-7;return e

def profile(e,p=FrontGroove(),finished=False):
 start=e.startPoint()+V(0,0,p.profile_offset_z);t=e.tangentAt(0);n=V(t.y,-t.x,0).normalized();h=p.profile_height/2;w=p.profile_width/2;d=p.upper_chamfer
 pts=[(-w,-h),(w,-h),(w,h),(-w,h)] if not finished else [(-w,-h),(w,-h),(w,h-d),(w-d,h),(-w+d,h),(-w,h-d)]
 if finished:
  # Native exact section-equivalent sketch fillets fallback (no mesh repair).
  face=cq.Sketch().polygon(pts)._faces.Faces()[0]
  for xy in pts:
   v=min(face.Vertices(),key=lambda v:(v.Center()-V(*xy,0)).Length);assert (v.Center()-V(*xy,0)).Length<1e-5;face=face.fillet2D(p.source_section_fillet,[v]);assert face.isValid()
  # Place native 2D plane profile with exact transverse X and vertical Y.
  # Use plane coordinate transform (orthonormal X=n,Y=−Z or +Z depending normal).
  plane=cq.Plane(origin=start,xDir=n,normal=t);w0=face.outerWire()
  # source local sketch Y must be global positive Z; plane handed Y may negative.
  if plane.yDir.z<0:w0=w0.mirror('XZ')
  return w0.moved(plane.location)
 pp=[start+n.multiply(x)+V(0,0,z) for x,z in pts];return cq.Wire.assembleEdges([cq.Edge.makeLine(a,b) for a,b in zip(pp,pp[1:]+pp[:1])])
def tool(p=FrontGroove()):
 e=spine(p);path=cq.Wire.assembleEdges([e]);base=cq.Solid.sweep(profile(e,p),[],path,makeSolid=True,isFrenet=False,transitionMode='transformed');assert base.isValid() and len(base.Solids())==1;top=p.path_z+p.profile_offset_z+p.profile_height/2
 edges=[x for x in base.Edges() if x.Length()>100 and abs(x.BoundingBox().zmin-top)<1e-5 and abs(x.BoundingBox().zmax-top)<1e-5];assert len(edges)==2
 ch=base.chamfer(p.upper_chamfer,None,edges);assert ch.isValid() and len(ch.Solids())==1
 longs=[x for x in ch.Edges() if x.Length()>100];assert len(longs)==6,len(longs)
 try:
  f=ch.fillet(p.source_section_fillet,longs);assert f.isValid() and len(f.Solids())==1;return f,dict(method='native source sweep, genuine BRep Chamfer3 4mm and Fillet9 R1 all six long section edges',chamfer_edges=2,fillet_edges=6)
 except Exception as ex:
  # Source-equivalent native rounded section before sweep if OCC body fillet
  # fails; explicit approximation to original source feature chronology only.
  q=cq.Solid.sweep(profile(e,p,finished=True),[],path,makeSolid=True,isFrenet=False,transitionMode='transformed');assert q.isValid() and len(q.Solids())==1;return q,dict(method='native source spline and source-equivalent rounded chamfer section before sweep; body edge R1 OCC failed, explicit alternative',native_body_fillet_failure=repr(ex))
def guards(t):
 ms=[];seats=[];caps=[]
 for side,sg in [('right',1),('left',-1)]:
  for i,k in enumerate(layout()):
   m=marker(k,side);ms.append(dict(side=side,key=i+1,mm3=fastover(t,m)));x=sg*k['x'];y=k['y'];ang=sg*k['rotation']
   s=cq.Solid.makeBox(14.,14.,4.9,V(-7,-7,3.35)).rotate((0,0,0),(0,0,1),ang).translate((x,y,0));v=fastover(t,s)
   if v>1e-9:seats.append(dict(side=side,key=i+1,mm3=v))
   s=cq.Solid.makeBox(20,20,3,V(-10,-10,10.1)).rotate((0,0,0),(0,0,1),ang).translate((x,y,0));v=fastover(t,s)
   if v>1e-9:caps.append(dict(side=side,key=i+1,mm3=v))
 return dict(marker_overlaps=ms,nominal_14mm_switch_seat_overlaps=seats,source_cap_pocket_overlaps=caps)
if __name__=='__main__':
 out=R/'out';p=FrontGroove();t,m=tool(p);report=dict(source='Sketch29/Sweep8/Sketch30/Chamfer3/Fillet9/Boolean14 actual original authored source',middle_parameter=p.middle_parameter,method=m,valid=t.isValid(),solids=len(t.Solids()),volume_mm3=t.Volume(),**guards(t));cq.exporters.export(t,str(out/'source-front-transverse-groove-tool.step'));t.exportStl(str(out/'source-front-transverse-groove-tool.stl'),.025,.1);(out/'source-front-transverse-groove-native-tool-proof.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
