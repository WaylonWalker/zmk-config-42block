from direct_scarf import *
from screen_direct import seam_point,trans
from bridge_seam import overlaps,box
from layout_exact import build as keys
import sys,math
sys.path.insert(0,str(Path('../../porta-geometry/wiring-native').resolve()))
from row_route_native import row_tools
def tear40(p,a,l,r):
    th=math.asin(math.sin(math.atan(.84))/p.up.z);q=r*math.cos(th);v=r*math.sin(th);k=math.tan(th)
    pt=lambda x,z:a+V(0,x,0)+p.up*z
    A,B,M,C=pt(q,v),pt(-q,v),pt(0,-r),pt(0,v+q/k)
    w=cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(A,M,B),cq.Edge.makeLine(B,C),cq.Edge.makeLine(C,A)])
    return cq.Solid.extrudeLinear(w,[],p.n*l)
def tunnel_cut(p):
    L=(p.seat.z+5)/p.n.z
    h=tear40(p,p.seat-p.n*L,L,p.access_r)
    sh=tear40(p,p.seat-.05*p.n,p.grip+.15,p.shaft_r)
    pi=tear40(p,p.insert_face-.05*p.n,p.pilot_length+.05,p.pilot_r)
    return h,sh,pi
def main():
    stock=cq.importers.importStep('../../porta-geometry/deliver/native-outer-stock.step').val()
    neg=cq.importers.importStep('../../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
    kt=[(i+1,neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
    wg=[]
    for row in [2,1,0]:
        t,b=row_tools(row,radius=1.8);wg.append((row,'trunk',t));wg.extend((row,i,s) for i,c,s in b)
    candidates=[(72.5,16.5,25,0),(72.5,17,25,0),(72.5,17,20,0),(72.5,16,20,0),(72.5,15,25,0),(72.5,16.5,30,0)]
    rows=[]
    for y,z,alpha,yaw in candidates:
      x,y,a=seam_point(y);a+=yaw
      p=Joint(slope=math.tan(math.radians(alpha)),z_cross=z,shaft_r=2.5,access_r=4.05)
      h,sh,pi=[trans(q,x,y,a) for q in tunnel_cut(p)]
      t=h.fuse(sh,pi).clean().intersect(box(-200,200,-110,85,0,30))
      g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a);bg=trans(cyl(p,p.seat,p.head_r+.6,.8),x,y,a)
      km=[(i,v) for i,k in kt if (v:=overlaps(t,k))>1e-5];gm=[(i,v) for i,k in kt if (v:=overlaps(g,k)+overlaps(bg,k))>1e-5]
      ww=[(r,i,v) for r,i,k in wg if (v:=overlaps(t,k))>1e-5];wg2=[(r,i,v) for r,i,k in wg if (v:=overlaps(g,k)+overlaps(bg,k))>1e-5]
      missing=t.cut(stock).Volume();guard_missing=g.cut(stock).Volume()+bg.cut(stock).Volume()
      rr=dict(x=x,y=y,z=z,alpha=alpha,yaw=a,key=km,key_guard=gm,wire=ww,wire_guard=wg2,stock_openings_outside=missing,guard_missing=guard_missing)
      print(json.dumps(rr),flush=True);rows.append(rr);Path('underside-exact-screen.json').write_text(json.dumps(rows,indent=2))
      if not km and not gm and not ww and not wg2 and max(missing,guard_missing)<1e-5:print('CLEAR NATIVE KEEP OUT',rr,flush=True);return
if __name__=='__main__':main()
