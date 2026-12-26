from drawin import *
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
dest=Path('out');dest.mkdir(exist_ok=True);rows=[]
for c in [.25,.15]:
 p=P(clearance=c);a0,b0=parts(p);h,sh,pi,g,bg,s,drv,heat=hardware(p)
 guard=[g.cut(b0).Volume(),bg.cut(a0).Volume(),ov(a0,b0)]
 a=a0.cut(h,sh).clean();b=b0.cut(pi).clean();valid(a);valid(b)
 # Open-to-top gauge witness marks identify the seam/step measurement band.
 a=a.cut(box(-2.45,-2.05,-8.9,-7.8,p.h-.32,p.h+.1)).clean()
 b=b.cut(box(2.05,2.45,-8.9,-7.8,p.h-.32,p.h+.1)).clean();valid(a);valid(b)
 fit=[ov(s,a),ov(s,b),ov(drv,a),ov(heat,b),ov(a,b)]
 assert max(guard+fit)<1e-5,(guard,fit)
 r=dict(params=asdict(p),guard=guard,fit=fit,head_lowest_z=p.sz-p.head_h*p.n.z-p.head_r*abs(p.u.z),seam_nominal_mm=p.seam_gap,draw_torque_force_components='equal axial X and Z components at 45deg, not measured torque/strength',extraction=[],offset_cases=[])
 token=f'{round(c*100):02d}'
 for name,q in [('center',a),('side',b)]:
  file=dest/(token+'-'+name+'.stl');q.exportStl(str(file),.015,.08,relative=False);cq.exporters.export(q,str(dest/(token+'-'+name+'.step')))
  r[name+'_raw']=raw(file);print(token,name,r[name+'_raw'],flush=True);assert r[name+'_raw']['pass']
 # Individual unfastened horizontal extraction and longitudinal misalignment.
 for dx in [0,.1,.25,.5,1.,2.,5.,12.]:
  v=ov(a,b.translate((dx,0,0)));r['extraction'].append([dx,rounded(v)]);assert v<1e-5
 for dx,limit in [(0,.35),(.15,.35),(.30,.35),(.50,.25)]:
  for du,dy in [(-limit,-limit),(-limit,limit),(limit,-limit),(limit,limit),(0,0)]:
   # Actual insert offset perpendicular to intended screw axis. As seam opens
   # by dx, screw axis follows insert projected onto the fixed bearing plane;
   # axial engagement is reduced, not falsified by translating head seat.
   off=p.u*(du+dx*p.u.x)+V(0,dy,0)
   _,_,_,_,_,scr,driver,_=hardware(p,off)
   side=b.translate((dx,0,0));actual_insert=cyl(p,p.grip,p.grip+4,p.insert_od/2,p.u*du+V(0,dy,0))
   # pre-drill full positive wall guard around actual shifted insert envelope.
   displaced_guard=cyl(p,p.grip,p.grip+4,p.insert_od/2+.8,p.u*du+V(0,dy,0))
   guard_missing=displaced_guard.cut(b0).Volume()
   vals=[ov(scr,a),ov(scr,side),ov(driver,a),ov(a,side),guard_missing]
   r['offset_cases'].append(dict(open_gap_dx=dx,offset_u=du,offset_y=dy,engagement=4-dx*p.n.x,screw_center=rounded(vals[0]),screw_side=rounded(vals[1]),driver=rounded(vals[2]),mate=rounded(vals[3]),insert_wall_08_missing=rounded(vals[4]),pass_case=max(vals)<1e-5))
 print('offset',token,[(v['open_gap_dx'],v['offset_u'],v['offset_y'],v['pass_case'],v['screw_center'],v['screw_side'],v['insert_wall_08_missing']) for v in r['offset_cases']],flush=True)
 rows.append(r)
(dest/'report.json').write_text(json.dumps(rows,indent=2))
