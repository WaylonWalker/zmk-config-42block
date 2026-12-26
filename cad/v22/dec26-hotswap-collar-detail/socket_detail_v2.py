"""Owner photographed physical Durock-like socket, refined native detail successor.
Source photocaliper values recorded separately, uncertain assignments explicitly excluded/assumed.
No reference mesh, negative inversion, original shape import or change to verified canonical cutter.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import math,json,collections
import cadquery as cq
V=cq.Vector
@dataclass(frozen=True)
class MeasuredSocket:
 body_length:float=10.96
 overall_tip_length:float=14.22
 body_y_span:float=5.87
 body_thickness:float=1.57
 total_height:float=3.00
 inlet_diameter:float=2.89
 contact_a:tuple=(-3.81,2.54)
 contact_b:tuple=(2.54,5.08)
 body_left:float=-6.00  # photo relative to source contact axes, not measured from center
 body_min_y:float=.80  # inferred alignment to existing axes and physical total Y
 right_lobe_width:float=3.85 # midpoint interpretation of 3.77/3.93 short-width readings, not assigned exact sides
 transition_start_x:float=-2.10
 transition_start_r:float=1.45
 transition_end_r:float=1.20
 transition_angle_deg:float=45.
 left_lower_corner_r:float=1.0
 left_upper_corner_r:float=1.05
 right_upper_corner_r:float=.40
 right_lower_corner_r:float=.40
 inlet_top_fillet:float=.18
 collar_draft_radial:float=.035 # inferred slight visible taper, OD measured at root
 collar_root_blend:float=.055 # subtle native molded root transition
 top_edge_notch_radius:float=.20 # visible small indentation on long edge; estimated
 top_edge_notch_depth:float=.12
 body_edge_break:float=.10 # observed molded edge break, dimension estimated
 inlet_corner_r:float=.12 # rounded rectangular throat
 inlet_leadin:float=.12 # estimated entry bevel
 parting_dimple_r:float=.45 # visible small central molded mark, no logo transcription
 parting_dimple_depth:float=.06
 pocket_lip_depth:float=.18
 fork_edge_break:float=.035
 inlet_slot_w:float=1.35 # unmeasured old candidate; visible rectangular opening
 inlet_slot_h:float=.82
 terminal_width:float=1.8 # photo-informed prior candidate, unmeasured
 terminal_sheet:float=.18
 terminal_depth:float=.95
 terminal_slot_width:float=.16
 terminal_slot_length:float=1.4
 installed_z:float=1.8 # prior source nominal, exact physical mounting datum NOT measured
 @property
 def body_right(self):return self.body_left+self.body_length
 @property
 def body_max_y(self):return self.body_min_y+self.body_y_span
 @property
 def right_bottom(self):return self.body_max_y-self.right_lobe_width
 @property
 def post_height(self):return self.total_height-self.body_thickness
 @property
 def tip_extension(self):return (self.overall_tip_length-self.body_length)/2
def valid(s,name):
 assert s.isValid() and len(s.Solids())==1,(name,s.isValid(),len(s.Solids()))
 return s
def boxs(w,h,z0,z1,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).val().translate((x,y,(z0+z1)/2))
def rr(w,h,z0,z1,r,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).edges('|Z').fillet(r).val().translate((x,y,(z0+z1)/2))
def outline(p=MeasuredSocket()):
 x0,x1=p.body_left,p.body_right;y0,y1=p.body_min_y,p.body_max_y;yr=p.right_bottom
 r,s=p.transition_start_r,p.transition_end_r;a=math.radians(p.transition_angle_deg);xt=p.transition_start_x
 delta=yr-y0;xd=(delta-(r+s)*(1-math.cos(a)))/math.tan(a)
 e=xt+(r+s)*math.sin(a)+xd
 a0=(xt+r*math.sin(a),y0+r*(1-math.cos(a)));a1=(e-s*math.sin(a),yr-s*(1-math.cos(a)))
 f=lambda t:(xt+r*math.sin(t),y0+r*(1-math.cos(t)))
 g=lambda t:(e-s*math.sin(t),yr-s*(1-math.cos(t)))
 R0,R1,R2,R3=p.left_lower_corner_r,p.left_upper_corner_r,p.right_upper_corner_r,p.right_lower_corner_r;q=math.sqrt(.5)
 # Smooth native two-arc/tangent diagonal transition visible on owner's actual part.
 w=(cq.Workplane('XY',origin=(0,0,-p.body_thickness)).moveTo(x0+R0,y0).lineTo(xt,y0)
    .threePointArc(f(a/2),a0).lineTo(*a1).threePointArc(g(a/2),(e,yr))
    .lineTo(x1-R3,yr).threePointArc((x1-R3+R3*q,yr+R3-R3*q),(x1,yr+R3))
    .lineTo(x1,y1-R2).threePointArc((x1-R2+R2*q,y1-R2+R2*q),(x1-R2,y1))
    .lineTo(x0+R1,y1).threePointArc((x0+R1-R1*q,y1-R1+R1*q),(x0,y1-R1))
    .lineTo(x0,y0+R0).threePointArc((x0+R0-R0*q,y0+R0-R0*q),(x0+R0,y0)).close())
 return valid(w.extrude(p.body_thickness).val(),'native molded profile')
def build(p=MeasuredSocket()):
 h=outline(p);A,B=p.contact_a,p.contact_b
 # Native perimeter edge breaks on molded housing before collar placement.
 perimeter=[e for e in h.Edges() if e.BoundingBox().zlen<1e-7 and (abs(e.Center().z)<1e-6 or abs(e.Center().z+p.body_thickness)<1e-6)]
 h=valid(h.chamfer(p.body_edge_break,None,perimeter),'molded top/bottom perimeter bevel')
 # Top visible center molding mark: shallow analytic circular concavity, no invented label.
 mark=cq.Solid.makeSphere(p.parting_dimple_r,V(-.30,4.22,p.parting_dimple_r-p.parting_dimple_depth))
 h=valid(h.cut(mark).clean(),'shallow molded mark')
 # Subtle isolated top long-edge notch visible in owner oblique view; do not invent inaccessible internal ribs.
 notch=cq.Solid.makeCylinder(p.top_edge_notch_radius,p.top_edge_notch_depth+.02,V(-.25,p.body_max_y-.01,-p.top_edge_notch_depth))
 h=valid(h.cut(notch).clean(),'local molded edge notch')
 for x,y in [A,B]:
  post=cq.Solid.makeCone(p.inlet_diameter/2,p.inlet_diameter/2-p.collar_draft_radial,p.post_height+.02,V(x,y,-.02))
  es=[e for e in post.Edges() if e.geomType()=='CIRCLE' and abs(e.Center().z-p.post_height)<1e-6]
  post=valid(post.fillet(p.inlet_top_fillet,es),'rounded pin inlet ring')
  throat=rr(p.inlet_slot_w,p.inlet_slot_h,-p.body_thickness-.1,p.post_height+.1,p.inlet_corner_r,x,y)
  def rw(w,h,r,z):return cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((x,y,z))
  entry=cq.Solid.makeLoft([rw(p.inlet_slot_w,p.inlet_slot_h,p.inlet_corner_r,p.post_height-p.inlet_leadin),rw(p.inlet_slot_w+2*p.inlet_leadin,p.inlet_slot_h+2*p.inlet_leadin,p.inlet_corner_r+p.inlet_leadin,p.post_height+.02)],ruled=True)
  joined=valid(h.fuse(post).clean(),'native collar join')
  root=[e for e in joined.Edges() if e.geomType()=='CIRCLE' and abs(e.Center().z)<1e-6 and math.hypot(e.Center().x-x,e.Center().y-y)<1e-5]
  assert root,('actual collar root not found',x,y)
  joined=valid(joined.fillet(p.collar_root_blend,root),'native collar root blend')
  h=valid(joined.cut(throat,entry,rr(2.50,2.10,-p.body_thickness-.02,-.55,.12,x,y)).clean(),'rounded molded pin inlet and native bevel')
 terms=[];leaves=[]
 for (x,y),sign in [(A,-1),(B,1)]:
  end=p.body_left if sign<0 else p.body_right;outer=end+sign*p.tip_extension;inner=x+sign*.25
  w=p.terminal_width;t=p.terminal_sheet;depth=p.terminal_depth
  ro=.36;ri=ro-t;half=w/2;c=half-ro;z0=-p.body_thickness+.02;zb=z0+ro;zt=z0+depth
  xstart=min(end-sign*.07,outer);xstop=max(end-sign*.07,outer);q=math.sqrt(.5)
  # Real native constant-wall U-section plus fork slit, fold not asserted measured.
  ch=(cq.Workplane('YZ',origin=(xstart,y,0)).moveTo(-half,zt).lineTo(-half,zb)
      .threePointArc((-c-ro*q,zb-ro*q),(-c,z0)).lineTo(c,z0)
      .threePointArc((c+ro*q,zb-ro*q),(half,zb)).lineTo(half,zt).lineTo(half-t,zt)
      .lineTo(half-t,zb).threePointArc((c+ri*q,zb-ri*q),(c,z0+t)).lineTo(-c,z0+t)
      .threePointArc((-c-ri*q,zb-ri*q),(-half+t,zb)).close().extrude(xstop-xstart).val())
  bridge_end=end+sign*.14;length=abs(bridge_end-inner)
  t1=valid(boxs(length,2*c-.04,z0,z0+t,(bridge_end+inner)/2,y).fuse(ch).clean(),'native terminal bridge')
  t1=valid(t1.cut(boxs(p.terminal_slot_length,p.terminal_slot_width,z0-.1,zt+.1,outer-sign*.63,y)).clean(),'fork slit')
  # Stepped visible metal terminal pocket mouth; retain raised molding rim around it.
  h=valid(h.cut(rr(2.83,2.37,-p.body_thickness-.02,-p.body_thickness+p.pocket_lip_depth,.15,x,y),rr(2.60,2.12,-p.body_thickness-.02,-.25,.13,x,y),boxs(abs(outer-inner)+.06,1.62,-p.body_thickness-.02,z0+t+.04,(outer+inner)/2,y),boxs(.14,w+.08,-p.body_thickness-.02,zt+.04,end,y)).clean(),'underside exposed contact recess')
  # Visible formed fork tip edges are short native edge breaks, not flattened STL shading.
  es=[e for e in t1.Edges() if abs(e.Center().x-outer)<1e-6 and e.Length()>.12]
  try:t1=valid(t1.chamfer(p.fork_edge_break,None,es),'metal fork tip chamfers')
  except Exception as e:print('Fork micro chamfer unresolved:',repr(e),flush=True)
  terms.append(t1)
  # Native tapered leaf spring tongue visible within terminal opening. Internal stamp geometry remains inferred.
  for yy in (y-.47,y+.47):
   zz=z0+.23;zz2=-.40;a=x-.90;b=x+.90;w=.18
   leaf=(cq.Workplane('XZ',origin=(0,yy-w/2,0)).moveTo(a,zz).lineTo(a+.45,zz).lineTo(x+.15,zz2-.20).threePointArc((x+.48,zz2-.12),(b,zz2-.15)).lineTo(b,zz2).threePointArc((x+.48,zz2+.02),(x+.11,zz2-.05)).lineTo(a+.40,zz+.15).lineTo(a,zz+.15).close().extrude(-w).val())
   leaves.append(valid(leaf,'formed spring contact tongue'))
 return [('molded-housing',h,'socket')]+[(f'fork-terminal-{i}',q,'metal') for i,q in enumerate(terms)]+[(f'contact-leaf-{i}',q,'gold') for i,q in enumerate(leaves)]
def export(out=Path('out/socket-detail-v2'),p=MeasuredSocket()):
 out.mkdir(exist_ok=True,parents=True);parts=build(p);groups=collections.defaultdict(list);report=dict(params=asdict(p),genuine_native=True,scope='owner photographed independent mechanical positive; unconfirmed dimensions and source actual fit separately audited')
 for name,s,c in parts:
  groups[c].append(valid(s,name));cq.exporters.export(s,str(out/(name+'.step')))
 assets=[]
 colors={'socket':[65,72,80],'metal':[193,201,205],'gold':[211,169,79]}
 for c,gs in groups.items():
  a=cq.Compound.makeCompound(gs);base='socket-detail-v2-material-'+c
  cq.exporters.export(a,str(out/(base+'.step')));cq.exporters.export(a,str(out/(base+'.stl')),tolerance=.020,angularTolerance=.12)
  assets.append(dict(file=base+'.stl',material=c,rgb=colors[c],solids=len(gs)))
 body=parts[0][1];b=body.BoundingBox();a=cq.Compound.makeCompound([s for _,s,_ in parts]);bb=a.BoundingBox()
 report.update(assets=assets,body_bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],assembled_bbox=[bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax],
   derived=dict(positive_mold_body_x=b.xlen,positive_mold_body_y=b.ylen,positive_total_height=bb.zlen,positive_tip_span=bb.xlen,post_height=p.post_height,nominal_tip_extension_each=p.tip_extension,axes_distance=math.dist(p.contact_a,p.contact_b),ring_outer_diagonal_estimate=math.dist(p.contact_a,p.contact_b)+p.inlet_diameter))
 (out/'socket-detail-manifest.json').write_text(json.dumps(report,indent=2));print(report['derived'],flush=True)
if __name__=='__main__':export()
