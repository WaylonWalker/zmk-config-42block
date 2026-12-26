"""Read-only native/original analytic face intersection comparison.
Caller supplies their own original CAD file; never used in a modeling operand.
Native and owner candidate face collection is bbox-limited, but intersections
are analytic OCP curve/face (not tessellation). Compare identified north and
south groove boundary intersections, report any additional discontinuities.
"""
import argparse, json
from pathlib import Path
import cadquery as cq
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Lin,gp_Pnt,gp_Dir

def section(q,rays):
 out={};fs=[]
 for f in q.Faces():
  bb=f.BoundingBox()
  if bb.xmax>=5 and bb.xmin<=49 and bb.zmin<=10.5 and bb.zmax>=8.5 and bb.ymax>=-40 and bb.ymin<=-25:fs.append((f,bb))
 print('candidate faces',len(fs),flush=True)
 for x,z in rays:
  ys=[]
  for f,bb in fs:
   if not(bb.xmin-1e-6<=x<=bb.xmax+1e-6 and bb.zmin-1e-6<=z<=bb.zmax+1e-6):continue
   i=IntCurvesFace_ShapeIntersector();i.Load(f.wrapped,1e-7);i.Perform(gp_Lin(gp_Pnt(x,-43,z),gp_Dir(0,1,0)),0,21)
   ys += [round(i.Pnt(k).Y(),6) for k in range(1,i.NbPnt()+1)]
  out[(x,z)]=sorted(set(ys))
 return out

def main():
 p=argparse.ArgumentParser();p.add_argument('--owner-step',type=Path,required=True);p.add_argument('--native-tool',type=Path,required=True);p.add_argument('--owner-center-index',type=int,default=5);p.add_argument('--report',type=Path,required=True);a=p.parse_args()
 owner=cq.importers.importStep(str(a.owner_step)).solids().vals()[a.owner_center_index];assert 216<owner.BoundingBox().xlen<219, 'unexpected original owner body selection'
 native=cq.importers.importStep(str(a.native_tool)).val();rays=[(x,z) for z in [8.5,9.3,10.5] for x in [5,10,20,30,40,49]]
 r0=section(owner,rays);r1=section(native,rays);rows=[]
 for x,z in rays:
  o,n=r0[(x,z)],r1[(x,z)];r={'x_mm':x,'z_mm':z,'owner_y_crossings_mm':o,'native_y_crossings_mm':n,'nearest_owner_deltas_mm':[v-min(o,key=lambda u:abs(u-v)) if o and min(abs(u-v)for u in o)<.02 else None for v in n]};rows.append(r);print(r,flush=True)
 a.report.write_text(json.dumps({'scope':'analytic BRep face ray comparison only; no original geometry operative','rows':rows},indent=2))
if __name__=='__main__':main()
