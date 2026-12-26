"""Two-key source-native service coupon, not a keyboard section or OEM connector CAD."""
from pathlib import Path
from dataclasses import dataclass,asdict,replace
import sys,math,json
import cadquery as cq
V=cq.Vector
R=Path(__file__).resolve().parent
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def valid(q,n):assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()));return q
def vol(q):return sum(s.Volume() for s in q.Solids())
def common(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(i<j-1e-9 for i,j in ((A.xmax,B.xmin),(B.xmax,A.xmin),(A.ymax,B.ymin),(B.ymax,A.ymin),(A.zmax,B.zmin),(B.zmax,A.zmin))):return 0.
 return vol(a.intersect(b))
def roof_x(x0,x1,y0,y1,zshoulder):
 y=(y0+y1)/2;z=zshoulder+(y1-y0)/2
 s=cq.Wire.makePolygon([V(x0,y0,-.1),V(x0,y1,-.1),V(x0,y1,zshoulder),V(x0,y,z),V(x0,y0,zshoulder)],close=True)
 return valid(cq.Solid.extrudeLinear(s,[],V(x1-x0,0,0)),'45deg underside bay')
def prism_yz(x0,x1,pts):
 return valid(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x0,y,z) for y,z in pts],close=True),[],V(x1-x0,0,0)),'native board guide')
def capsule_segment(p0,p1,r):
 a,b=V(*p0),V(*p1);d=b-a
 return cq.Solid.makeCylinder(r,d.Length,a,d.normalized()).fuse(cq.Solid.makeSphere(r,a),cq.Solid.makeSphere(r,b)).clean()
def filleted_wire(pts,rad):
 """Native tangent arcs, radius exactly parameter before sweep."""
 p=[V(*q) for q in pts];edges=[];last=p[0];actual=[]
 for a,b,c in zip(p,p[1:],p[2:]):
  u=(b-a).normalized();v=(c-b).normalized();dot=max(-1.,min(1.,u.dot(v)));theta=math.acos(dot)
  if theta<1e-6:continue
  d=rad*math.tan(theta/2);assert d<(b-a).Length/2 and d<(c-b).Length/2,(pts,d)
  start=b-u.multiply(d);end=b+v.multiply(d)
  normal=u.cross(v).normalized();ctr=start+normal.cross(u).multiply(rad)
  m=ctr+((start-ctr).normalized()+(end-ctr).normalized()).normalized().multiply(rad)
  if (start-last).Length>1e-8:edges.append(cq.Edge.makeLine(last,start))
  edges.append(cq.Edge.makeThreePointArc(start,m,end));last=end;actual.append(rad)
 if (p[-1]-last).Length>1e-8:edges.append(cq.Edge.makeLine(last,p[-1]))
 return cq.Wire.assembleEdges(edges),actual
def swept(pts,r=.5,bend=1.0):
 path,rs=filleted_wire(pts,bend);normal=(V(*pts[1])-V(*pts[0])).normalized()
 profile=cq.Wire.makeCircle(r,V(*pts[0]),normal)
 return valid(cq.Solid.sweep(profile,[],path,makeSolid=True,isFrenet=False),'native pigtail guard'),path.Length(),rs
@dataclass(frozen=True)
class Service:
 seam_x:float=-30
 lap_y:float=-16.5
 stock_z:float=23
 bay_y0:float=-2
 bay_y1:float=22
 bay_x0:float=-43
 bay_x1:float=-14.9
 bay_shoulder:float=8.
 gh_width:float=18.25
 gh_depth:float=7.15
 gh_height:float=4.35
 board_t:float=1.0
 board_z:float=6.85
 release:float=5.
def run(cad,out):
 # Original V9a and exact two-key previously reviewed threaded column source.
 sys.path.insert(0,str(cad/'dec26-threaded-column-coupon/source'))
 import build_threaded_coupon as T
 sys.path.insert(0,str(cad/'dec26-hardware-family-review/direct-front-local'));sys.path.insert(0,str(cad/'dec26-front-vertical-source'))
 import front_vertical_lap_coupon as L
 out.mkdir(parents=True,exist_ok=False);p=Service();t=T.Coupon(tunnel_width=1.5);n=valid(T.negative(),'exact V9a source')
 base=box(-15,15,-26.5,26.5,0,10.1);instances=[n.translate((0,y,0)) for y in t.key_centers]
 for q in instances:base=valid(T.cut(base,q),'native two-key cut')
 for _,q in T.row_tools(t):base=valid(T.cut(base,q),'prior row')
 for q in [T.straight(t),T.mouth(t,'front'),T.mouth(t,'rear')]+[T.window(t,y) for y in t.key_centers]:base=valid(T.cut(base,q),'prior threaded column')
 markers=[cq.Solid.makeCylinder(.025,.5,V(-.635,y+3.81,2.2)) for y in t.key_centers]
 expected=math.pi*.025**2*.5
 assert all(abs(common(base,m)-expected)<1e-10 for m in markers)
 cq.exporters.export(base,str(out/'two-key-native-checkpoint.step'));print('actual two-key checkpoint',flush=True)
 # Reuse source generic front M4 lap exactly at separate station, translated only.
 lp=L.Lap(x=-4.6089047,side_reach=9.0);center0,side0,_,lap_report=L.build(lp)
 shift=(p.seam_x,p.lap_y,0);center0=center0.translate(shift);side0=side0.translate(shift)
 hw=[s.translate(shift) for s in L.hardware(lp)]
 # Extend disconnected regional seam/mating geometry into actual source two-key sample.
 # Both adjacent slab lengths and heights deliberate coupon dimensions, not original case stock.
 side=valid(side0.fuse(base,box(-29.8,-14.9,-6.5,26.5,0,23),box(-15.1,-14.9,-26.5,-6.5,0,10.1)).clean(),'side stock+key sample')
 center=valid(center0.fuse(box(-45,-30.45,-6.5,26.5,0,23)).clean(),'center coupon stock')
 assert common(side,center)<1e-7
 print('actual source lap+side stock valid',flush=True)
 # GH bay vs two inline bodies: service region y24mm wide; inline 2x15mm
 # proposal cannot occupy this single side-by-side region; no claim elsewhere.
 bay=roof_x(p.bay_x0,p.bay_x1,p.bay_y0,p.bay_y1,p.bay_shoulder)
 # Preserve exact original local key area and all new cut tools outside negative.
 side_before,center_before=side,center
 # Accessible source window and both original row outlets. New paths from three proposed
 # connector pin exit planes. Dummy exact-size body and pin position pitch are reference only.
 # Native wire centers end at existing void, not inferred actual hot-swap terminal.
 wire_pts=[
 [(-33.85,3.125,4.45),(-27,3.125,4.45),(-21,4.5,2.2),(-16,4.5,.45),(-14.9,4.5,.45)],
 [(-33.85,4.375,4.45),(-31.5,4.375,6.1),(-28.8,4.375,6.1),(-25.5,9,6.1),(-25.5,19.5,6.1),(-24.5,22,4.35),(-22.5,23.5,3.2),(-16.8,23.5,.45),(-14.9,23.5,.45)],
 [(-33.85,9.375,4.45),(-28,9.375,4.45),(-23,12.04,4.45),(-16,12.04,t.tunnel_z),(-12.0,12.04,t.tunnel_z)]]
 wires=[]
 for i,pts in enumerate(wire_pts):
  w,length,rs=swept(pts,bend=.8);wires.append((w,length,rs))
 # Flexible leads are inside underside open bay; only end transitions require cutters.
 # Roofed bottom-open access from bay to row1 and source column window.
 # row2 tail crosses outside broad bay at y23.5: narrow support-friendly elongated roof pocket.
 r2=roof_x(-27,-14.75,21.5,25.9,5.4)
 # second open vertical transition between overlapping roof volumes is clear at z4.45
 col=roof_x(-15.2,-11.95,10.7,13.38,3.65)
 tools=[bay,r2,col]
 proof=[]
 for name,tool in zip(('service bay','rear row exit','column window transition'),tools):
  q=[common(tool,x) for x in instances];hg=[common(tool,x) for x in hw]
  assert max(q+hg)<1e-7,(name,q,hg)
  proof.append(dict(name=name,negative=q,fastener_8_guards=hg))
  side=valid(side.cut(tool).clean(),name+' side')
  if common(center,tool)>1e-8:center=valid(center.cut(tool).clean(),name+' center')
 # Physical model represents ONLY measured manufacturer mated outline, not actual connector CAD.
 # Invert board so latch hangs into underside opening. Width across Y, length X.
 # Connector body approx x[-41,-33.85], no inferred latch solids.
 connector=box(-41,-41+p.gh_depth,10-p.gh_width/2,10+p.gh_width/2,p.board_z-p.gh_height,p.board_z)
 # conservative dummy board fits behind header, stops at X=-42.8; replace with actual later.
 board=box(-42.5,-35,-1,21,p.board_z,p.board_z+p.board_t)
 # Printed sloping support rails for board edge; optional keeper remains a design variable.
 rails=[]
 for sign in [-1,1]:
  lo,hi=(-2,-.3) if sign<0 else (22,20.3)
  rail=prism_yz(-42.5,-35,[(lo,4.55),(hi,6.25),(hi,6.6),(lo,6.6)])
  center=valid(center.fuse(rail).clean(),'native board ledge')
  rails.append(rail)
 # Conservative complete mated envelope moves +X from PCB. This overstates plug movement:
 # real header remains stationary, not removed; translating entire envelope is a safe screen.
 withdrawal=[]
 for d in [0,.5,1,2,3,4,5]:
  env=connector.translate((d,0,0));v=[common(env,q) for q in [center,side]]
  assert max(v)<1e-7,(d,v)
  withdrawal.append(dict(dx=d,body_overlap_mm3=v))
 assert max(common(board,q) for q in (center,side))<1e-7
 cq.exporters.export(side,str(out/'side-native-bay-checkpoint.step'));cq.exporters.export(center,str(out/'center-native-bay-checkpoint.step'));print('actual bay static and stroke clear, checkpoint',flush=True)
 # Side and connector can be physically separated after unplugging. Source lap is unchanged
 # by pocket cuts; actual paired body straight outward movement gate.
 sep=[]
 for d in [.1,.5,2,5,10,20]:
  v=common(center,side.translate((d,0,0)));assert v<1e-6,(d,v)
  sep.append(dict(dx=d,body_overlap_mm3=v))
 # Exact nominal cable guard containment, source window/row outlets only. No known terminal contacts.
 wp=[]
 for i,(w,length,rs) in enumerate(wires):
  vv=[common(w,q) for q in (center,side)]
  print('wire',i,vv,flush=True);assert max(vv)<1e-7,(i,vv)
  wp.append(dict(wire=i,length_mm=length,min_bend_radius_mm=min(rs),body_overlap_mm3=vv,guard_od_mm=1.0))
 pair=[common(a[0],b[0]) for i,a in enumerate(wires) for b in wires[i+1:]]
 print('pairwise',pair,flush=True);assert max(pair)<1e-7,pair
 assert all(abs(common(side,m)-expected)<1e-10 for m in markers)
 # Ensure original two-key body protected above x=-9.2 (includes full known native protected seat).
 protected=box(-9.2,15,-26.5,26.5,0,10.1)
 pa=base.intersect(protected);pb=side.intersect(protected)
 assert max(vol(pa.cut(pb)),vol(pb.cut(pa)))<1e-6
 # Actual fastener guard and mating preserved before/after; rails also outside all fasteners.
 assert max(common(q,g) for q in rails for g in hw)<1e-7
 export={}
 for name,q in [('side',side),('center',center),('gh-mated-envelope',connector),('board-envelope',board)]+[(f'pigtail-{i+1}-guard',w[0]) for i,w in enumerate(wires)]:
  cq.exporters.export(q,str(out/(name+'.step')))
  if name in ('side','center'):export[name]=T.save_native(q,out/name)
  else:q.exportStl(str(out/(name+'.stl')),.025,.1,relative=False)
 report=dict(scope='Generic widened local source V9a two-key + actual source lap generic coupon; connector body only approximate conservative rectangular envelope derived from authentic manufacturer reference; no actual case/real connector/terminal fit',service=asdict(p),threaded_source=asdict(t),lap=lap_report,raw=export,marker_before=[common(base,m) for m in markers],marker_after=[common(side,m) for m in markers],tools=proof,wire_guards=wp,wire_pair_overlap=pair,disconnect=withdrawal,separation=sep,comparison=dict(gh_service_span_y_mm=24,inline_two_pocket_span_y_mm=30,inline_exceeds_current_bay=True),support='new tall bay roof 45deg, narrow rear/column transitions 45deg, small board ledges sloped; actual slicer/print not established',physical='board rail end capture, final board keeper, real pin insertion/latch/strain relief and sockets/diode solder pending')
 (out/'audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]).resolve(),R/'out')
