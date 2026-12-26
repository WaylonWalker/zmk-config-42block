"""Source-derived provisional nice!nano ref13 matrix fanout.

Official pad labels/relative coordinates recovered in the separate reference
board. Absolute native model fit and solder terminals remain approximate.
Source physical row/column routes unchanged; native continuous conductors
route through the existing manifold into eight ordered isolated floor lanes.
"""
import matrix_native_witness as m
PADS={'row-1':('D16',-28.38,-59.20,-25.1),'row-2':('D10',-28.38,-56.66,-26.3),'row-3':('D8',-43.62,-59.20,-45.6),
      'column-1':('D2',-43.62,-74.44,-51.6),'column-2':('D3',-43.62,-71.90,-50.4),'column-3':('D4',-43.62,-69.36,-49.2),
      'column-4':('D5',-43.62,-66.82,-48.0),'column-5':('D6',-43.62,-64.28,-46.8)}
def circuits():
 for i,y in enumerate(m.ROWS):
  yy=y+(12 if y==30 else 14);z=7.3+i;n=f'row-{i+1}';pad,px,py,lane=PADS[n]
  pts=[(45.5,yy,.45),(-52.75,yy,.45),(-52.75,yy-4,.45),(-52.75,yy-12,z),(-52.75,-32,z),(lane,-32,z),(lane,-37.5,z),(lane,-41,.5),(lane,py+2.5,.5),(px,py,.5)]
  branches=[((x+6.9,y+6,.45),(x+6.9,yy+.15,.45))for x in m.COLS]
  yield n,pts,branches,1.6
 for i,x in enumerate(m.COLS):
  xx=x-6.9;z=2.3+i;n=f'column-{i+1}';pad,px,py,lane=PADS[n]
  pts=[(xx,35,1.3),(xx,-27,1.3),(xx,-30,z),(xx,-33.4,z),(lane,-33.4,z),(lane,-37.5,z),(lane,-41,.5),(lane,py+2.5,.5),(px,py,.5)]
  yield n,pts,[],1.6
if __name__=='__main__':
 m.circuits=circuits;m.main()
