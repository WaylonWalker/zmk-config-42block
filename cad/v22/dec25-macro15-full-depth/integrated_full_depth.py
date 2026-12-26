"""Source-native hardware macro15 design candidate. NO original CAD input.
Run only after layout overlap gate; geometric crossing/physical fit pending.
"""
from hardware_layout import *
from assemble_negative_v9 import build as negative
from battery import rim_outline
from horizontal_slack import Slack
from full_depth_routing import Route,trunk,side_trunk,col,row,branch,cross
from raw_mesh_audit import mesh_audit
def main(p=Layout(),out=Path('integrated-full-depth')):
 out.mkdir(exist_ok=True)
 tools,doorpart,pr,nr=build_tools(p)
 sp=Slack();rp=Route()
 for name in ('battery','battery_M4'):
  tools[name]=tools[name].translate((0,sp.battery_shift_y,0))
 doorpart=doorpart.translate((0,sp.battery_shift_y,0))
 tools['reset']=tools['reset'].translate((0,sp.reset_shift_y,0))
 tools['column_trunk']=trunk(rp);tools['row_side_trunk']=side_trunk(rp)
 tools.pop('wire_service',None)
 battery_y=p.battery_y+sp.battery_shift_y
 # Exact full native switch negative at 19mm pitch; width/depth editable.
 P=Pad(width=p.width,front=p.front,back=p.back,height=p.stock_height)
 base=rounded(p.width,p.back-p.front,6,0,p.stock_height,0,(p.front+p.back)/2)
 es=[e for e in base.Edges() if abs(e.BoundingBox().zmin-p.stock_height)<1e-7 and abs(e.BoundingBox().zmax-p.stock_height)<1e-7]
 body=valid(base.chamfer(1.2,None,es),'outer case')
 body=valid(cut(body,rounded(98,60,3,10.1,p.stock_height-10.1+1,0,11)),'recessed well')
 mx=negative(marker_diameter=.05)
 keys=[(x,y) for y in (-8,11,30) for x in (-38,-19,0,19,38)]
 switches=[mx.translate((x,y,0)) for x,y in keys]
 conflicts=[]
 for name,t in tools.items():
  conflicts.extend([(name,i+1,overlap(t,k)) for i,k in enumerate(switches) if overlap(t,k)>1e-5])
 pair=[(n,m,overlap(tools[n],tools[m])) for i,n in enumerate(tools) for m in list(tools)[i+1:] if not (n.startswith('battery') and m.startswith('battery'))]
 blockers=[a for a in pair if a[2]>1e-5 and set(a[:2]) not in ({'nRF','column_trunk'},{'nRF','row_side_trunk'})]
 print('hardware key conflicts',conflicts,'hardware pair',pair,flush=True)
 assert not conflicts and not blockers,('layout needs correction',conflicts,blockers)
 # Check proposed mounting stations against actual hardware and socket
 # before spending minutes on Boolean cuts.
 mounts=[(x,y) for x in (-p.width/2+7,p.width/2-7) for y in (p.front+8,p.back-7)]
 for i,(x,y) in enumerate(mounts):
  g=cylinder(6,12,x,y,0)
  overlaps=[overlap(g,t) for t in list(tools.values())+switches]
  assert max(overlaps)<1e-5,('M4 station collision before full build',i,overlaps)
 stages=[]
 def remove(name,s):
  nonlocal body
  before=body.Volume();body=valid(cut(body,s),name);stages.append(dict(name=name,removed_mm3=before-body.Volume(),valid=True));print(stages[-1],flush=True)
 for i,k in enumerate(switches):remove('MX '+str(i+1),k)
 for n,t in tools.items():remove(n,t)
 # Actual 5 columns, 3 row trunks and 15 row branch native paths.
 # Corrected +.6mm crossing pockets exist only for the first two rows (10
 # crossings). Rear column guides terminate at y36, rear row at44.
 routes=[col(x,rp) for x in (-38,-19,0,19,38)]
 routes += [row(y,rp) for y in (-8,11,30)]
 routes += [branch(x,y,rp) for x,y in keys]
 routes += [cross(x,y,rp) for x,y in keys[:10]]
 # New lower-palm power/reset service jumper, clear of battery hatch.
 def route_between(a,b,width=3.2,depth=2.2):
  import math
  x0,y0=a;x1,y1=b;return roof_prism(0,math.hypot(x1-x0,y1-y0),0,0,width,depth).rotate((0,0,0),(0,0,1),math.degrees(math.atan2(y1-y0,x1-x0))).translate((x0,y0,0))
 path_points=[(-36,-77),(30,-77)]
 path_routes=[route_between(*path_points),route_between((30,-77),(30,-75),4,4.6)]
 wiring_audit=[]
 for i,t in enumerate(routes+path_routes):
  q={k:overlap(t,v) for k,v in tools.items() if k.startswith('battery')}
  assert max(q.values())<1e-5,('route enters battery door area',i,q)
  wiring_audit.append(q)
  remove('native route '+str(i+1),t)
 # Directly check preserved exact topology-only markers. Not physical prints.
 marker=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
 expected=3.141592653589793*.025**2*.5
 marker_volumes=[intersect(body,m).Volume() for m in marker]
 assert all(abs(x-expected)<1e-10 for x in marker_volumes),marker_volumes
 # Native corner M4 local access bosses based on source door hardware.
 mounts=[(x,y) for x in (-p.width/2+7,p.width/2-7) for y in (p.front+8,p.back-7)]
 h=Hardware();cover=rounded(p.width,p.back-p.front,6,-2,2,0,(p.front+p.back)/2)
 bp=Battery();dtool=place(cq.Solid.extrudeLinear(rim_outline(bp,bp.seat_clearance,-3),[],V(0,0,4)),p.battery_x,battery_y,-90,0)
 cover=valid(cut(cover,dtool),'battery access aperture')
 cover=valid(cut(cover,cylinder(6.4,2.2,p.reset_x,p.reset_y+sp.reset_shift_y,-2.1)),'reset primary access')
 guards=[]
 for i,(x,y) in enumerate(mounts):
  guard=cylinder(6.0,12,x,y,0)
  g=[overlap(guard,t) for t in list(tools.values())+switches+routes+path_routes]
  guards.append(g);assert max(g)<1e-5,('mount guard overlap',i,max(g))
  b=cylinder(h.boss_radius,h.boss_top,x,y,0)
  cover=valid(fuse(cover,b).clean(),'reinforced cover boss')
  head=cylinder(h.head_access_radius,h.seat_z+2.1,x,y,-2.1);shaft=cylinder(h.pass_radius,h.boss_top-h.seat_z+.2,x,y,h.seat_z-.1)
  cover=valid(cut(cover,head,shaft),'corner M4 head & shaft')
  tool=new_rear_tool(bp,h).translate((x,y-bp.screw_y,0))
  remove('corner M4 pocket '+str(i+1),tool)
 for n,s in [('case',body),('cover',cover),('battery-door',doorpart)]:
  cq.exporters.export(s,str(out/(n+'.step')))
  t=s.translate((0,0,-s.BoundingBox().zmin));path=out/(n+'-RAW-REVIEW.stl');t.exportStl(str(path),.025,.1)
  print(n,mesh_audit(path),flush=True)
 r={'status':'NATIVE CAD REVIEW. No physical fit or full electrical route claimed','stages':stages,'hardware_key_conflicts':conflicts,'hardware_pair':pair,'mount_guard_overlap':guards,'service_route_hardware_overlaps':wiring_audit,'service_path_points':path_points,'marker_volumes_mm3':marker_volumes,'routing_parameters':asdict(rp),'part_overlap_mm3':{'case_cover':overlap(body,cover),'case_door':overlap(body,doorpart),'cover_door':overlap(cover,doorpart)},'layout':asdict(p),'wire_assumption':'full-depth 14.4mm column and 14.4mm row trunk, separate bypass; nominal 0.8mm wire local crossing envelope only, no actual products, bend transitions, insulation or physical harness fit certified.'}
 (out/'report.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
