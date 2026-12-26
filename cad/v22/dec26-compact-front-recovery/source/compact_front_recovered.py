"""Recovered native feature source from the actual pre-reset Compact9 build.
Original closure and capture dimensions preserved exactly. Full cold replay
after executor reset is due; see observed pre-crash report. No donor geometry."""
import argparse,json,math,collections
from pathlib import Path
import cadquery as cq
from raw_mesh_audit_vector import audit
from nrf_reference_13_position import Nano,build as board_build
from round_header_native_v2 import Header,build as header_build
from socket_sled_native_v3_core import Sled,core_and_keeper
from power_holder import holder,grip,grip_in_holder
from power_cutter import power
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def valid(q,n):assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()));return q
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def rr(w,d,r,z,h):
 wire=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z));return cq.Solid.extrudeLinear(wire,[],V(0,0,h))
def poly(pts,y0,y1):return valid(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x,y0,z)for x,z in pts],close=True),[],V(0,y1-y0,0)),'native xz profile')
def mir(pts):return [(-66-x,z)for x,z in pts]
def ov(a,b):
 if not a.Solids()or not b.Solids():return 0.
 x,y=a.BoundingBox(),b.BoundingBox()
 if x.xmax<y.xmin or y.xmax<x.xmin or x.ymax<y.ymin or y.ymax<x.ymin or x.zmax<y.zmin or y.zmax<x.zmin:return 0.
 return a.intersect(b).Volume()
def comp(ss):return cq.Compound.makeCompound(ss)
def bbox(q):b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def board_pose(q):return q.rotate((0,0,0),(0,0,1),180).translate((-33,-22.9,2.6))
def power_pose(q):return q.rotate((0,0,0),(1,0,0),-90).translate((22,-42,5.8))
USB=[(-39.8,-.1),(-26.2,-.1),(-26.2,6.75),(-30.3,10.85),(-35.7,10.85),(-39.8,6.75)]
LOW=[(-44.15,4.77),(-42.42,6.50),(-42.42,6.63),(-43.25,6.63),(-43.25,11),(-44.15,11)]
REAR=[(-44.15,4.77),(-42.42,6.50),(-42.42,9.0),(-44.15,9.0)]
UP=[(-44.15,11),(-43.25,11),(-43.25,11.25),(-42.5,12),(-41,14),(-44.15,14.2)]
def closure(u,l):
 c0=rr(92,84,5,0,11).intersect(box(-45,-21,-42.1,-40.3,0,11));c1=rr(92,84,5,11,18).intersect(box(-45,-21,-42.1,-40.3,11,14.3))
 c0=valid(c0.cut(poly(USB,-43,-40.20)),'native open-bottom USB')
 return valid(u.fuse(c1).clean(),'upper closure'),valid(l.fuse(c0).clean(),'lower closure')
def capture(u,l):
 rails=[poly(LOW,-39.95,-4.65),poly(mir(LOW),-39.95,-4.65)]
 stops=[poly(REAR,-4.65,-2.95),poly(mir(REAR),-4.65,-2.95)]
 shoulders=[poly(UP,-40.31,-2.95),poly(mir(UP),-40.31,-2.95)]
 l=valid(l.fuse(*rails,*stops).clean(),'lower guides and rear keeper stops');u=valid(u.fuse(*shoulders).clean(),'upper positive 45-degree capture shoulders')
 t,_=power(rounds=False);t=t.translate((22,-42,5.8));l=valid(l.cut(t).clean(),'native original power cavity')
 return u,l,t,rails+stops+shoulders
def hardware():
 p=Nano();raw=board_build(p);g=collections.defaultdict(list)
 for n,s,c in raw:g[c].append(board_pose(s))
 groups={k:comp(v)for k,v in g.items()};board=comp([x for a in g.values()for x in a]);h=Header(mating_face_gap=.75,center_x=-33,first_y=-38.14)
 headers={k:comp(v)for k,v in header_build(h).items()};core,keeper,detail=core_and_keeper(h,Sled(top_bar_y=-38.2,mount_y=.1),False)
 return board,groups,headers,core,keeper,detail,raw
def emit(q,p,mesh=False,print_pose=False):
 cq.exporters.export(q,str(p.with_suffix('.step')))
 if mesh:
  m=q.translate((0,0,-q.BoundingBox().zmin))if print_pose else q;m.exportStl(str(p.with_suffix('.stl')),.025,.1,relative=False);return audit(p.with_suffix('.stl'))
def main():
 a=argparse.ArgumentParser();a.add_argument('--native-root',type=Path,required=True,help='previous compact wireless modular directory, service-plate and M4-joining siblings');a.add_argument('--out',type=Path,required=True);a.add_argument('--stage',choices=['closure','capture'],default='capture');a.add_argument('--mesh',action='store_true');a.add_argument('--proof',action='store_true');p=a.parse_args();R=p.native_root;D=R/'service-plate';O=p.out;O.mkdir(parents=True,exist_ok=True)
 U0=ld(D/'upper-key-module-M4-service.step');L0=ld(D/'lower-electronics-base-M4-service.step');U,L=closure(U0,L0);print('closure valid',flush=True)
 if p.stage=='capture':U,L,tool,features=capture(U,L);print('capture and original power valid',flush=True)
 r={'recovered_source':True,'stage':p.stage,'raw':{}}
 for n,q in [('upper-'+p.stage,U),('lower-'+p.stage,L)]:r['raw'][n]=emit(q,O/n,p.mesh,True);print(n,r['raw'][n],flush=True)
 if not p.proof:(O/'replay.json').write_text(json.dumps(r,indent=2));return
 cover=ld(D/'bottom-cover.step');door=ld(D/'battery-door.step');pack=ld(R/'measured-pack-clearance.step');term=ld(R/'measured-terminal-guard.step');shield=ld(R/'nonconductive-barrier-envelope.step');joins=ld(R/'M4-joining/four-common-SHCS.step');ss=ld(D/'five-service-SHCS.step')
 r['markers']=[ov(U,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,13.2)))for x in [-10,9,28]for y in [-19,0,19]];print('markers',r['markers'],flush=True)
 r['mating']={'upper/lower':ov(U,L)}
 for n,q in [('upper',U),('lower',L)]:
  for k,v in [('cover',cover),('door',door),('pack',pack),('terminal',term),('barrier',shield),('joins',joins),('plate-screws',ss)]:r['mating'][n+'/'+k]=ov(q,v)
 print('mating',r['mating'],flush=True)
 board,groups,headers,core,keeper,detail,raw=hardware();r['source_core']=detail
 cropU=U.intersect(box(-46,-20,-42.1,-2,0,15));cropL=L.intersect(box(-46,-20,-42.1,-2,0,15));r['static']={}
 for n,q in {'board':board,**headers,'core':core,'keeper':keeper}.items():
  r['static'][n]={k:ov(q,v)for k,v in [('upper',cropU),('lower',cropL),('cover',cover),('door',door),('pack',pack),('joins',joins),('plate-screws',ss)]};print(n,r['static'][n],flush=True)
 for n,q in {'reference-board':board,**headers,'reference-core':core,'reference-keeper':keeper}.items():emit(q,O/n,False)
 moving=comp([board,headers['male-housing'],headers['male-metal']]);frame=comp([core,keeper]);fixed=comp([core,keeper,headers['female-housing'],headers['female-metal']]);r['board_removal']=[]
 for z in [0,-.25,-.5,-1,-2,-3,-5,-8,-12]:
  q=moving.translate((0,0,z));t={'z':z,'upper':ov(q,cropU),'lower':ov(q,cropL),'fixed_frame':ov(q,frame)};r['board_removal'].append(t);print('board removal',t,flush=True)
 if p.stage=='capture':
  r['fixed_top_entry']=[{'z':z,'lower':ov(fixed.translate((0,0,z)),cropL)}for z in [0,.25,.5,1,2,4,6,10,18]]
  r['capture_local']=[]
  for axis,sign,dist in [(0,-1,.4),(0,1,.4),(1,-1,.5),(1,1,.4),(2,-1,.35),(2,1,.4)]:
   v=[0.,0.,0.];v[axis]=sign*dist;q=frame.translate(tuple(v));t={'axis':axis,'sign':sign,'distance':dist,'actual_frame_contact':ov(q,cropU)+ov(q,cropL),'actual_female_metal_contact':ov(headers['female-metal'].translate(tuple(v)),cropU)+ov(headers['female-metal'].translate(tuple(v)),cropL)};r['capture_local'].append(t);print('capture',t,flush=True)
  H=power_pose(holder());G=power_pose(grip_in_holder(grip(grooved=True)));r['power']={'holder_case':ov(H,L),'grip_case':ov(G,L),'holder_outward':[{'y':-d,'case':ov(H.translate((0,-d,0)),L)}for d in [0,.3,.5,1,2,5,12,18]],'parent_pack_clearance_distance':tool.distance(pack)};emit(H,O/'power-holder',p.mesh,False);emit(G,O/'power-grip-grooved-source',p.mesh,False)
  r['power_structural_guard']={str((x,y)):ov(tool,cq.Solid.makeCylinder(6,18.3,V(x,y,0)))for x,y in [(-38,34),(38,34),(-10,-35),(38,-34),(9,-31.5),(9,33.5),(-34,14),(40,-10),(40,10)]}
 port=next(board_pose(s)for n,s,c in raw if n=='midmount-USB-C-shell');plug=box(-39.6,-26.4,-59.7,-39.71,.2,6.6);large=box(-39.6,-26.4,-62,-39.71,-.8,7.2)
 r['port']={'native_shell_bbox':bbox(port),'nominal_plug_overlap':ov(plug,cropL)+ov(plug,cropU)+ov(plug,cover),'larger_prior_guard_overlap':ov(large,cropL)+ov(large,cover)}
 (O/'replay.json').write_text(json.dumps(r,indent=2));print('done; inspect actual gate values',flush=True)
if __name__=='__main__':main()
