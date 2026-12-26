"""Independent software depth raster of actual v4 viewer's vertex/matrix API.
Not a browser screenshot, not GPU verification. CPU tests exact cap IDs,
clip safety and draw-order invariance over 30 representative orbit poses.
"""
import subprocess,json,math,numpy as np,sys,pathlib
APP=pathlib.Path(__file__).resolve().parents[1]
if len(sys.argv)>1:APP=pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0,str(APP))
from layout_exact import build
a=build();right=a['right'] if isinstance(a,dict) else a;left=[{**k,'x':-k['x'],'rotation':-k['rotation']} for k in right]
for k in right+left:k.setdefault('z',0)
six=[{'x':(i%3-1)*19.05,'y':(i//3-.5)*19.05,'z':0,'rotation':0} for i in range(6)]
W,H=600,360
js="""const V=require('./viewer.js'),fs=require('fs');let input=JSON.parse(fs.readFileSync(0,'utf8')),m=V.proxyKeys(input.keys);let cams=input.poses.map(([yaw,pitch])=>Array.from(V.camera(m.bounds,yaw,pitch,1,600/360).matrix));console.log(JSON.stringify({data:Array.from(m.data),ids:Array.from(m.ids),bounds:m.bounds,cams}))"""
poses=[(y,p) for p in [.2,.5,.8,1.2,math.pi/2-.001] for y in [-math.pi,-math.pi/2,-math.pi/4,0,math.pi/4,math.pi/2]]
def raster(t,ids,reverse=False):
 im=np.full((H,W),-1);zb=np.full((H,W),np.inf)
 rng=range(len(t)-1,-1,-1) if reverse else range(len(t))
 for i in rng:
  tri=t[i];oid=ids[i];x0=max(0,int(np.floor(tri[:,0].min())));x1=min(W,int(np.ceil(tri[:,0].max()))+1);y0=max(0,int(np.floor(tri[:,1].min())));y1=min(H,int(np.ceil(tri[:,1].max()))+1)
  if x1<=x0 or y1<=y0:continue
  a,b,c=tri;p0=(b-a)[:2];p1=(c-a)[:2];det=p0[0]*p1[1]-p0[1]*p1[0]
  if abs(det)<1e-9:continue
  X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);dx=X-a[0];dy=Y-a[1];u=(dx*p1[1]-dy*p1[0])/det;v=(p0[0]*dy-p0[1]*dx)/det
  inside=(u>=-1e-9)&(v>=-1e-9)&(u+v<=1+1e-9);dep=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]);zz=zb[y0:y1,x0:x1];hit=inside&(dep<=zz);zz[hit]=dep[hit];im[y0:y1,x0:x1][hit]=oid
 return im
for name,keys in [('right21',right),('both42',left+right),('six',six)]:
 o=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps({'keys':keys,'poses':poses}).encode(),cwd=APP))
 verts=np.array(o['data']).reshape(-1,9);ids=np.array(o['ids']).reshape(-1,3)[:,0];h=np.c_[verts[:,:3],np.ones(len(verts))];difs=[];counts=[]
 assert len(set(ids)-{0})==len(keys)
 print(name,'triangles',len(ids),'unique cap IDs',len(set(ids)-{0}),flush=True)
 for (yaw,pitch),cam in zip(poses,o['cams']):
  q=h@np.array(cam).reshape(4,4);ndc=q[:,:3]/q[:,3,None];assert abs(ndc).max()<1,(name,yaw,pitch,abs(ndc).max())
  q=np.c_[(ndc[:,0]+1)*W/2,(1-ndc[:,1])*H/2,ndc[:,2]].reshape(-1,3,3);f=raster(q,ids);b=raster(q,ids,True)
  mismatch=int(np.sum(f!=b));difs.append(mismatch)
  vis=[i for i in range(1,len(keys)+1) if np.sum(f==i)>5];counts.append((round(yaw,2),round(pitch,2),len(vis),mismatch))
  if (abs(yaw)<1e-6 or abs(yaw-math.pi/2)<1e-6) and abs(pitch-.8)<1e-6:print('old repro',round(yaw,2),pitch,'visible',len(vis),'reverse-order pixel differences',mismatch,'missing IDs',[i for i in range(1,len(keys)+1) if i not in vis],flush=True)
 assert max(difs)==0
 assert min(c[2] for c in counts if c[1]>=.8)==len(keys)
 print('all poses clip-safe; max order diff',max(difs),'visibility pitch>=.8',min(c[2] for c in counts if c[1]>=.8),'/',len(keys),'top min',min(c[2] for c in counts if c[1]>1.5),flush=True)
