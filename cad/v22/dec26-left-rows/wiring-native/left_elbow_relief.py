"""Explicit native source-informed floor corner continuation for left row elbow.
Source R1 MID_CAP edge attempts failed OCC; source original section audit has
zero material in every repeated chord-derived relief region (567 samples/row).
This is a dimensioned floor-only design approximation, NOT exact R1 source
feature, NOT deleting a detached CAD/mesh component. Relieve before row cut.
"""
import math,json
from dataclasses import dataclass,replace
import cadquery as cq
from left_row_route_native import R,P,LeftTrace,Layout,world,V
from row_route_native import load,cut,intersect
@dataclass(frozen=True)
class CornerRelief:
 # Historical physical routing allowance .15mm per side, half applied here as
 # explicitly declared floor-corner clearance. Analytical XY bounds derive
 # only from source tube radius and center height, not fragment coordinates.
 floor_corner_allowance:float=.075

def tool(row,p=CornerRelief(),trace=LeftTrace(),lay=Layout()):
 r=trace.diameter/2;z=trace.trunk_z;h=p.floor_corner_allowance;q0=math.sqrt(r*r-z*z);qhi=math.sqrt(r*r-(z-h)**2);x=-lay.shoulder_gap/2+trace.trunk_start_from_first-2*lay.pitch;y=row*lay.pitch+trace.behind
 s=world(cq.Solid.makeBox(qhi-q0,qhi-q0,h+.1,V(x+q0,y+q0,-.1)),lay);assert s.isValid()
 return s,dict(row=row,source_elbow=[x,y,z],source_bore_radius=r,floor_chord=q0,allowance_chord=qhi,floor_corner_allowance=h,explicit_local_relief_bounds=[[x+q0,y+q0,0],[x+qhi,y+qhi,h]],method='dimensioned source-informed floor continuation before native row subtraction; original void sampled 567 per row; no exact original R1 fillet claim')
def main():
 from left_regular_miter_all import make_tool
 out=R/'out';base=load(P/'rim-chamfer-proof/left-rim-chamfer-v1.step');trunk=make_tool(2)[2][0][1];box=world(cq.Solid.makeBox(2.4,2.4,.7,V(-101.2,50.8,-.1)));b=intersect(base,box);t,meta=tool(2);r=cut(b,t);a=cut(r,trunk);vols=[x.Volume() for x in a.Solids()];rep=dict(relief=meta,local_base_components=len(b.Solids()),after_relief_and_trunk_components=len(vols),local_components_mm3=vols,local_relief_removed_mm3=b.Volume()-r.Volume(),valid=a.isValid());print(rep,flush=True);assert rep['valid'] and len(vols)==3 and min(vols)>.001
 cq.exporters.export(t,str(out/'left-top-elbow-floor-continuation-tool.step'));a.exportStl(str(out/'left-top-elbow-floor-continuation-local.stl'),.025,.1);(out/'left-elbow-floor-continuation-local-proof.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
