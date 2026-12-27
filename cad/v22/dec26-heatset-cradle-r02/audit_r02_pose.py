"""Independent native source actual R02 cold pose and remaining orientation proof."""
from pathlib import Path
import sys,json,math
import cadquery as cq
from cadquery import Vector as V
from screen_orientations import load,overlap
def run(src,out):
 p,s,s0,before,plane,seat,to_jig=load(src)
 f=cq.importers.importStep(str(out/'TMK-J01-R02-partial-keyed-cradle.step')).val()
 assert f.isValid() and len(f.Solids())==1
 wiggle=[]
 for ang in range(0,360,45):
  dx=.10*math.cos(math.radians(ang));dy=.10*math.sin(math.radians(ang))
  ov=overlap(s0.translate((dx,dy,0)),f)
  row=dict(dx_mm=dx,dy_mm=dy,same_height_overlap_mm3=ov);wiggle.append(row);print(row,flush=True)
 assert min(r['same_height_overlap_mm3'] for r in wiggle)>0
 yaw=[]
 for a in (-1,-.5,.5,1):
  q=s0.rotate((0,0,3),(0,0,4),a);v=overlap(q,f);yaw.append(dict(yaw_deg=a,at_fixed_corner_overlap_mm3=v));print(yaw[-1],flush=True)
 assert min(r['at_fixed_corner_overlap_mm3'] for r in yaw)>0
 # Only surviving wrong pose X+Y-Z- rotates 180° about authored X.
 # Exact bore outward is -p.n and plane-local direction subtracts local origin.
 orig=V(p.right_x,p.half_y,p.h);v=V(-p.n.x,p.n.y,p.n.z)
 wrong=plane.toLocalCoords(orig+v)-plane.toLocalCoords(orig)
 angle=math.degrees(math.acos(max(-1,min(1,wrong.normalized().z))))
 assert angle>90
 j=dict(scope='Nominal cold native no-rocking constraint at fixed height/corner, not physical printed tolerance. One remaining registered wrong orientation bore points down rather than up.',fixed_height_lateral_0p1mm=wiggle,fixed_corner_yaw=yaw,remaining_wrong_pose='X+Y-Z-',wrong_bore_local=wrong.toTuple(),wrong_bore_angle_from_up_deg=angle)
 (out/'r02-pose-audit.json').write_text(json.dumps(j,indent=2));print(j,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
