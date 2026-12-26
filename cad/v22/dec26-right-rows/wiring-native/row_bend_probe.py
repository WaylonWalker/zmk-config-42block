"""Native row elbow alternatives at actual source K2/K1 corner stations.
No mesh repair, no copied surfaces. Sharp miter is exact source path before
source R1 feature; G1 radius-controlled spine is explicit approximation."""
import math,json,sys
import cadquery as cq
from row_route_native import R,P,Trace,Layout,pts,row_tools,world,load,cut,intersect,V
from dataclasses import replace

def smooth_sweep(pnts,r,rb):
 edges=[];points=[V(*q) for q in pnts];curr=points[0]
 for i,o in enumerate(points[1:-1],1):
  a=(o-points[i-1]).normalized();b=(points[i+1]-o).normalized();dot=max(-1,min(1,a.dot(b)));theta=math.acos(dot);d=rb*math.tan(theta/2);assert d<min((o-points[i-1]).Length,(points[i+1]-o).Length)/2
  start=o-a.multiply(d);end=o+b.multiply(d);center=start+b.multiply(rb) if abs(dot)<1e-9 else start+(b-a.multiply(dot)).normalized().multiply(rb)
  mid=center+((start-center)+(end-center)).normalized().multiply(rb)
  edges.append(cq.Edge.makeLine(curr,start));edges.append(cq.Edge.makeThreePointArc(start,mid,end));curr=end
 edges.append(cq.Edge.makeLine(curr,points[-1]));w=cq.Wire.assembleEdges(edges);s=cq.Solid.sweep(cq.Wire.makeCircle(r,points[0],(points[1]-points[0]).normalized()),[],w,makeSolid=True,isFrenet=False,transitionMode='transformed');assert s.isValid() and len(s.Solids())==1;return s

def main():
 out=R/'out';base=load(P/'rim-chamfer-proof/right-rim-chamfer-v1.step');box=world(cq.Solid.makeBox(31,23,2.1,V(109,39,0)));local=intersect(base,box);print('native local base',local.isValid(),len(local.Solids()),local.Volume(),flush=True)
 results=[]
 for mode,rb in [('miter',0),('tangent-spine',1.25),('tangent-spine',1.5)]:
  try:
   if mode=='miter':t=row_tools(2,replace(Trace(),transition_mode='right'))[0]
   else:t=world(smooth_sweep(pts(row=2),1.,rb))
   after=cut(local,t);result=dict(mode=mode,spine_radius=rb,valid=after.isValid(),solids=len(after.Solids()),delta_mm3=local.Volume()-after.Volume());print(result,flush=True)
   name=f'corner-{mode}-{rb}';after.exportStl(str(out/(name+'.stl')),.025,.1);cq.exporters.export(t,str(out/(name+'-trunk.step')));results.append(result)
  except Exception as e:print(mode,rb,repr(e),flush=True);results.append(dict(mode=mode,spine_radius=rb,error=repr(e)))
  (out/'row-elbow-native-local-probes.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
