"""Native source thumb column connections Sketch58/62, Sweeps25–30.
Exact authored regular-key offset8, right fixed drop4 / left relative drop3,
left authored .8mm entry extension (right measured equivalent); terminal leg8mm;
terminal source referenced edge-point offset independently measured from actual
original analytic cylinder axes in per-key local frame. Explicit editable source-
informed terminal datum, no original shape copied. Shape is source-axis sharp
miter interim; original R1 MID_CAP edge blend unresolved. Logical columns from
historical firmware mapping, physical terminal/pad role not verified."""
from dataclasses import dataclass
import math,json
from row_route_native import R,P,Layout,layout,rotate,sweep,fastover,load,placing,marker,cq,V
@dataclass(frozen=True)
class ThumbColumn:
 diameter:float=2.
 z:float=.9
 regular_key_offset_x:float=-8.
 regular_straight_drop_right:float=4.
 regular_straight_drop_left:float=3.
 source_regular_entry_extension:float=.8
 terminal_local_x:float=-7.9028278026487
 terminal_local_y:float=5.49
 terminal_leg_length:float=8.
 transition_mode:str='right'
def pts(col,side='right',p=ThumbColumn(),lay=Layout()):
 assert col in [0,1,2];sign=-1 if side=='left' else 1;key=21-col;k=layout(lay)[key-1];x,y=rotate(k['x'],k['y'],-lay.cluster_yaw);yaw=sign*(k['rotation']-lay.cluster_yaw);x*=sign
 start_x=sign*(lay.shoulder_gap/2+col*lay.pitch)+p.regular_key_offset_x;stagger=[0,0,lay.middle_stagger][col];start_y=stagger+p.source_regular_entry_extension;end_y=stagger-p.regular_straight_drop_left if side=='left' else -p.regular_straight_drop_right;z=p.z
 a=rotate(p.terminal_local_x,p.terminal_local_y+p.terminal_leg_length,yaw);b=rotate(p.terminal_local_x,p.terminal_local_y,yaw)
 return [(start_x,start_y,z),(start_x,end_y,z),(x+a[0],y+a[1],z),(x+b[0],y+b[1],z)]
def tool(col,side='right',p=ThumbColumn(),lay=Layout()):
 sign=-1 if side=='left' else 1;t=sweep(pts(col,side,p,lay),p.diameter/2,p.transition_mode);return t.rotate((0,0,0),(0,0,1),sign*lay.cluster_yaw)
if __name__=='__main__':
 out=R/'out';rows=[];native=load(P/'lower-v9a/generated-native-negative.step');ks=layout()
 for side in ['right','left']:
  neg=[placing(native,k,side) for k in ks];tt=[]
  for c in [0,1,2]:
   t=tool(c,side);tt.append(t);key_reg=[16,15,13][c];key_thumb=21-c
   contacts=[dict(key=i+1,mm3=v) for i,n in enumerate(neg) if (v:=fastover(t,n))>1e-8];marks=[dict(key=i+1,mm3=v) for i,k in enumerate(ks) if (v:=fastover(t,marker(k,side)))>1e-9];assert not marks
   row=dict(side=side,column=c,logical_gpio=(['P0.17','P0.20','P0.22'] if side=='right' else ['P0.31','P0.29','P0.02'])[c],regular_key=key_reg,thumb_key=key_thumb,path_local=pts(c,side),native_valid=t.isValid(),native_solids=len(t.Solids()),contacts=contacts,marker_hits=marks);rows.append(row);print(row,flush=True)
   cq.exporters.export(t,str(out/f'{side}-thumb-column-{c}-miter-tool.step'))
  for i in range(3):
   for j in range(i):print('same-hand separate source column tool overlap',side,i,j,fastover(tt[i],tt[j]),flush=True)
 (out/'thumb-column-source-native-path-audit.json').write_text(json.dumps(rows,indent=2))
