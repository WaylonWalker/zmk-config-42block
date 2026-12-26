from compact_route_screen import *
base,hw,pos=hardware();zones=[(n,q) for n,s,q in hw]+[('positive_battery',pos)]
for d in [0.,9.5,13.5,16.5]:
 rows=[]
 for row in [0,1,2]:
  pts=CR.pts(row,join=True);pts=[(x-(d if x>0 else -d),y,z) for x,y,z in pts];t=RR.sweep(pts,1.,'right');g=RR.sweep(pts,1.4,'right')
  for n,s in zones:
   v=overlap(t,s);w=overlap(g,s)
   q=dict(row=row,component=n,channel_mm3=v,guard_mm3=w);rows.append(q)
   if max(v,w)>1e-6:print('COLLISION',d,q,flush=True)
 r=dict(inward_shift_mm=d,stock_width_mm=322-2*d,rows=rows,hit_count=sum(max(x['channel_mm3'],x['guard_mm3'])>1e-6 for x in rows));print('RESULT',d,r['hit_count'],flush=True);Path('center-return-'+str(d)+'-screen.json').write_text(json.dumps(r,indent=2))
