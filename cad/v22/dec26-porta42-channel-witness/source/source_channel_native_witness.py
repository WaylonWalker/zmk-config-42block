"""Porta42 source-channel physical wire candidates, first bounded stage.
Explicit native wire solids and swept clearance guards; actual electrical
contact and terminal-to-controller fanout require separate source passes.
No previous original model geometry consumed."""
from pathlib import Path
import sys,json,math,numpy as np,cadquery as cq
R=Path(__file__).resolve().parent;P=R.parent/'porta-geometry';W=P/'wiring-native';O=R/'out';O.mkdir(exist_ok=True)
sys.path[:0]=[str(W),str(P),str(P/'lower-v9a')]
from layout_exact import Layout,rotate
from row_route_native import Trace,pts as right_pts,fastover
from left_row_route_native import LeftTrace,pts as left_pts
from center_return_native import pts as return_pts
from center_thumb_return_native import pts as thumb_return_pts
from thumb_row_native import pts as thumb_row_pts
from thumb_column_native import pts as thumb_column_pts
from serial_ops import cut,intersect
V=cq.Vector
def vv(p):return V(*map(float,p))
def wire_path(pts,desired=.65):
 a=np.array(pts,float);n=len(a);ts=np.zeros(n);rs=np.zeros(n);theta=np.zeros(n);lens=np.linalg.norm(np.diff(a,axis=0),axis=1)
 for i in range(1,n-1):
  u=(a[i]-a[i-1])/lens[i-1];w=(a[i+1]-a[i])/lens[i];theta[i]=math.acos(float(np.clip(u@w,-1,1)));f=math.tan(theta[i]/2)
  if f>1e-8:ts[i]=min(desired*f,.45*lens[i-1],.45*lens[i]);rs[i]=ts[i]/f
 es=[];start=a[0]
 for i in range(1,n-1):
  if ts[i]<1e-8:continue
  u=(a[i]-a[i-1])/lens[i-1];w=(a[i+1]-a[i])/lens[i];x=a[i]-u*ts[i];y=a[i]+w*ts[i];c=x+rs[i]*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+rs[i]*(x+y-2*c)/np.linalg.norm(x+y-2*c)
  if np.linalg.norm(x-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(x)))
  es.append(cq.Edge.makeThreePointArc(vv(x),vv(mid),vv(y)));start=y
 if np.linalg.norm(a[-1]-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(a[-1])))
 w=cq.Wire.assembleEdges(es);assert w.isValid();return w,[float(r)for r in rs if r>1e-8]
def sweep(w,r):
 e=w.Edges()[0];p=e.startPoint();u=e.tangentAt(0);s=cq.Solid.sweep(cq.Wire.makeCircle(r,p,u),[],w,makeSolid=True,isFrenet=False);assert s.isValid() and len(s.Solids())==1;return s
def world(path,yaw,z=None):return [(*rotate(x,y,yaw),h if z is None else z)for x,y,h in path]
def ld(p):return cq.importers.importStep(str(p)).val()
lay=Layout();nets=json.loads((W/'out/firmware-native-layout-logical-map.json').read_text());rows=[];wires={}
def add(name,net,pts,cavity,source,kind='bare_matrix_bus',r=.2555):
 w,bends=wire_path(pts);s=sweep(w,r);g=sweep(w,.4);o={'id':name,'net':net,'kind':kind,'points_world_mm':pts,'source':source,'wire_OD_mm':2*r,'guard_OD_mm':.8,'length_mm':w.Length(),'minimum_native_bend_radius_mm':min(bends)if bends else None,'guard_outside_source_cavity_mm3':cut(g,cavity).Volume() if cavity is not None else None,'actual_full_case_overlap_mm3':None,'status':'source-channel candidate only'};rows.append(o);wires[name]=(net,s,g);print(name,o['length_mm'],o['guard_outside_source_cavity_mm3'],flush=True)
 for k,v in [('wire',s),('guard',g)]:cq.exporters.export(v,str(O/f'{name}-{k}.step'));v.exportStl(str(O/f'{name}-{k}.stl'),.025,.1)
def source_case(name):return ld(W/'out'/name)
# Source row physical path polarity/logical mapping: source row indices 2,1,0
# are firmware rows 0,1,2. The outboard lead to MCU remains separate.
for row in [2,1,0]:
 net=nets['row_gpio'][2-row];rp=right_pts(row=row);lp=left_pts(row=row)
 # Source authored extra right terminal cut 5.1 middle, 6.52 top.
 # End slightly inside the base source channel; later free wire rises into tray.
 x,y,z=rp[-1];rp[-1]=(x+({2:6.02,1:1.79,0:-.5}[row]),y,z)
 x,y,z=lp[0];lp[0]=(-59.2,y,z);x,y,z=lp[-1];lp[-1]=(-159.5,y,z)
 # Physical wire can be cut to segments at joints; same net end-to-end.
 for side,path in [('right',world(rp,6)),('left',world(lp,-6))]:
  if side=='right':
   c=source_case('right-top-row-miter-tool.step' if row==2 else f'right-row-{row}-miter-tool.step')
   if row==2:c=c.fuse(source_case('right-top-row-terminal-extension-tool.step'))
  else:c=source_case(f'left-row-{row}-miter-all-source-floor-tool.step' if row in [0,1] else 'left-row-2-miter-with-source-mouth-tool.step')
  add(f'R{2-row}-{side}-source-bus',net,path,c,'native regular source miter trunk; source-authored endpoint')
 add(f'R{2-row}-center-U',net,return_pts(row),source_case(f'center-return-row-{row}-source-miter.step'),'native exact Sketch47 U center route')
# Independent 12 straight column rails; actual source V9a rail x−9 at z4.
for side in ['right','left']:
 sign=1 if side=='right' else -1
 for col in range(6):
  x=sign*(70+19*col)-9;y=[0,0,8,4,-10,-10][col]-17.71;ln=66.5;pts=world([(x,y+.5,4),(x,y+ln-.5,4)],sign*6)
  net=nets['column_gpio'][6+col if side=='right' else 5-col];add(f'C{6+col if side=="right" else 5-col}-{side}-rail',net,pts,None,'native V9a elliptical rail x−9 z4, source 28.5mm per key; actual case guard pending')
# Thumb row and three column segments per side, previous native source stacked
# height proof: lower row .65, high column 1.95. Do not claim contacts yet.
net=nets['row_gpio'][3];add('R3-center-thumb-U',net,[(x,y,.65)for x,y,z in thumb_return_pts()],source_case('center-thumb-return-source-miter.step'),'source Sketch47 fourth row return; candidate lower row plane')
for side in ['right','left']:
 sign=1 if side=='right' else -1;cav=source_case(f'{side}-thumb-all-stacked-miter-tool.step')
 p=thumb_row_pts();p=[(sign*x,y,z)for x,y,z in p];add(f'R3-{side}-thumb-bus',net,world(p,sign*6,.65),cav,'native stacked thumb row cavity; candidate lower net')
 for col in range(3):
  n=nets['column_gpio'][6+col if side=='right' else 5-col];p=world(thumb_column_pts(col,side),sign*6,1.95);add(f'C{6+col if side=="right" else 5-col}-{side}-thumb-branch',n,p,cav,'native stacked thumb column cavity; candidate upper net')
# Check actual candidate guards belonging to different nets, no isolated joints,
# solder, service routing or complete case fit claimed without later witnesses.
collisions=[]
for i,(a,(na,wa,ga)) in enumerate(wires.items()):
 for b,(nb,wb,gb) in list(wires.items())[:i]:
  if na==nb:continue
  x=fastover(ga,gb)
  if x>1e-9:collisions.append({'a':a,'b':b,'guard_overlap_mm3':x})
report={'scope':'native source-route bare matrix conductor candidates; not complete physical wiring','owner_confirmed_matrix':'Craftwire 24AWG dead-soft bare copper, nominal .511mm OD; physically insulate crossings','logical_rows':nets['row_gpio'],'logical_columns':nets['column_gpio'],'diode_direction':'col2row cathode band toward row','physical_contacts_verified':False,'source_channel_candidates':rows,'different_net_guard_collisions':collisions,'pending':['actual full case/cover/joints guard and installation','source per-key terminal/1N4148 contact lead placement','MCU breakout to actual new machine-pin sled socket tails','same-net end-to-end solder/continuity and actual insulation']}
(O/'source-channel-wire-candidates.json').write_text(json.dumps(report,indent=2));print('complete',len(rows),'candidate paths',collisions,flush=True)
