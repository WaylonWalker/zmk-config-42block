from rear_underside_screen import *
from dataclasses import replace
# Use roof angle 40.03° independent of shallower screw axis.
def profile40(p,r,delta=.4):
    th=math.asin(math.sin(math.atan(.84))/p.up.z);q=r*math.cos(th);v=r*math.sin(th);k=math.tan(th);ap=v+q/k
    u,w=np.meshgrid(np.arange(-r+.10,r,delta),np.arange(-r+.1,ap,delta));mask=(u*u+w*w<=r*r)|((w>=v)&(w<=ap-k*abs(u)))
    return np.column_stack((u[mask],w[mask]))
def tube40(p,origin,L,r):
    uv=profile40(p,r);ts=np.arange(.1,L,.4);n=np.array([p.n.x,p.n.y,p.n.z]);m=np.array([p.up.x,p.up.y,p.up.z])
    return (origin[None,None,:]+ts[:,None,None]*n+uv[None,:,0,None]*[0,1,0]+uv[None,:,1,None]*m).reshape(-1,3)
d=np.load('underside-grid-cache.npz');st=d['stock'];km=d['key'];wm=d['wire'];rows=[]
seams={y:seam_point(y) for y in [69.5,70.5,71.5,72,72.5,73]}
for alpha in [20,25,30,35,40]:
 for z in [9,10,11,12,13,14,15]:
  for y in seams:
   x,_,a=seams[y]
   for head in ['side','center']:
    for tilt in [-20,-10,-5,0,5,10,20]:
      ang=a+tilt+(180 if head=='center' else 0);p=Joint(slope=math.tan(math.radians(alpha)),z_cross=z,shaft_r=2.5,access_r=4.05,peak_x_shift=3.2)
      n=np.array([p.n.x,p.n.y,p.n.z]);seat=np.array([p.seat.x,0,p.seat.z]);ins=np.array([p.insert_face.x,0,p.insert_face.z]);L=(seat[2]+5)/n[2]
      H=tube40(p,seat-n*L,L,p.access_r);S=tube40(p,seat-.05*n,p.grip+.15,p.shaft_r);I=tube40(p,ins-.05*n,p.pilot_length+.05,p.pilot_r)
      guard=cyl_points(p,ins,p.insert_len,p.insert_od/2+p.wall);bearing=cyl_points(p,seat,.8,p.head_r+.6)
      rad=math.radians(ang);R=np.array([[math.cos(rad),-math.sin(rad),0],[math.sin(rad),math.cos(rad),0],[0,0,1]]);tf=lambda P:P@R.T+[x,y,0]
      allp=tf(np.concatenate((H,S,I)));fp=allp[allp[:,2]>=0];gp=tf(guard);bp=tf(bearing);crossp=fp[(fp[:,2]<.4)]
      if not len(crossp):continue
      kn=int(query(km,fp).sum());wn=int(query(wm,fp).sum());kg=int(query(km,gp).sum()+query(km,bp).sum());wg=int(query(wm,gp).sum()+query(wm,bp).sum());so=int((~query(st,fp,False)).sum());go=int((~query(st,gp,False)).sum()+(~query(st,bp,False)).sum())
      score=kn+3*wn+3*(kg+wg+go)+so
      rows.append(dict(x=x,y=y,z=z,head=head,yaw=ang,rel_yaw=tilt,axis_angle=alpha,score=score,tool_samples=kn,wire_samples=wn,guard_key_samples=kg,guard_wire_samples=wg,stock_outside_samples=so,guard_stock_outside_samples=go,mouth_center=list(crossp.mean(0)),mouth_min=list(crossp.min(0)),mouth_max=list(crossp.max(0))))
rows.sort(key=lambda x:x['score']);pd=plate_pd()
for q in rows[:35]:
 lo=np.array(q['mouth_min']);hi=np.array(q['mouth_max']);ps=np.array([[x,y,-1.5] for x in np.linspace(lo[0],hi[0],9) for y in np.linspace(lo[1],hi[1],9)])
 q['plate_approx_coverage_pct']=float(contained(pd,ps).mean()*100);print(json.dumps(q),flush=True)
Path('shallow-underside-grid.json').write_text(json.dumps(rows[:80],indent=2))
