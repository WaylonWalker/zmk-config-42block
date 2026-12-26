"""Native two-key A/B threaded-column calibration, not a production keyboard.

Exact committed V9a negative unchanged. A straight independent teardrop
conduit is outside the protected switch/retainer region. Each underside
window connects to the existing native left socket void; actual Durock
terminal solder/contact pose still requires a physical coupon. No imported
geometry, mesh edits or tolerance changes.
"""
from dataclasses import dataclass,asdict,replace
from pathlib import Path
import argparse,math,json,sys,hashlib
import cadquery as cq
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'lower_v9'))
from assemble_negative_v9 import build as negative
from serial_ops import cut,intersect
from raw_audit import audit
V=cq.Vector
@dataclass(frozen=True)
class Coupon:
 width:float=30.
 length:float=53.
 height:float=10.1
 pitch:float=19.
 tunnel_x:float=-11.2
 tunnel_width:float=1.2
 tunnel_floor_z:float=2.35
 entry_extra_radius:float=.45
 entry_length:float=1.6
 window_width:float=2.8
 window_right_x:float=-9.35
 window_peak_clearance:float=.30
 window_offset_y:float=2.54
 row_offset_y:float=14.
 row_center_z:float=.9
 row_radius:float=1.
 branch_x:float=6.9
 branch_start_y:float=6.
 branch_center_z:float=.8
 mouth_width:float=1.6
 mouth_height:float=1.25
 guard_diameter:float=.8
 bare_diameter:float=.511
 protect_x_min:float=-9.20
 @property
 def radius(self):return self.tunnel_width/2
 @property
 def tunnel_z(self):return self.tunnel_floor_z+self.radius
 @property
 def peak_z(self):return self.tunnel_z+math.sqrt(2)*self.radius
 @property
 def key_centers(self):return [-self.pitch/2,self.pitch/2]
 @property
 def ymin(self):return -self.length/2
 @property
 def ymax(self):return self.length/2

def valid(s,label):
 assert s.isValid() and len(s.Solids())==1,label
 return s
def vol(s):return s.Volume() if s.Solids() else 0.
def common(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if A.xmax<B.xmin or A.xmin>B.xmax or A.ymax<B.ymin or A.ymin>B.ymax or A.zmax<B.zmin or A.zmin>B.zmax:return 0.
 return vol(intersect(a,b))
def tube(a,b,r):
 a,b=V(*a),V(*b);v=b-a;return cq.Solid.makeCylinder(r,v.Length,a,v.normalized())
def teardrop_wire(x,y,z,r):
 # Native circular 270 degree lower arc with two exact tangent 45° slopes.
 k=r/math.sqrt(2);a=V(x-k,y,z+k);b=V(x+k,y,z+k);peak=V(x,y,z+math.sqrt(2)*r)
 return cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(a,V(x,y,z-r),b),cq.Edge.makeLine(b,peak),cq.Edge.makeLine(peak,a)])
def straight(p):
 w=teardrop_wire(p.tunnel_x,p.ymin-.25,p.tunnel_z,p.radius);return valid(cq.Solid.extrudeLinear(w,[],V(0,p.length+.5,0)),'straight native teardrop')
def mouth(p,side):
 out=p.ymin-.2 if side=='front' else p.ymax+.2
 inside=p.ymin+p.entry_length if side=='front' else p.ymax-p.entry_length
 a=teardrop_wire(p.tunnel_x,out,p.tunnel_z,p.radius+p.entry_extra_radius)
 b=teardrop_wire(p.tunnel_x,inside,p.tunnel_z,p.radius)
 return valid(cq.Solid.makeLoft([a,b],ruled=True),'native flared entry')
def roof_prism_x(x0,x1,y,z0,w,h):
 half=w/2;rise=h-half;pts=[V(x0,y-half,z0-.1),V(x0,y+half,z0-.1),V(x0,y+half,z0+rise),V(x0,y,z0+h),V(x0,y-half,z0+rise)]
 return valid(cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(x1-x0,0,0)),'native 45 roof prism')
def window(p,key_y):
 # Purpose: open an underside access slot at the native left socket wall,
 # while leaving all x>=protect_x_min material unchanged.
 x0=p.tunnel_x-p.radius-.35;peak=p.peak_z+p.window_peak_clearance
 return roof_prism_x(x0,p.window_right_x,key_y+p.window_offset_y,0,p.window_width,peak)
def row_tools(p):
 tools=[]
 for y in p.key_centers:
  yy=y+p.row_offset_y
  # Same exact source native row trace/branch geometry and lower relief.
  tools += [('row trace',tube((-p.width/2-.2,yy,p.row_center_z),(p.width/2+.2,yy,p.row_center_z),p.row_radius)),
            ('row open mouth',roof_prism_x(-p.width/2-.2,p.width/2+.2,yy,0,p.mouth_width,p.mouth_height)),
            ('row branch',tube((p.branch_x,y+p.branch_start_y,p.branch_center_z),(p.branch_x,yy+.6,p.branch_center_z),p.row_radius)),
            ('branch open mouth',roof_prism_x(y+p.branch_start_y,yy+.6,0,0,p.mouth_width,p.mouth_height).rotate((0,0,0),(0,0,1),90).translate((p.branch_x,0,0)))]
 return tools
def save_native(s,prefix):
 f=prefix.with_suffix('.step');cq.exporters.export(s,str(f));raw=prefix.with_suffix('.stl');s.exportStl(str(raw),.025,.1,relative=False);report=audit(raw)
 if not report['topology_pass']:
  # Direct native tessellation of same delivered valid STEP is allowed only
  # after strict material equivalence; no mesh editing or tolerance changes.
  parsed=valid(cq.importers.importStep(str(f)).val(),'delivered STEP')
  a,b=s.Volume(),parsed.Volume();m0=vol(cut(s,parsed));m1=vol(cut(parsed,s));absolute=abs(a-b);relative=absolute/max(abs(a),1.)
  assert max(m0,m1)<1e-5 and absolute<1e-4 and relative<1e-9
  parsed.exportStl(str(raw),.025,.1,relative=False);report=audit(raw);report['delivered_STEP_equivalence']=dict(missing_mm3=m0,added_mm3=m1,volume_abs_mm3=absolute,volume_rel=relative)
 assert report['topology_pass'],report
 return report

def make_coupon(p,n,out):
 label=f'threaded-{p.tunnel_width:.1f}mm';d=out/label;d.mkdir(exist_ok=False)
 stock=cq.Solid.makeBox(p.width,p.length,p.height,V(-p.width/2,p.ymin,0));base=stock;instances=[];stages=[]
 for y in p.key_centers:
  t=n.translate((0,y,0));instances.append(t);q=valid(cut(base,t),'exact V9a source seat');stages.append(dict(stage='exact native V9a source',key_y=y,removed_mm3=base.Volume()-q.Volume()));base=q
 for name,t in row_tools(p):
  q=valid(cut(base,t),name);stages.append(dict(stage=name,removed_mm3=base.Volume()-q.Volume()));base=q
 # Reference retained source stock before adding only the new threaded route.
 marker=[cq.Solid.makeCylinder(.025,.5,V(-.635,y+3.81,2.2))for y in p.key_centers];expected=math.pi*.025**2*.5
 before=[common(base,t)for t in marker];assert all(abs(v-expected)<1e-10 for v in before)
 protect=cq.Solid.makeBox(p.width/2-p.protect_x_min,p.length,p.height,V(p.protect_x_min,p.ymin,0))
 ts=[('straight enclosed teardrop',straight(p)),('front flared entry',mouth(p,'front')),('rear flared entry',mouth(p,'rear'))]+[(f'local solder access window {i+1}',window(p,y))for i,y in enumerate(p.key_centers)]
 body=base;prot=[]
 for name,t in ts:
  a0=common(t,protect);prot.append(dict(feature=name,protected_source_overlap_mm3=a0));assert a0<1e-8,(name,a0)
  q=valid(cut(body,t),name);stages.append(dict(stage=name,removed_mm3=body.Volume()-q.Volume()));body=q
 after=[common(body,t)for t in marker];assert all(abs(v-expected)<1e-10 for v in after)
 # Continuous whole cable guard inlet -> both windows -> outlet.
 guard=tube((p.tunnel_x,p.ymin-.3,p.tunnel_z),(p.tunnel_x,p.ymax+.3,p.tunnel_z),p.guard_diameter/2)
 nominal=tube((p.tunnel_x,p.ymin-.3,p.tunnel_z),(p.tunnel_x,p.ymax+.3,p.tunnel_z),p.bare_diameter/2)
 guard_overlap=common(body,guard);assert guard_overlap<1e-7
 # At every window, prove access from underside directly to continuous wire,
 # and genuine original native V9a void intersection. Never force a guessed
 # terminal location into retained material.
 windows=[]
 for i,y in enumerate(p.key_centers):
  yy=y+p.window_offset_y;t=window(p,y)
  underside=tube((p.tunnel_x,yy,-.1),(p.tunnel_x,yy,p.tunnel_z+.35),.4)
  access=tube((p.tunnel_x,yy,p.tunnel_z),(p.window_right_x,yy,p.tunnel_z),.4)
  terminal_est=tube((p.window_right_x,yy,.725),(-7.63,yy,.725),p.bare_diameter/2)
  row=dict(key=i+1,y_mm=yy,actual_window_to_native_existing_void_mm3=common(t,instances[i]),underside_to_wire_guard_mm3=common(body,underside),window_to_outer_source_socket_guard_mm3=common(body,access),window_to_continuous_wire_guard_overlap_mm3=common(t,guard),estimated_physical_fork_tap_body_overlap_mm3=common(body,terminal_est),terminal_scope='Native outer socket approach connects existing source void; exact installed Durock terminal/photo pose unresolved. Physical solder tap fit only.')
  assert row['actual_window_to_native_existing_void_mm3']>1e-4 and row['underside_to_wire_guard_mm3']<1e-7 and row['window_to_outer_source_socket_guard_mm3']<1e-7 and row['window_to_continuous_wire_guard_overlap_mm3']>1e-4,row
  windows.append(row)
 rows=[tube((-p.width/2+.2,y+p.row_offset_y,.45),(p.width/2-.2,y+p.row_offset_y,.45),.4)for y in p.key_centers]
 branches=[tube((p.branch_x,y+6,.45),(p.branch_x,y+p.row_offset_y+.15,.45),.4)for y in p.key_centers]
 other=[common(body,g)for g in rows+branches];between=[common(guard,g)for g in rows+branches];assert max(*other,*between)<1e-7
 # Source native top switch seat and retained region geometrically disjoint
 # from all new tools, so no native negative edits are needed. Actual tunnel
 # body floor vs highest row cavity is explicit throughout enclosed span.
 assert p.tunnel_floor_z-(p.row_center_z+p.row_radius)>=.4
 # M4 is not present on this intentionally local calibration coupon.
 rep=dict(scope='Native source-feature local threaded copper calibration; no full keyboard modification, no physical print/thread/solder or Durock pose certification',params=asdict(p),key_pitch_mm=p.pitch,teardrop=dict(center_x=p.tunnel_x,center_z=p.tunnel_z,bottom_z=p.tunnel_floor_z,peak_z=p.peak_z,roof_angle_deg=45,nominal_radial_wire_clearance_mm=p.radius-p.bare_diameter/2,guard_radial_clearance_mm=p.radius-p.guard_diameter/2,row_roof_to_tunnel_floor_mm=p.tunnel_floor_z-(p.row_center_z+p.row_radius)),source_marker_expected_mm3=expected,source_marker_before_mm3=before,source_marker_after_mm3=after,protected_source_checks=prot,actual_full_continuous_guard_interference_mm3=guard_overlap,actual_nominal_Cu_interference_mm3=common(body,nominal),actual_solder_windows=windows,actual_row_branch_guards_mm3=other,actual_column_vs_rows_guards_mm3=between,stages=stages,source_material_removed_by_new_route_mm3=base.Volume()-body.Volume(),raw={})
 rep['raw']['body']=save_native(body,d/label);cq.exporters.export(guard,str(d/'threaded-full-guard.step'));cq.exporters.export(nominal,str(d/'actual-nominal-24ga-wire.step'));nominal.exportStl(str(d/'actual-nominal-24ga-wire.stl'),.015,.08,relative=False)
 (d/'audit.json').write_text(json.dumps(rep,indent=2)+'\n');print(label,json.dumps({k:v for k,v in rep.items()if k not in ('stages','protected_source_checks')},indent=2),flush=True)
 return rep

def main():
 a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);x=a.parse_args();d=x.output.resolve();d.mkdir(parents=True,exist_ok=False);n=valid(negative(),'exact source V9a')
 results=[make_coupon(Coupon(tunnel_width=w),n,d)for w in (1.2,1.5)]
 (d/'summary.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
