"""Provisional physically rounded column wire paths through actual native
stacked thumb cavity. Native tangent spine exactly controlled by bend radius,
guard radius .65 (1mm wire +.15 allowance), column height1.95. Static geometric
fit only; no solder/pad/plate/installation/electrical or actual bend material claim.
"""
import math,json
import cadquery as cq
from row_route_native import R,load,cut,V
from thumb_column_native import pts,ThumbColumn
from thumb_wire_height_guards import WirePacking

def rounded_tube(points,wire_r,bend_r):
 p=[V(*a) for a in points];dirs=[(b-a).normalized() for a,b in zip(p,p[1:])];lens=[(b-a).Length for a,b in zip(p,p[1:])];d=[0.];turns=[]
 for a,b in zip(dirs,dirs[1:]):
  dot=max(-1.,min(1.,a.dot(b)));theta=math.acos(dot);d.append(bend_r*math.tan(theta/2));turns.append((dot,theta))
 d.append(0.)
 if any(x+y>=l-1e-6 for x,y,l in zip(d,d[1:],lens)):raise ValueError('source straight leg too short for adjacent tangent trims')
 cur=p[0];edges=[]
 for i,o in enumerate(p[1:-1],1):
  a,b=dirs[i-1],dirs[i];dot,theta=turns[i-1];start=o-a.multiply(d[i]);end=o+b.multiply(d[i]);norm=(b-a.multiply(dot)).normalized();center=start+norm.multiply(bend_r);mid=center+((start-center)+(end-center)).normalized().multiply(bend_r);edges.append(cq.Edge.makeLine(cur,start));edges.append(cq.Edge.makeThreePointArc(start,mid,end));cur=end
 edges.append(cq.Edge.makeLine(cur,p[-1]));w=cq.Wire.assembleEdges(edges);t=cq.Solid.sweep(cq.Wire.makeCircle(wire_r,p[0],dirs[0]),[],w,makeSolid=True,isFrenet=False,transitionMode='transformed');assert t.isValid() and len(t.Solids())==1
 return t

def main():
 out=R/'out';packing=WirePacking();rows=[]
 for side in ['right','left']:
  cavity=load(out/f'{side}-thumb-all-stacked-miter-tool.step');sign=-1 if side=='left' else 1
  for col in range(3):
   t=pts(col,side,ThumbColumn(diameter=packing.diameter,z=packing.column_center_z));rs=[]
   for radius in [.8,1.,1.5,2.,3.,4.]:
    try:
     guard=rounded_tube(t,packing.diameter/2,radius).rotate((0,0,0),(0,0,1),sign*6);v=cut(guard,cavity).Volume();r=dict(centerline_bend_radius_mm=radius,valid_native=True,guard_outside_source_cavity_mm3=v,pass_static=v<1e-7)
    except Exception as e:r=dict(centerline_bend_radius_mm=radius,valid_native=False,error=str(e),pass_static=False)
    rs.append(r);print(side,col,r,flush=True)
   rows.append(dict(side=side,column=col,results=rs));(out/'thumb-actual-wire-bend-guard-audit.json').write_text(json.dumps(dict(method='native G1 tangent circular bend path, radius .65 guard, exact BRep diff against hand-specific actual source stacked cavity; only provisional envelope, physical install not certified',rows=rows),indent=2))
if __name__=='__main__':main()
