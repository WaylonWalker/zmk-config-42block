from pathlib import Path
import argparse,sys,json,hashlib,itertools,math
import cadquery as cq,numpy as np
V=cq.Vector
EXPECTED='bf7cb5e78a4b3e0651637eb17dda361a1eae8f7e909062008f9d0cba06a42b08'
def load(src):
 sys.path[:0]=[str(src/'source-repo/cad/v22/dec26-determinate-alignment-coupon'),str(src/'source-repo/cad/v22/dec26-common-m4-station-dfm')]
 from determinate import P,box
 from dataclasses import replace
 p=replace(P(),insert_len=6.,insert_od=6.01,tip_extra=1.4);path=src/'proof/TMK-9006-R04-compact.step'
 assert hashlib.sha256(path.read_bytes()).hexdigest()==EXPECTED
 s=cq.importers.importStep(str(path)).val();assert s.isValid() and len(s.Solids())==1
 corner=V(p.right_x,p.half_y,p.h);plane=cq.Plane(corner,p.u,-p.n)
 to_jig=lambda q:plane.toLocalCoords(q).translate((0,0,3))
 loc=lambda q:plane.toLocalCoords(q)+V(0,0,3)
 def octobox(x0,x1,y0,y1,z0,z1,r=2):
  return cq.Workplane('XY').polyline([(x0+r,y0),(x1-r,y0),(x1,y0+r),(x1,y1-r),(x1-r,y1),(x0+r,y1),(x0,y1-r),(x0,y0+r)]).close().extrude(z1-z0).val().translate((0,0,z0))
 base=octobox(-18,18,-24,15,0,3);stock=octobox(-18,18,-13,15,0,10)
 void=to_jig(box(-100,p.right_x,-100,p.half_y,-100,p.h))
 relief=cq.Solid.makeCylinder(.8,8,V(0,0,2.2))
 fixture=base.fuse(stock).clean().cut(void,relief).clean()
 s0=to_jig(s);seat=loc(p.s+p.n*p.grip)
 return p,s,s0,fixture,plane,seat,to_jig
def volume(s):return sum(v.Volume(1e-7) for v in s.Solids())
def overlap(a,b):return volume(a.intersect(b))
def bb(s):
 q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
def poses(p,s,to_jig):
 # 24 proper rectangular-coordinate rotations and extreme-corner registrations.
 # X-min is tongue extreme, not a full plane. Explicitly label geometric trial only.
 bounds=s.BoundingBox();mins=[bounds.xmin,-p.half_y,0];maxs=[p.right_x,p.half_y,p.h];corner=V(p.right_x,p.half_y,p.h)
 for perm in itertools.permutations(range(3)):
  for signs in itertools.product([-1,1],repeat=3):
   M=np.zeros((3,3))
   for i,j in enumerate(perm):M[i,j]=signs[i]
   if round(np.linalg.det(M))!=1:continue
   srcsign=np.sum(M,axis=0);c=[maxs[j] if srcsign[j]>0 else mins[j] for j in range(3)]
   from scipy.spatial.transform import Rotation
   rv=Rotation.from_matrix(M).as_rotvec();a=float(np.linalg.norm(rv));q=s.translate(tuple(-v for v in c))
   if a>1e-10:q=q.rotate((0,0,0),tuple(rv/a),math.degrees(a))
   q=q.translate(corner.toTuple())
   key=''.join('XYZ'[j]+('+' if signs[i]>0 else '-')for i,j in enumerate(perm))
   yield key,to_jig(q),bool(np.array_equal(M,np.eye(3))),c
def main(src,out):
 p,s,s0,f,plane,seat,to_jig=load(src);out.mkdir(exist_ok=True,parents=True)
 rows=[];wrong=[]
 for name,q,correct,c in poses(p,s,to_jig):
  v=overlap(q,f);row=dict(name=name,correct=correct,corner=c,overlap_mm3=v,bbox=bb(q));rows.append(row);print(row,flush=True)
  if name in ('Y-Z+X-','Y+Z-X-','X+Y-Z-'):wrong.append((name,q))
 (out/'targeted-orientations.json').write_text(json.dumps(dict(scope='Native R01 nominal triple-plane registration at 24 proper right-angle cube poses; X-min tongue extreme is not necessarily physically seated. No lateral alternative translations yet.',rows=rows,correct_bbox=bb(s0),bore_seat=seat.toTuple()),indent=2))
 print('CORRECT',bb(s0),'seat',seat,'WRONG COMPATIBLE',[n for n,q in wrong],flush=True)
 # Mesh is ONLY a coarse proposal shortlist; final native guards are exact.
 import vtk
 from vtk.util.numpy_support import numpy_to_vtk, vtk_to_numpy
 def inside_mesh(shape,pts):
  vs,tri=shape.tessellate(.075,.15)
  v=np.array([x.toTuple()for x in vs]); faces=np.array(tri,dtype=np.int64)
  pp=vtk.vtkPoints();pp.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray()
  for a,b,c in faces:
   cells.InsertNextCell(3);cells.InsertCellPoint(int(a));cells.InsertCellPoint(int(b));cells.InsertCellPoint(int(c))
  surf=vtk.vtkPolyData();surf.SetPoints(pp);surf.SetPolys(cells)
  clean=vtk.vtkCleanPolyData();clean.SetInputData(surf);clean.Update()
  pc=vtk.vtkPoints();pc.SetData(numpy_to_vtk(pts,deep=True));cloud=vtk.vtkPolyData();cloud.SetPoints(pc)
  sel=vtk.vtkSelectEnclosedPoints();sel.SetInputData(cloud);sel.SetSurfaceData(clean.GetOutput());sel.SetTolerance(1e-6);sel.Update()
  return vtk_to_numpy(sel.GetOutput().GetPointData().GetArray("SelectedPoints")).astype(bool)
 # Candidate center positions from base footprint. Sample upright cylinders at
 # radius1.2 +.25 clearance. Multiple heights, exact BRep validated later.
 choices=[];pts=[]
 for x in np.arange(-16.5,16.6,.5):
  for y in np.arange(-12.5,14.1,.5):
   if False:continue
   choices.append((x,y));pts.extend((x+dx,y+dy,z) for z in np.arange(1.5,29.5,1.)for dx,dy in [(0,0),(1.20,0),(-1.20,0),(0,1.20),(0,-1.20)])
 pts=np.asarray(pts,float);nz=28
 mask=inside_mesh(s0,pts).reshape(len(choices),nz,5);wm={n:inside_mesh(q,pts).reshape(len(choices),nz,5) for n,q in wrong}
 candidates=[]
 for k,(x,y) in enumerate(choices):
  for h in [6,8,10,12,14,16,18,20,22,24,26,28]:
   if h>22 and math.hypot(x-seat.x,y-seat.y)<9:continue
   hi=int(h-1); ifree=not np.any(mask[k,:hi+1])
   if not ifree: continue
   covered=[name for name,m in wm.items() if np.count_nonzero(m[k,:hi+1,0])>=2]
   if covered:candidates.append(dict(x=x,y=y,h=h,covers=covered))
 candidates.sort(key=lambda r:(-len(r['covers']),r['h']))
 (out/'targeted-tower-shortlist.json').write_text(json.dumps(candidates,indent=2));print('SHORTLIST',candidates[:12],flush=True)
if __name__=='__main__':
 main(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
