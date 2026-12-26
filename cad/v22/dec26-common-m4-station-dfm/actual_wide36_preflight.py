"""Read-only native wide36 represented 2mm broad plate actual source preflight.
Only proposed +.2mm straight pilot extension checked, no full-case adoption.
"""
from station import *
import sys
def load(p):return valid(cq.importers.importStep(str(p)).val())
def vol(q):return q.Volume() if q.Solids() else 0.
def ov_fast(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,c+'max')<getattr(B,c+'min')-1e-8 or getattr(B,c+'max')<getattr(A,c+'min')-1e-8 for c in 'xyz'):return 0.
 return ov(a,b)
# Exact authored broad socket parameters from current source, not operative
# donor geometry. Local 2mm plate shape remains untouched.
SLOPE=.84;R=5.75;RT=4.05;T=5.7;FACE=T+(RT-2.8)/SLOPE;SEAT=FACE-4;SCREW_TIP=SEAT+8
def broad_socket(extra):
 end=SCREW_TIP+extra;top=end+(2.8-.05)/SLOPE
 return rev([(0,-.2),(R+.70,-.2),(R+.70,0),(R,.70),(R,3.8),(RT,5.5),(RT,T),(2.8,FACE),(2.8,end),(.05,top),(0,top)])
def main():
 root=Path(sys.argv[1]);prep=root/'proof/prepare';proof=root/'plate-proof';sys.path.insert(0,str((root/'source').resolve()))
 from family import build_layout
 from family_proof import placed
 keys=build_layout('wide36');mx=load(prep/'lower-native-full.step')
 stos={h:load(prep/(h+'-stock.step'))for h in ['left','right','center']};plates=[load(proof/('plate-'+str(i)+'-world.step')) for i in (0,1)]
 old=broad_socket(1.2);new=broad_socket(1.4);actual=load(proof/'receiving-socket-tool.step');d0=vol(old.cut(actual));d1=vol(actual.cut(old));print('actual native old tool equivalence',d0,d1,flush=True);assert max(d0,d1)<1e-5
 delta=new.cut(old).clean();rg=cyl(3.95,FACE,FACE+4).cut(cyl(3.15,FACE,FACE+4)).clean();roof_z=SCREW_TIP+1.4+(2.8-.05)/SLOPE;roof=cyl(3.6,SCREW_TIP+1.4,roof_z+.8).cut(new).clean()
 src=Screw();maxs=screw_positive(replace(src,head_d=7.22),False).translate((0,0,SEAT));env=cyl(3.61,SEAT-4,SEAT).fuse(cyl(2,SEAT,SEAT+8)).clean();drv=cyl(3.464101615/2,-12,SEAT-4+.15);br=3.61-src.head_seat_chamfer;be=cyl(br,SEAT,SEAT+.05).cut(cyl(2.25,SEAT,SEAT+.05)).clean()
 targets=[(s*x,y) for s in(-1,1)for x,y in [(165,-93),(162.891461131602,67)]]+[(0,-4)]
 mxb=mx.BoundingBox();kr=math.hypot(max(abs(mxb.xmin),abs(mxb.xmax)),max(abs(mxb.ymin),abs(mxb.ymax)))
 rows=[]
 for x,y in targets:
  H='center'if x==0 else 'left'if x<0 else 'right';i=0 if x<-38.005 else 1;F=lambda q:q.translate((x,y,0));stock=stos[H];hit=[]
  ds=F(delta);g=F(rg);rr=F(roof);ns=F(new)
  for side in ['right','left']:
   for j,c in enumerate(keys):
    # Rotation-invariant exact bounding circle: radius of local bbox corner.
    # If center distance exceeds both bounding cylinders no intersection possible.
    kx=c['x'] if side=='right' else -c['x'];ky=c['y']
    if math.hypot(kx-x,ky-y)>kr+max(R+.70,3.95,3.6)+1e-6:continue
    k=placed(mx,c,side)
    if max(ov_fast(k,ds),ov_fast(k,rr),ov_fast(k,g))>1e-8:hit.append(dict(side=side,key=j+1,delta=ov_fast(k,ds),roof=ov_fast(k,rr),wall=ov_fast(k,g)))
  row=dict(x=x,y=y,hand=H,delta_outside_source_stock=vol(ds.cut(stock)),insert_wall_outside_stock=vol(g.cut(stock)),roof_guard_outside_stock=vol(rr.cut(stock)),key_hits=hit,actual_max_cap_plate_overlap=ov_fast(F(env),plates[i]),actual_native_max_cap_plate_overlap=ov_fast(F(maxs),plates[i]),driver_plate_overlap=ov_fast(F(drv),plates[i]),bearing_max_head_mm2=ov_fast(F(be),plates[i])/.05)
  rows.append(row);print(row,flush=True)
 O=Path('out');(O/'wide36-extension-preflight.json').write_text(json.dumps(dict(old_actual_native_equivalence=[d0,d1],tip_extra=1.4,delta_volume=delta.Volume(),key_bounding_circle_radius=kr,scope='actual generated wide36 2mm plate and source stock+all36 key negative preflight, no full post-routing or actual source joint claim',rows=rows),indent=2))
if __name__=='__main__':main()
