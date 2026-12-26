"""Source Sketch47 / Sweeps18–20 native center regular row return U-paths.
Exact dimension-derived centerline; source FS final R1 fillet not reproduced,
sharp native miter stage, independent original cylinder axes audit. No original
model as operative operand. Optional junction overlap is explicit source-informed
continuation to avoid a seam mouth gap between native source regular row stages,
not a recovered separately authored source feature."""
from dataclasses import dataclass
import math,json
from row_route_native import R,P,Trace,Layout,rotate,sweep,cq,V
@dataclass(frozen=True)
class CenterReturn:
 diameter:float=2.
 z:float=.9
 first_stub:float=10.
 stub_step:float=4.
 first_leg_length:float=45.
 crossbar_spacing:float=4.
 source_miter_mode:str='right'
 # Native source sketch regular left starts -62 vs U -59.2. Existing source
 # original left seam mouth x-60.05 corroborates a centerline continuation.
 # Nominal source path false by default. Explicit overlap tools can later be
 # audited as deliberate source-informed seam continuation.
 junction_overlap:float=.1

def pts(row,p=CenterReturn(),lay=Layout(),rowtrace=Trace(),join=False):
 assert row in [0,1,2]
 a=math.radians(lay.cluster_yaw);c,s=math.cos(a),math.sin(a);x=lay.shoulder_gap/2+rowtrace.trunk_start_from_first;y=row*lay.pitch+rowtrace.behind;z=p.z;stub=p.first_stub-row*p.stub_step;leg_x=x-stub
 first_x=x-p.first_stub;first_y=rowtrace.behind+p.first_leg_length;bar_y=first_x*s+first_y*c+row*p.crossbar_spacing;leg_y=(bar_y-leg_x*s)/c
 end=rotate(x,y,lay.cluster_yaw);start=rotate(leg_x,y,lay.cluster_yaw);cross=(leg_x*c-leg_y*s,bar_y)
 # Build exact joint-to-joint source path right endpoint to its reflected left.
 # Optional deliberate overlap aligns actual native side row source axes.
 right_x=x+(p.junction_overlap if join else 0);left_x=(-lay.shoulder_gap/2+8.-p.junction_overlap)*-1 if join else x
 re=rotate(right_x,y,lay.cluster_yaw);le=rotate(left_x,y,lay.cluster_yaw)
 return [(re[0],re[1],z),(start[0],start[1],z),(cross[0],cross[1],z),(-cross[0],cross[1],z),(-start[0],start[1],z),(-le[0],le[1],z)]
def tool(row,p=CenterReturn(),lay=Layout(),join=False):return sweep(pts(row,p,lay,join=join),p.diameter/2,p.source_miter_mode)
if __name__=='__main__':
 out=R/'out';values=[]
 for row in [0,1,2]:
  nominal=tool(row);overlap=tool(row,join=True);values.append(dict(row=row,points_world=pts(row),explicit_overlap_variant=pts(row,join=True),nominal_valid=nominal.isValid(),nominal_solids=len(nominal.Solids()),nominal_volume_mm3=nominal.Volume(),overlap_valid=overlap.isValid(),overlap_solids=len(overlap.Solids())))
  cq.exporters.export(nominal,str(out/f'center-return-row-{row}-source-miter.step'));cq.exporters.export(overlap,str(out/f'center-return-row-{row}-source-miter-overlap.step'))
 (out/'center-return-source-native-tools.json').write_text(json.dumps(values,indent=2));print(values)
