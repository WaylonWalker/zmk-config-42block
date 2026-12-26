"""Read-only actual source-native local detached fragment geometry coverage
residual audit; no fragment geometry becomes an operative CAD tool."""
import json,cadquery as cq
from row_route_native import R,load,cut,intersect,V
from left_row_route_native import world
from left_regular_miter_all import make_tool
from left_adjacent_socket_floor_relief import tool as adjacent
out=R/'out';pre=load(out/'left-row-1-source-mouth-last-valid-source-elbow-floor-continuation.step');_,_,parts=make_tool(1);tr=dict(parts)['trunk'];crop=world(cq.Solid.makeBox(2.2,2.4,.35,V(-139,31,-.1)));loc=intersect(pre,crop);d=cut(loc,tr);target=.0013966125031274037;q=min(d.Solids(),key=lambda v:abs(v.Volume()-target));a,m=adjacent(1);res=cut(q,a)
def data(s):
 r=s.rotate((0,0,0),(0,0,1),6);b=r.BoundingBox();return dict(volume_mm3=s.Volume(),center_local=r.Center().toTuple(),bounds_local=[b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
rep=dict(fragment=data(q),uncovered_residuals=[data(s) for s in res.Solids()],candidate_relief=m);(out/'left-adjacent-socket-floor-residual-audit.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
