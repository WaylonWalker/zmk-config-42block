import argparse,sys,math,json,hashlib
from pathlib import Path
from dataclasses import replace
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('side',choices=['side','center']);A.add_argument('--repo',type=Path,required=True);A.add_argument('--helper',type=Path,required=True);A.add_argument('--side-step',type=Path,required=True);A.add_argument('--out',type=Path,required=True);args=A.parse_args()
root=args.repo.resolve()/'cad/v22'
sys.path[:0]=[str(root/'dec26-determinate-alignment-coupon'),str(root/'dec26-common-m4-station-dfm'),str(args.helper.resolve())]
from determinate import P,parts,hardware,box,cyl
from raw_audit import raw
from part_label import projected_screen
def vol(s):return sum(q.Volume(1e-8) for q in s.Solids())
def ov(a,b):return vol(a.intersect(b))
def valid(q):assert q.isValid() and len(q.Solids())==1;return q
# Explicit editable monoline square-stroke glyph geometry. No raster-to-model.
W,H,T=2.8,4.4,.86
def stroke(x0,y0,x1,y1):
 return box(x0,x1,y0,y1,-.50,.10)
segments={'a':(0,H-T,W,H),'b':(W-T,H/2,W,H),'c':(W-T,0,W,H/2),'d':(0,0,W,T),'e':(0,0,T,H/2),'f':(0,H/2,T,H),'g':(0,H/2-T/2,W,H/2+T/2)}
mapnum={'0':'abcdef','2':'abged','4':'fgbc','5':'afgcd','6':'afgecd','9':'abfgcd'}
def diagonal(a,b):
 dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);px,py=-dy/L*T/2,dx/L*T/2
 corners=[(a[0]+px,a[1]+py),(b[0]+px,b[1]+py),(b[0]-px,b[1]-py),(a[0]-px,a[1]-py)]
 w=cq.Wire.makePolygon([V(x,y,-.5)for x,y in corners]+[V(*corners[0],-.5)])
 return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,0,.6))
def glyph(c):
 if c in mapnum:
  ss=[stroke(*segments[i])for i in mapnum[c]]
 elif c=='R':ss=[stroke(*segments[i])for i in 'abfge']+[diagonal((T/2,H/2),(W-T/2,T/2))]
 elif c=='N':ss=[stroke(0,0,T,H),stroke(W-T,0,W,H),diagonal((T/2,H-T/2),(W-T/2,T/2))]
 else:raise ValueError(c)
 q=ss[0].fuse(*ss[1:]).clean();return valid(q)
def line(s):
 gap=.9;length=len(s)*W+(len(s)-1)*gap
 return [glyph(c).translate((i*(W+gap)-length/2,0,0))for i,c in enumerate(s)]
def marks(p,a,b):
 a=a.cut(box(-2.45,-2.05,-8.9,-7.8,p.h-.32,p.h+.1),box(-2.2,-1.8,-9.1,-8.72,18,20),box(-2.45,-2.05,7.8,8.9,-.1,.27)).clean()
 b=b.cut(box(2.05,2.45,-8.9,-7.8,p.h-.32,p.h+.1),box(1.8,2.2,-9.1,-8.72,18,20),box(2.05,2.45,7.8,8.9,-.1,.27)).clean()
 return valid(a),valid(b)
p=replace(P(),insert_len=6.,insert_od=6.01,tip_extra=1.4);a0,b0=parts(p);h,sh,pi,g,bg,s,drv,heater=hardware(p)
a,b=marks(p,valid(a0.cut(h,sh).clean()),valid(b0.cut(pi).clean()))
saved=cq.importers.importStep(str(args.side_step)).val();valid(saved)
assert max(vol(saved.cut(b)),vol(b.cut(saved)))<1e-6
b=saved
# Measured side has no clearance change; label is the only change.
side=args.side=='side'
part=b if side else a;mate=a if side else b
assert side, 'bounded side-only edge trial'; lines=['9006','R05']
# Side two rows face in y: external x0.05..12. 9.7mm row width leaves1.1mm+.
# Center three rows in y: x-22.5..-.05, but keep -5<x locator/top witness intact.
cx=6.025 if side else -13.9
gap=.9;total=len(lines)*H+(len(lines)-1)*gap
allg=[]
for j,t in enumerate(lines):
 for q in line(t):
  q=q.translate((0,total/2-H-j*(H+gap),0))
  allg.append(q.rotate((0,0,0),(0,0,1),90).translate((cx,.25 if side else 0,23.)))
tool=cq.Compound.makeCompound(allg)
screen=projected_screen(tool,[.4,.8]);print('GLYPHS PASS',lines,flush=True)
bb=tool.BoundingBox(); safe=box(bb.xmin-.02,bb.xmax+.02,bb.ymin-.02,bb.ymax+.02,22.49,23.11)
face=[f for f in part.Faces()if f.geomType()=='PLANE' and f.normalAt().z>.99 and abs(f.Center().z-23.)<1e-6][0]
land=box(bb.xmin-1.,bb.xmax+1.,bb.ymin-1.,bb.ymax+1.,22.49,23.1)
assert max(vol(tool.cut(safe)),vol(land.cut(part).intersect(box(bb.xmin-1.,bb.xmax+1.,bb.ymin-1.,bb.ymax+1.,22.49,23.))))<1e-6
expected=vol(tool.intersect(part));ideal=sum(q.Volume() for q in allg)*.5/.6
assert abs(expected-ideal)<1e-5,(expected,ideal)
end=p.s+p.n*(p.grip+p.insert_len+p.tip_extra);roof=cyl(p,p.grip+p.insert_len,p.grip+p.insert_len+p.tip_extra,p.pilot_r+1.6).fuse(cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r+1.6,end,p.n),cq.Wire.makeCircle(.05+1.6,end+V(0,0,4.35+1.6),V(0,0,1))],ruled=True)).clean()
guards={'mate':mate,'driver':drv,'heater':heater,'screw':s,'pilot':pi,'insert_wall':g,'roof_shell':roof,'head_access':h,'shaft':sh,'bearing':bg}
guard={k:ov(tool,v)for k,v in guards.items()};assert max(guard.values())<1e-6,guard
q=valid(part.cut(*allg).clean());removed=part.cut(q);added=q.cut(part)
assert vol(added)<1e-6 and abs(vol(removed)-expected)<1e-6 and vol(removed.cut(safe))<1e-6
assert max(vol(removed.cut(tool)),vol(tool.intersect(part).cut(removed)))<1e-6
# Only genuine source-native nonfunctional rear outer vertical edges.
edges=[e for e in q.Edges() if e.geomType()=='LINE' and abs(e.Length()-23.)<1e-6 and abs(e.BoundingBox().xmin-12.)<1e-6 and e.BoundingBox().xlen<1e-6 and abs(abs(e.Center().y)-9.)<1e-6]
assert len(edges)==2
before=q;q=valid(q.fillet(.8,edges).clean())
# Chamfer outer bed edge plus two rounded corners, not seam or side datums.
bed=[]
for e in q.Edges():
 eb=e.BoundingBox()
 if abs(eb.zmin)<1e-6 and abs(eb.zmax)<1e-6 and eb.xmin>=11.19 and (eb.xmax>=11.99):bed.append(e)
assert len(bed)==3,[(e.Length(),e.geomType())for e in bed]
# Kernel chamfer propagation around curved tangent chain failed; use explicit native
# 45deg plane triangular prism, through entire original outer X bed region.
w=cq.Wire.makePolygon([V(11.65,-10,0),V(12.25,-10,0),V(12.25,-10,.60),V(11.65,-10,0)])
wedge=cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,20,0))
q=valid(q.cut(wedge).clean())
edge_loss=before.cut(q);edge_added=q.cut(before)
edge_safe=box(10.8,12.1,-9.1,-8.0,-.1,23.1).fuse(box(10.8,12.1,8.,9.1,-.1,23.1),box(10.8,12.1,-9.1,9.1,-.1,.45)).clean()
assert vol(edge_added)<1e-7 and vol(edge_loss.cut(edge_safe))<1e-7
edge_guards={k:ov(edge_loss,v) for k,v in guards.items()};assert max(edge_guards.values())<1e-7,edge_guards
assert ov(edge_loss,tool)<1e-7 and ov(edge_loss,land)<1e-7,'engraving/land changed'
# Actual caliper central axial witness faces survive; original exterior dimensions
# remain measurable on broad unmodified land at x12/y0, z1..22.
assert abs(q.BoundingBox().xmax-12.)<1e-6 and abs(q.BoundingBox().ylen-18.)<1e-6 and abs(q.BoundingBox().zlen-23.)<1e-6
report_edges={'radius_mm':.8,'bed_chamfer_mm':.35,'edge_guard_overlap_mm3':edge_guards,'edge_loss_mm3':vol(edge_loss),'outside_safe_mm3':vol(edge_loss.cut(edge_safe)),'preserved_exterior_bbox_mm':[q.BoundingBox().xmax,q.BoundingBox().ylen,q.BoundingBox().zlen],'scope':'outer two vertical corners radius; 45deg outer bed edge only, top rim and functional seam deliberately untouched'}
D=args.out.resolve();D.mkdir(parents=True,exist_ok=True);name='TMK-9006-R05'
stp=D/(name+'-compact.step');stl=D/(name+'-compact.stl');cq.exporters.export(q,str(stp));q.exportStl(str(stl),.015,.08,relative=False);rr=raw(stl);assert rr['pass'],rr
r={'part_number':name,'lines':lines,'glyph_mm':[W,H,T],'text_gap_mm':.9,'engraving_depth_mm':.5,'tag':False,'fit_nominal_mm':.25,'fit_basis':'matched receiver clearance; not pilot size','tool_bounds':[bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax],'guard_overlap_mm3':guard,'removed_mm3':vol(removed),'outside_safe_removed_mm3':vol(removed.cut(safe)),'actual_glyph_screen':screen,'raw':rr,'file_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [stp,stl]},'edge_trial':report_edges,'scope':'calibration candidate, physical readability and fit untested'}
(D/(name+'-audit.json')).write_text(json.dumps(r,indent=2));print('PASS',name,r['tool_bounds'],guard,rr,flush=True)
