from determinate import *
from datum_audit import audit
import struct,collections,numpy as np
def raw(path):
 data=Path(path).read_bytes();n=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*n
 verts={};edges=collections.Counter();dirs=collections.Counter();parent=[];deg=0;vol=0
 def root(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 def vid(v):
  if v not in verts:verts[v]=len(parent);parent.append(len(parent))
  return verts[v]
 for i in range(n):
  t=struct.unpack_from('<12fH',data,84+50*i);p,q,r=tuple(t[3:6]),tuple(t[6:9]),tuple(t[9:12]);a=np.array(p);b=np.array(q);c=np.array(r)
  if np.linalg.norm(np.cross(b-a,c-a))<1e-9:deg+=1
  vol+=float(a@np.cross(b,c))/6
  ids=[vid(v) for v in (p,q,r)]
  for x,y in zip(ids,ids[1:]+ids[:1]):edges[tuple(sorted((x,y)))]+=1;dirs[x,y]+=1;parent[root(x)]=root(y)
 r=dict(triangles=n,degenerate=deg,boundary=sum(v==1 for v in edges.values()),nonmanifold=sum(v>2 for v in edges.values()),winding=sum(dirs[x,y]!=dirs[y,x] for x,y in edges),components=len({root(i) for i in range(len(parent))}),volume=vol)
 r['pass']=not any(r[k] for k in ['degenerate','boundary','nonmanifold','winding']) and r['components']==1 and vol>0
 return r
def rounded(x):return 0. if abs(x)<1e-7 else x
def marks(p,a,b):
 # Gauge marks cut open to top and front/underside faces; no enclosed roof.
 a=a.cut(box(-2.45,-2.05,-8.9,-7.8,p.h-.32,p.h+.1),box(-2.2,-1.8,-9.1,-8.72,18,20)).clean()
 b=b.cut(box(2.05,2.45,-8.9,-7.8,p.h-.32,p.h+.1),box(1.8,2.2,-9.1,-8.72,18,20)).clean()
 # Underside service witness marks, clear of large angled screw mouth.
 a=a.cut(box(-2.45,-2.05,7.8,8.9,-.1,.27)).clean()
 b=b.cut(box(2.05,2.45,7.8,8.9,-.1,.27)).clean()
 valid(a);valid(b);return a,b
def angular(p,a,b,b0,du,dv,theta,which):
 # Physical tilted insert thread axis, head remains on first contact rim
 # (not full flat bearing), so geometric compatibility only.
 t=math.radians(theta);w=p.u if which=='u' else p.v;n2=p.n*math.cos(t)+w*math.sin(t);off=p.u*du+p.v*dv
 I=p.s+p.n*p.grip+off;line=(I-p.s).dot(p.n)/n2.dot(p.n)
 q=I-n2*line-n2*(p.head_r*math.sin(abs(t))/math.cos(t))
 head=cq.Solid.makeCylinder(p.head_r,p.head_h,q-n2*p.head_h,n2);shaft=cq.Solid.makeCylinder(2,8,q,n2);scr=head.fuse(shaft).clean()
 guard=cq.Solid.makeCylinder(p.insert_od/2+.8,p.insert_len,I,n2)
 return dict(angle=theta,axis=which,offset_u=du,offset_v=dv,center=ov(scr,a),side=ov(scr,b),insert_wall_missing=guard.cut(b0).Volume(),engagement=8-(I-q).Length)
dest=Path('out');dest.mkdir(exist_ok=True);results=[]
for lab,p in [('25',P()),('25-tuning',P(x_tune=.10,z_tune=.10))]:
 a0,b0=parts(p);h,sh,pi,g,bg,s,drv,heat=hardware(p)
 a,b=a0.cut(h,sh).clean(),b0.cut(pi).clean();a,b=marks(p,a,b)
 pose=(p.x_tune,0,p.z_tune);B=b.translate(pose)
 d=V(*pose);off0=d-p.n*d.dot(p.n);_,_,_,_,_,sc,dr,_=hardware(p,off0)
 guard=[g.cut(b0).Volume(),bg.cut(a0).Volume()];fit=[ov(a,B),ov(sc,a),ov(sc,B),ov(dr,a),ov(heat,b)]
 print(lab,'guard',guard,'fit',fit,flush=True);assert max(guard+fit)<1e-5
 r=dict(label=lab,params=asdict(p),guard=guard,fit=fit,datum=audit(p,a,b,pose),offset=[],angular=[],extraction=[],approach=[])
 assert r['datum']['counts']=={'X':2,'Y':1,'Z':3} and r['datum']['all_compressive']
 # unfastened X extraction at actual intended seated Z.
 for dx in [0,.05,.25,.5,1,2,5,12]:
  v=ov(a,b.translate((dx+pose[0],0,pose[2])));r['extraction'].append([dx,v]);assert v<1e-5
 # Two approach paths, Y manually registered before tightening; small positive
 # Y initial offset slides against isolated Y stop, negative Y corrected manually.
 for dx,dy,dz in [(.5,.15,.10),(.3,.15,.08),(.2,.08,.05),(.10,.03,.02),(0,0,0),(.4,-.15,.1),(.3,0,.1),(.15,0,.03)]:
  v=ov(a,b.translate((dx+pose[0],dy,dz+pose[2])));r['approach'].append([dx,dy,dz,v]);print('approach',lab,dx,dy,dz,v,flush=True)
 for dx,limit in [(0,.35),(.3,.35),(.5,.25)]:
  pos=V(dx+pose[0],0,pose[2]);q=b.translate(pos);axial=pos.dot(p.n);baseoff=pos-p.n*axial
  for du,dv in [(-limit,-limit),(-limit,limit),(limit,-limit),(limit,limit),(0,0)]:
   shift=p.u*du+p.v*dv;off=baseoff+shift;_,_,_,_,_,scr,driver,_=hardware(p,off)
   guard2=cyl(p,p.grip,p.grip+4,p.insert_od/2+.8,shift)
   vals=[ov(scr,a),ov(scr,q),ov(driver,a),ov(a,q),guard2.cut(b0).Volume()]
   r['offset'].append(dict(dx=dx,du=du,dv=dv,engagement=4-axial,overlaps=vals,pass_case=max(vals)<1e-5))
 if lab=='25':
  for theta in [-2,2,-3,3]:
   for axis in ['u','v']:r['angular'].append(angular(p,a,b,b0,0,0,theta,axis))
 print('offset',lab,'passes',sum(x['pass_case'] for x in r['offset']),'/',len(r['offset']),flush=True)
 print('angular',lab,r['angular'],flush=True)
 for name,q in [('center',a),('side',b)]:
  if lab=='25-tuning' and name=='side':continue # identical positive geometry
  f=dest/(lab+'-'+name+'.stl');q.exportStl(str(f),.015,.08,relative=False);cq.exporters.export(q,str(dest/(lab+'-'+name+'.step')));r[name+'_raw']=raw(f);print('RAW',lab,name,r[name+'_raw'],flush=True);assert r[name+'_raw']['pass']
 results.append(r)
(dest/'report.json').write_text(json.dumps(results,indent=2))
