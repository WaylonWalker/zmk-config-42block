"""Analytical shaft/head offset screen, no CAD or force simulation."""
import math,json
from pathlib import Path
def analyze(name,polar,yaw,shaft_d,head_access_d,head_d,dx,off):
 a,b=math.radians(polar),math.radians(yaw);u_x=math.cos(a)*math.cos(b);v_x=-math.sin(b)
 U=off+abs(dx*u_x);V=off+abs(dx*v_x);r=math.hypot(U,V)
 return dict(family=name,polar_deg=polar,yaw_deg=yaw,open_x_mm=dx,offset_each_transverse_axis_mm=off,required_radial_take_up_mm=r,shaft_d_mm=shaft_d,shaft_radial_slack_mm=(shaft_d-4.)/2,analytical_shaft_margin_mm=(shaft_d-4.)/2-r,head_access_d_mm=head_access_d,head_d_mm=head_d,head_radial_slack_mm=(head_access_d-head_d)/2,analytical_head_margin_mm=(head_access_d-head_d)/2-r)
rows=[]
for name,angle,yaw,source_shaft,probe_shaft,access in [('V2',45,0,5.6,5.5,8.5),('V3',45,20,5.7,5.6,8.9)]:
 for label,d in [('source',source_shaft),('candidate only',probe_shaft),('closed-only illustrative',5.2)]:
  for x,off in [(0,.35),(.30,.35),(.50,.25)]:
   for hd in (7.,7.22):
    r=analyze(name,angle,yaw,d,access,hd,x,off);r['variant']=label;rows.append(r)
if __name__=='__main__':
 Path('shaft-analytical.json').write_text(json.dumps(dict(rows=rows,scope='analytic maximum radial offset of source shaft/head smooth major envelopes, no physical print or angled bearing certification'),indent=2))
