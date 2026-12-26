"""Macro15 user-corrected full-depth horizontal column trunk and independent
side row trunk. Native solid features and named assumptions. No donor CAD.
Actual electrical net assignment/insulation and wire size must be verified.
"""
from horizontal_slack import *
import numpy as np
@dataclass(frozen=True)
class Route:
    depth:float=14.4
    body:float=18
    horizontal_width:float=8
    x0:float=-52
    x1:float=52
    y:float=-30.4
    end_radius:float=5
    col_x_offset:float=-6.9
    col_width:float=2.4
    col_depth:float=1.8
    row_y_offset:float=14
    row_branch_x:float=6.9
    row_trace_radius:float=1
    row_trace_z:float=.9
    row_branch_z:float=.8
    row_side_x:float=-51.3
    row_side_width:float=4.5
    row_side_depth:float=14.4
    row_turn_radius:float=4
    crossing_x_shift:float=.6
    crossing_width:float=3.2
    crossing_depth:float=2.3
    wire_assumed_diameter:float=.8
def trunk(p=Route()):
    t=roof_prism(p.x0,p.x1,p.y,0,p.horizontal_width,p.depth)
    # Native vertical walls + 45° conical widened end closures. Top skin 3.6mm.
    for x in (p.x0,p.x1):
      v=p.depth-p.end_radius+.05
      base=cq.Solid.makeCylinder(p.end_radius,v+.1,V(x,p.y,-.1))
      roof=cq.Solid.makeCone(p.end_radius,.05,p.end_radius-.05,V(x,p.y,v))
      t=valid(fuse(t,base,roof).clean(),'full-depth routing trunk')
    return t
def tube(a,b,r=1):
 aa,bb=V(*a),V(*b);return cq.Solid.makeCylinder(r,(bb-aa).Length,aa,bb-aa)
def path(points,r):
 a=np.array(points,float);e=[];start=a[0];V3=lambda p:V(*map(float,p))
 for i in range(1,len(a)-1):
  u=a[i]-a[i-1];w=a[i+1]-a[i];lu=np.linalg.norm(u);lw=np.linalg.norm(w);u/=lu;w/=lw
  theta=math.acos(np.clip(u@w,-1,1));t=r*math.tan(theta/2);assert t<min(lu,lw)*.76
  x=a[i]-u*t;y=a[i]+w*t;c=x+r*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+r*((x-c)+(y-c))/np.linalg.norm((x-c)+(y-c))
  e.extend([cq.Edge.makeLine(V3(start),V3(x)),cq.Edge.makeThreePointArc(V3(x),V3(mid),V3(y))]);start=y
 e.append(cq.Edge.makeLine(V3(start),V3(a[-1])))
 return cq.Wire.assembleEdges(e)
def side_trunk(p=Route()):
 # The independent row trunk bypasses the *left end* of the column trunk.
 # X=-62 at bypass leaves 3mm nominal clearance to both channel end and
 # full case outer x=-67; 4mm native centerline bend radius.
 pts=[(p.row_side_x,44,0),(p.row_side_x,-21,0),(-62,-21,0),(-62,-40,0),(-49,-40,0),(-49,-45.5,0)]
 w=path(pts,p.row_turn_radius)
 start=V(*pts[0]);half=p.row_side_width/2;rise=p.row_side_depth-half
 profile=cq.Wire.makePolygon([start+V(-half,0,-.1),start+V(half,0,-.1),start+V(half,0,rise),start+V(0,0,p.row_side_depth),start+V(-half,0,rise)],close=True)
 s=cq.Solid.sweep(profile,[],w,makeSolid=True,isFrenet=False)
 return valid(s,'native curved left row bypass')
def col(x,p=Route()):
 # Five individual guide corridors in underside, no inferred electrical
 # pin identity. Actual row/column crossing pocket uses explicit 0.8mm wires.
 return roof_prism(p.y,36,0,0,p.col_width,p.col_depth).rotate((0,0,0),(0,0,1),90).translate((x+p.col_x_offset,0,0))
def row(y,p=Route()):
 yy=y+p.row_y_offset
 return tube((p.row_side_x-.5,yy,p.row_trace_z),(45.5,yy,p.row_trace_z),p.row_trace_radius)
def branch(x,y,p=Route()):
 return tube((x+p.row_branch_x,y+6,p.row_branch_z),(x+p.row_branch_x,y+p.row_y_offset+.6,p.row_branch_z),p.row_trace_radius)
def cross(x,y,p=Route()):
 xx=x+p.col_x_offset+p.crossing_x_shift;yy=y+p.row_y_offset
 return roof_prism(xx-2,xx+2,yy,0,p.crossing_width,p.crossing_depth)
if __name__=='__main__':
 p=Route();out=Path('full-depth-routing');out.mkdir(exist_ok=True)
 # Actual source-generated native V9a checkpoint, not donor reference.
 n=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
 keys=[(x,y) for y in (-8,11,30) for x in (-38,-19,0,19,38)]
 cuts=[n.translate((x,y,0)) for x,y in keys]
 markers=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
 t=trunk(p);side=side_trunk(p);cs=[col(x,p) for x in (-38,-19,0,19,38)]
 rs=[row(y,p) for y in (-8,11,30)];bs=[branch(x,y,p) for x,y in keys];xs=[cross(x,y,p) for x,y in keys[:10]]
 # Keep symmetry/reuse of exact relative local relationships transparent.
 report={'status':'native routing preflight; no full electronics assembly, slicer or wire fit','params':asdict(p),'top_skin_mm':p.body-p.depth,'side_web_mm':67-(abs(p.x0)+p.end_radius),'trunk_volume_mm3':t.Volume(),'trunk_key_overlap':[overlap(t,q) for q in cuts],'trunk_marker_overlap':[overlap(t,q) for q in markers],'col_trunk_overlap':[overlap(t,q) for q in cs],'row_side_overlap':[overlap(side,q) for q in rs],'side_to_col_trunk_overlap':overlap(side,t)}
 # Column guide overlaps expected with its own 3 socket cavities only.
 report['column_socket_overlap']=[[overlap(c,q) for q in cuts] for c in cs]
 report['row_branch_own_overlap']=[overlap(b,q) for b,q in zip(bs,cuts)]
 report['row_branch_marker_overlap']=[overlap(b,q) for b,q in zip(bs,markers)]
 report['column_marker_overlap']=[[overlap(c,q) for q in markers] for c in cs]
 report['crossing_socket_overlap']=[[overlap(c,q) for q in cuts] for c in xs]
 report['crossing_marker_overlap']=[[overlap(c,q) for q in markers] for c in xs]
 report['crossing_row_and_col_overlap']=[[overlap(c,rs[i//5]),overlap(c,cs[i%5])] for i,c in enumerate(xs)]
 print(json.dumps(report,indent=2),flush=True)
 (out/'preflight.json').write_text(json.dumps(report,indent=2))
 for name,a in [('column-trunk',t),('row-side-trunk',side)]:cq.exporters.export(a,str(out/(name+'.step')))
 cq.exporters.export(cq.Compound.makeCompound(cs+rs+bs+xs+[t,side]),str(out/'routing-native-compound.step'))
