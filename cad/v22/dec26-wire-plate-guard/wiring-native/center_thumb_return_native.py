"""Exact dimensional source shared thumb row return, FS Sketch47 fourth path
Txax1Jnw3riK (63mm) / bh30hnPabKNR, Sweep23 Transform56 z+.8. Original analytic
faces64/66/68 independent QC. Source R1 body-edge blend Fillet13 unresolved,
sharp native miter interim. No original geometry consumed. Logical row P1.06.
"""
import math,json
from dataclasses import dataclass
import cadquery as cq
from row_route_native import R,P,Layout,Trace,rotate,sweep,fastover,fuse,load
from center_return_native import CenterReturn
from thumb_row_native import tools as thumb_row_tools
@dataclass(frozen=True)
class ThumbReturn:
 diameter:float=2.
 z:float=.8
 leg_length:float=63.
 offset_from_first_regular:float=4.
 transition_mode:str='right'
def pts(p=ThumbReturn(),lay=Layout(),r=CenterReturn(),trace=Trace()):
 a=math.radians(lay.cluster_yaw);c,s=math.cos(a),math.sin(a);first_x=lay.shoulder_gap/2+trace.trunk_start_from_first-r.first_stub;first_y=trace.behind+r.first_leg_length;bar_y=first_x*s+first_y*c-p.offset_from_first_regular;x=first_x-p.offset_from_first_regular;y1=(bar_y-x*s)/c;y0=y1-p.leg_length;start=rotate(x,y0,lay.cluster_yaw);cross=rotate(x,y1,lay.cluster_yaw)
 return [(start[0],start[1],p.z),(cross[0],bar_y,p.z),(-cross[0],bar_y,p.z),(-start[0],start[1],p.z)]
def tool(p=ThumbReturn(),lay=Layout()):return sweep(pts(p,lay),p.diameter/2,p.transition_mode)
if __name__=='__main__':
 out=R/'out';t=tool();assert t.isValid() and len(t.Solids())==1;rows=[];unions=[t]
 for side in ['right','left']:
  r,bs=thumb_row_tools(side=side);u=fuse(r,*[b for _,b in bs]);assert u.isValid() and len(u.Solids())==1;ov=fastover(t,u);rows.append(dict(side=side,thumb_return_to_row_native_overlap_mm3=ov));unions.append(u)
 a=fuse(t,*unions[1:]);assert a.isValid() and len(a.Solids())==1
 q=dict(source='Sketch47 fourth path/Sweep23/Transform56 z+.8; source original analytic faces64/66/68 independent evidence',logical_row_gpio='P1.06',points_world=pts(),outer_row_joins=rows,combined_native_row_union_valid=a.isValid(),combined_native_row_union_solids=len(a.Solids()),source_R1_finish='unresolved native sharp miter interim',electrical_isolation='not verified');(out/'center-thumb-return-source-native-tool.json').write_text(json.dumps(q,indent=2));cq.exporters.export(t,str(out/'center-thumb-return-source-miter.step'));cq.exporters.export(a,str(out/'center-thumb-row-combined-source-miter.step'));print(q,flush=True)
