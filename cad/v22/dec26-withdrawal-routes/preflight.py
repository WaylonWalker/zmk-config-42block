from pathlib import Path
import sys,json,hashlib,zipfile,os
import cadquery as cq,numpy as np
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
ROOT=Path(os.environ['PROOF_OUTPUT']).resolve(); ROOT.mkdir(parents=True,exist_ok=True)
CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22'
COLD_OUTPUT=Path(os.environ['COLD_OUTPUT']).resolve()
for _p,_digest in json.loads(Path(__file__).with_name('source-sha256.json').read_text()).items():
 assert __import__('hashlib').sha256((CAD.parent.parent/_p).read_bytes()).hexdigest()==_digest,_p
(ROOT/'power-harness').mkdir(parents=True,exist_ok=True);os.chdir(ROOT)
COLD=CAD/'dec26-macro15-latest-cold-source'
HEAD=CAD/'dec26-nrf-four-strip-sled'
HAR=CAD/'dec26-macro15-removable-sled-power-reset'
REF=CAD/'dec26-nrf-reference13'
HOLDER=CAD/'dec26-hardware-family-review/right-controller-positive'
sys.path[:0]=[str(p)for p in [REF,HEAD,HAR/'source',COLD,HOLDER,COLD/'hardware']]
import nrf_reference_13_position as ref
from socket_sled_native_v2 import Header,Sled,build,core_and_keeper
from m4_shcs import M4,positive,pose
from wire_geometry_helper import native_path,sweep
from narrow_merged import Narrow,Layout,Slack,Battery,mounts,place
from measured_eemb import build as measured_eemb
from nrf_holder import posts,Holder
V=cq.Vector
def bounds(s):
 b=s.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def v(s):return sum(q.Volume()for q in s.Solids())
def common(a,b):
 aa,bb=bounds(a),bounds(b)
 if any(aa[i+1]<bb[i] or bb[i+1]<aa[i] for i in (0,2,4)):return 0.
 return v(a.intersect(b))
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def comp(q):return cq.Compound.makeCompound(list(q))
out=ROOT/'native';out.mkdir(exist_ok=True)
def export(s,n):cq.exporters.export(s,str(out/(n+'.step')))
def ld(p):return cq.importers.importStep(str(p)).val()
source=Path(os.environ['REVIEW_ARCHIVE']).resolve()
expected={'case.step':'d42b2ea3cb738019084ce65d19fc2cf2a60d1ca8bf65331bf3aff73d614426b9','bottom-cover.step':'609a28fd53aef901736e3ee1e03839c380c8d0e3e6fec637ee7a70a45cb4e75b','battery-door.step':'21eeb9580664c21751287ee2939591e129c7edd559bc78f2ef03758a320ce725'}
for k,v0 in expected.items():assert hashlib.sha256((COLD_OUTPUT/k).read_bytes()).hexdigest()==v0, k
assert hashlib.sha256(source.read_bytes()).hexdigest()=='a5b293ea2f72d1ce8100d325d23e252e9853b4914da191350b9a2314e03661b8'
with zipfile.ZipFile(source)as z:
 for n in ('sled-M4-reinforced-case-crop','sled-main-native-direct','sled-keeper-native-direct'):
  (out/(n+'.step')).write_bytes(z.read('out-capture-gap-v2/'+n+'.step'))
fixed={}
board=[]
for n,s,g in ref.build():
 a=ref.holder_pose(s).translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
 board.append(a)
 if g=='pcb':export(a,'pcb')
export(comp(board),'moving-board')
h=Header(mating_face_gap=.75);headers=build(h)
for n,ss in headers.items():export(comp(ss),n)
main,keeper,_=core_and_keeper(h,Sled());export(main,'main');export(keeper,'keeper')
moving=[comp(board)]+headers['male-housing']+headers['male-metal']
boxes=[]
for s in moving:
 a,b,c,d,e,f=bounds(s);boxes.append(box(a-.001,b+.001,c-.001,d+.001,e-10.001,f+.001))
keep=boxes[0].fuse(*boxes[1:]).clean();assert keep.isValid() and len(keep.Solids())==1
export(keep,'withdrawal')
print('keepout',bounds(keep),keep.Volume(),flush=True)
cold=ld(COLD_OUTPUT/'case.step')
print('cold',bounds(cold),cold.Volume(),flush=True)
# Crop at service region, outside actual source key field. Don't touch key features.
region=box(-66,66,-93,-44,-.2,18.5)
crop=cold.intersect(region);print('crop',bounds(crop),v(crop),len(crop.Solids()),flush=True)
export(crop,'cold-service-crop')
# Source pinned serial mount exact same parameters and transforms as source.
axes=[(-47,-48.9),(-25,-48.9)]
oldposts=[q.rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))for q in posts(Holder())]
collars=[cq.Solid.makeCylinder(4.15,4.05,V(x,y,8))for x,y in axes]
pilots=[cq.Solid.makeCylinder(2.8,5,V(x,y,8)).fuse(cq.Solid.makeCone(2.8,.1,2.7,V(x,y,13))).clean()for x,y in axes]
q=crop
for s in oldposts+collars:q=q.fuse(s)
for s in pilots:q=q.cut(s)
assert q.isValid() and len(q.Solids())==1
export(q,'new-service-crop')
oldcrop=ld(out/'sled-M4-reinforced-case-crop.step')
print('archive crop bounds',bounds(oldcrop),'new bounds',bounds(q),flush=True)
clip=box(-59.1,-12.9,-91.1,-43.9,-.1,18.1);aa=oldcrop.intersect(clip);bb=q.intersect(clip);print('actual overlapping crop source vs archive',v(aa),v(bb),v(aa.cut(bb)),v(bb.cut(aa)),flush=True)
p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);sc=Slack()
batt=measured_eemb()
for k in ('pack','clearance'):export(place(batt[k],L.battery_x,L.battery_y+sc.battery_shift_y,-90,0),k)
for k in ('bottom-cover','battery-door'):
 o=ld(COLD_OUTPUT/f'{k}.step');export(o,k)
screws=[pose(positive(M4(),False),(x,Sled().mount_y,Sled().mount_seat),(0,0,1))for x in (-47,-25)];export(comp(screws),'sled-screws')
for n,s in [('keepout',keep),('main',main),('keeper',keeper),('fixed-female',comp(headers['female-housing']+headers['female-metal']))]:
 print(n,bounds(s),flush=True)
