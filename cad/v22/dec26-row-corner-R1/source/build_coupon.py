from pathlib import Path
import sys,json,math,argparse
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D/'lower_v9'))
from assemble_negative_v9 import build as negative
from serial_ops import cut,fuse,intersect
from raw_audit import audit
V=cq.Vector
a=argparse.ArgumentParser();a.add_argument('--out',type=Path,required=True);args=a.parse_args();out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
# Exact original source-local top row regular-trunk points and two adjacent
# key coordinates, unrotated as an isolated test. Owner's cluster yaw is rigid.
path=[(59.2,52,.9),(97.2,52,.9),(97.2,60,.9),(116.2,60,.9),(116.2,56,.9),(135.2,56,.9),(135.2,42,.9),(173.2,42,.9)]
keys=[(108,46),(127,42)]
def valid(s,n):assert s.isValid() and len(s.Solids())==1,n;return s
def tube(a,b,r):
 a,b=V(*a),V(*b);d=b-a;return cq.Solid.makeCylinder(r,d.Length,a,d.normalized())
def miter(points,r):
 w=cq.Wire.assembleEdges([cq.Edge.makeLine(V(*a),V(*b))for a,b in zip(points,points[1:])])
 return valid(cq.Solid.sweep(cq.Wire.makeCircle(r,V(*points[0]),(V(*points[1])-V(*points[0])).normalized()),[],w,makeSolid=True,isFrenet=False,transitionMode='right'),'source miter')
def export(s,n):
 cq.exporters.export(s,str(out/(n+'.step')));s.exportStl(str(out/(n+'.stl')),.025,.1,relative=False);return audit(out/(n+'.stl'))
n=valid(negative(),'frozen V9a');cq.exporters.export(n,str(out/'V9a.step'))
n=valid(cq.importers.importStep(str(out/'V9a.step')).val(),'same generated native V9a')
s=cq.Solid.makeBox(44,37,10.1,V(96,32,0))
for x,y in keys:s=valid(cut(s,n.translate((x,y,0))),'source V9a key');print('key',x,s.Volume(),flush=True)
miter_tool=miter(path,1.)
b=s
ts=[miter_tool]+[tube((x+6.9,y+6.68,.8),(x+6.9,y+13.68,.8),1.)for x,y in keys]
# Exact source mouth relief: original ring/pinky branch parallel interval.
x1=133.9;x2=135.2;dx=x2-x1;dz=.1;d=math.hypot(dx,dz);h=math.sqrt(1-(d/2)**2);z=(.8+.9)/2-h*dx/d;y0=max(42+6.68,42);y1=min(42+13.68,56)
ts += [cq.Solid.makeBox(dx,y1-y0,z+.1,V(x1,y0,-.1))]
tool=valid(fuse(ts[0],ts[-1],*ts[1:-1]),'exact source combined trunk/branches/mouth');b=valid(cut(b,tool),'native original combined row source cut');print('row stage',b.Volume(),flush=True)
cq.exporters.export(s,str(out/'before-row.step'));cq.exporters.export(b,str(out/'baseline.step'));print('baseline',export(b,'baseline'),flush=True)

from row_corner_feature import relief,RowCorner
b=valid(cq.importers.importStep(str(out/'baseline.step')).val(),'source-native miter baseline')
t=relief(RowCorner());q=valid(cut(b,t),'native source R1-style wall relief')
name='R1-native-loft-ruled';cq.exporters.export(t,str(out/(name+'-tool.step')))
r=export(q,name);assert r['topology_pass'];r.update(native_body_delta_mm3=b.Volume()-q.Volume())
(out/'build-audit.json').write_text(json.dumps(r,indent=2))
for label in ['baseline',name]:
 from support_screen import main
 main(out/(label+'.stl'),out/(label+'-layer-screen.json'),pix=.05,layer=.2)
