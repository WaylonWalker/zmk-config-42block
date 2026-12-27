"""Pure numeric source datum transcription, no CAD build or mechanical fit claim.
Pins from a9865cd 42block.overlay, position formulas from the exact source files
listed in README. The source geometry row index is distinct from firmware row.
"""
import math,json,pathlib
P=pathlib.Path(__file__).resolve().parent
pitch=19;gap=140;yaw=6;stagger=[0,0,8,4,-10,-10];order=[2,3,1,0,5,4]
right_gpios=['P0.17','P0.20','P0.22','P0.24','P1.00','P0.11']
left_gpios=['P0.31','P0.29','P0.02','P1.15','P1.13','P1.11'] # physical inner->outer
rows_fw=['P0.10','P0.09','P1.04','P1.06']
def rot(x,y,deg):
 a=math.radians(deg);c,s=math.cos(a),math.sin(a);return(x*c-y*s,x*s+y*c)
def pp(points,z):return [[x,y,z]for x,y in points]
def length(p):return sum(math.dist(a,b)for a,b in zip(p,p[1:]))
def ret(r):
 a=math.radians(yaw);c,s=math.cos(a),math.sin(a);x=gap/2-10.8;y=r*pitch+14;stub=10-4*r;leg=x-stub
 bar=(x-10)*s+(14+45)*c+r*4;legy=(bar-leg*s)/c
 start=rot(leg,y,yaw);end=rot(x,y,yaw);cross=(leg*c-legy*s,bar)
 pts=pp([end,start,cross,(-cross[0],cross[1]),(-start[0],start[1]),(-end[0],end[1])],.9)
 return dict(source_row=r,source_axis='original nominal regular U, not actual wire splice',firmware_row_candidate=2-r,firmware_gpio_candidate=rows_fw[2-r],points=pts,length_mm=length(pts),source_side_inner_ends={'right':[*rot(59.2,y,6),.9],'left':[*rot(-59.2,y,-6),.9]})
def thumb():
 a=math.radians(yaw);c,s=math.cos(a),math.sin(a);x=gap/2-10.8-10-4;bar=(gap/2-10.8-10)*s+(14+45)*c-4;y1=(bar-x*s)/c;y0=y1-63
 start=rot(x,y0,yaw);cross=rot(x,y1,yaw);pts=pp([start,cross,(-cross[0],bar),(-start[0],start[1])],.8)
 return dict(source_row='thumb',firmware_row=3,firmware_gpio='P1.06',points=pts,length_mm=length(pts))
def main():
 returns=[ret(r)for r in range(3)]+[thumb()]
 cols=[]
 for c in range(6):
  for hand,sign in [('right',1),('left',-1)]:
   # Original cutter extrusion Y length 28.5 from starting y10.79; XZ
   # workplane extrudes in -Y. Cutter not mirrored on left. These are raw
   # CAD ellipse centerline ends, NOT the actual conductor endpoint.
   x=sign*(gap/2+c*pitch)-9;y=stagger[c]+10.79-28.5
   k=rot(x,y,sign*yaw)
   cols.append(dict(hand=hand,physical_col_inward_zero=c,firmware_col_candidate=6+c if sign==1 else 5-c,gpio_candidate=(right_gpios if sign==1 else left_gpios)[c],front_rail_analytic_endpoint=[*k,4],scope='nominal cutter centerline, not proven accessible splice node'))
 cross=[]
 for key in (1,3,4,21):
  c=order[(key-1)%6]if key<=18 else 0
  if key<=18:
   y=2*pitch+stagger[c];x=gap/2+c*pitch;k=rot(x,y,yaw);a=yaw;fr=0
  else:
   # inner thumb actual source rotate about cap-corner +8°
   base=gap/2+5-pitch;px=base+10;py=-pitch-10;u,v=rot(base-px,-pitch-py,8)
   k=rot(px+u,py+v,yaw);a=yaw+8;fr=3
  for side,ss in [('right',1),('left',-1)]:
   cross.append(dict(hand=side,key=key,physical_col=c,firmware_col_candidate=(6+c if ss==1 else 5-c),firmware_row_candidate=fr,source_center=[ss*k[0],k[1]],yaw_deg=ss*a,scope='actual center cut source key ID; socket electrical ownership unproven'))
 # Bézier points collinear; source trimmed end still y<=-26.68645.
 x0,y0=58.11601343301561,-45.8659279290206;x1,y1=53.120610517889806,-25.819015872713243
 seams=[]
 for y in (-40,-36,-34,-30,-27):
  x=x0+(x1-x0)*(y-y0)/(y1-y0)
  for side,s in [('right',1),('left',-1)]:seams.append(dict(hand=side,source_seam_center=[s*x,y,0],scope='source analytic path not port or clear bay'))
 j=dict(source='WaylonWalker/zmk-config-42block a9865cd',method='literal analytical source dimensions, not independent physical or BRep proof',regular_and_thumb_U=returns,column_rail_front_datum=cols,center_crossover=cross,seam_source_sampling=seams,source_U_total_centerline_mm=sum(r['length_mm'] for r in returns))
 (P/'source-coordinate-datums.json').write_text(json.dumps(j,indent=2));print(json.dumps(j,indent=2))
if __name__=='__main__':main()
