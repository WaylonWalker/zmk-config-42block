"""Native compact five-column source-style row/center return route collision screen.
Original source axis helpers only, no source mesh/STEP operative. Miter interim
where previous source fillet unrecovered. Physical electrical topology separate.
"""
from family import *
from compact_screen import hardware,overlap
from pathlib import Path
from dataclasses import replace
import sys
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()))
import row_route_native as RR,left_row_route_native as LL,center_return_native as CR,thumb_row_native as TR

def route_parts(d):
 out=[]
 for row in [0,1,2]:
  for h,module in [('right',RR),('left',LL)]:
   sg=1 if h=='right' else -1;dx=-sg*d;trace=replace(RR.Trace() if h=='right' else LL.LeftTrace(),transition_mode='right' if h=='right' else 'round');pts=module.pts(trace,Layout(),row);x,y,z=pts[-1];pts[-1]=(x-sg*Layout().pitch,y,z)
   t=module.world(RR.sweep(pts,trace.diameter/2,trace.transition_mode),Layout()).translate((dx,0,0));g=module.world(RR.sweep(pts,trace.diameter/2+trace.minimum_wall,trace.transition_mode),Layout()).translate((dx,0,0));out.append((h+'-row'+str(row)+'-trunk',t,g))
   _,bs=module.row_tools(row,trace);_,gs=module.row_tools(row,trace,radius=trace.diameter/2+trace.minimum_wall)
   for (k,c,b),(_,_,guard) in zip(bs,gs):
    if c<5:out.append((h+'-row'+str(row)+'-branch'+str(c),b.translate((dx,0,0)),guard.translate((dx,0,0))))
  # Source U return exact original points world-space; shorten center crossbar
  # and translate each side stub/leg as a rigid whole, preserving connections.
  pts=CR.pts(row,join=True);pts=[(x-(d if x>0 else -d),y,z) for x,y,z in pts]
  t=RR.sweep(pts,1.,'right');g=RR.sweep(pts,1.4,'right');out.append(('center-return-row'+str(row),t,g))
 for h in ['right','left']:
  sg=1 if h=='right' else -1;p=TR.ThumbTrace();t,bs=TR.tools(p,side=h);g,gb=TR.tools(replace(p,diameter=2.8),side=h)
  out.append((h+'-thumb-trunk',t.translate((-sg*d,0,0)),g.translate((-sg*d,0,0))))
  for (i,b),(_,c) in zip(bs,gb):out.append((h+'-thumb-branch'+str(i),b.translate((-sg*d,0,0)),c.translate((-sg*d,0,0))))
 return out

def main(ds):
 base,hw,pos=hardware();zones=[(n,q) for n,s,q in hw]+[('physical_battery_envelope',pos)]
 for d in ds:
  rs=[];parts=route_parts(d);out=Path('route-screen')/f'{d:g}';out.mkdir(parents=True,exist_ok=True)
  for n,t,g in parts:
   hit=[]
   for label,s in zones:
    v=overlap(t,s);w=overlap(g,s)
    if max(v,w)>1e-6:hit.append(dict(component=label,route_overlap_mm3=v,guard_overlap_mm3=w))
   r=dict(route=n,actual_valid=t.isValid() and g.isValid(),hardware_collisions=hit);rs.append(r)
   if hit:print(d,r,flush=True)
   if n.startswith('center-return'):
    cq.exporters.export(t,str(out/(n+'.step')));cq.exporters.export(g,str(out/(n+'-guard.step')))
  report=dict(inward_shift_mm=d,stock_width_mm=322-2*d,route_count=len(rs),collision_count=sum(bool(r['hardware_collisions']) for r in rs),rows=rs,status='geometry screen only; source joint electrical connectivity and final M4 integration remain separate');(out/'route-screen.json').write_text(json.dumps(report,indent=2));print('RESULT',d,report['route_count'],report['collision_count'],flush=True)
if __name__=='__main__':main([float(a) for a in sys.argv[1:]])
