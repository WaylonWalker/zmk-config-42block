"""Source-native nRF positive holder stage; not purchased PCB. Original user FS first
Sketch1..Extrude19 and source transforms. Explicit feature omissions logged.
"""
import cadquery as cq,math,json
from dataclasses import dataclass,asdict
from pathlib import Path
V=cq.Vector
@dataclass(frozen=True)
class Holder:
 width:float=34.;rear:float=29.;front:float=-18.3;depth:float=7.
 board_cut_w:float=18.;board_cut_length:float=34.;board_cut_z:float=3.
 rail_slot_w:float=2.6;rail_slot_y:float=35.;rail_centers:float=7.5
 usb_w:float=11.;usb_y:float=1.3;radius:float=4.
 screw_x:float=11.;screw_y:float=23.;screw_r:float=2.25;counter_y:float=23.75;counter_r:float=3.75;counter_z:float=.5
 rear_relief_r:float=4.;rear_relief_y:float=31.;rear_relief_depth:float=2.5

def box(w,l,h,x,y,z):return cq.Solid.makeBox(w,l,h,V(x-w/2,y-l/2,z))
def valid(s):assert s.isValid() and len(s.Solids())==1;return s

def build(p=Holder()):
 s=valid(box(p.width,p.rear-p.front,p.depth,0,(p.rear+p.front)/2,0));rows=[]
 def cut(n,*ts):
  nonlocal s
  before=s.Volume();s=valid(s.cut(*ts).clean());rows.append({'name':n,'removed_mm3':before-s.Volume(),'valid':True});print(rows[-1],flush=True)
 def blend(n,op,r,select):
  nonlocal s
  edges=[e for e in s.Edges() if select(e,e.BoundingBox())];print(n,'eligible',len(edges),flush=True)
  try:
   if not edges:raise RuntimeError('no exact source edge match')
   before=s.Volume();q=s.chamfer(r,None,edges) if op=='chamfer' else s.fillet(r,edges);s=valid(q.clean());rows.append({'name':n,'removed_mm3':before-s.Volume(),'valid':True});print(rows[-1],flush=True)
  except Exception as e:rows.append({'name':n,'valid':False,'omitted':True,'error':str(e)});print(rows[-1],flush=True)
 cut('Extrude2 source board pocket',box(p.board_cut_w,p.board_cut_length,p.depth+.1-p.board_cut_z,0,0,p.board_cut_z))
 cut('Extrude3 dual source rails',*[box(p.rail_slot_w,p.rail_slot_y,3,sg*p.rail_centers,0,0) for sg in [-1,1]])
 cut('Extrude4 source USB relief',box(p.usb_w,p.usb_y,p.depth-3+.1,0,p.front+p.usb_y/2,3))
 cut('Extrude5 source through screw pair',*[cq.Solid.makeCylinder(p.screw_r,p.depth+.1,V(sg*p.screw_x,p.screw_y,0)) for sg in [-1,1]])
 cut('Extrude6 source counter pair',*[cq.Solid.makeCylinder(p.counter_r,p.depth+.1-p.counter_z,V(sg*p.screw_x,p.counter_y,p.counter_z)) for sg in [-1,1]])
 eps=1e-5
 blend('Chamfer10 source rear start cap edge','chamfer',4,lambda e,b:abs(b.ymin-p.rear)<eps and abs(b.ymax-p.rear)<eps and abs(b.zmin)<eps and abs(b.zmax)<eps and b.xlen>20)
 blend('Fillet1 source rear vertical corners','fillet',4,lambda e,b:abs(b.ymin-p.rear)<eps and abs(b.ymax-p.rear)<eps and abs(abs(b.xmin)-p.width/2)<eps and b.xlen<eps and b.zlen>1)
 cut('Extrude7 source pin reliefs Ø.4',*[cq.Solid.makeCylinder(.2,3,V(x,y,0)) for x in [-8.8,-6.2,6.2,8.8] for y in [-17.5,17.5]])
 cut('Extrude8 source pin reliefs Ø.6',*[cq.Solid.makeCylinder(.3,p.depth-3+.1,V(x,y,3)) for x in [-9,9] for y in [-17,17]])
 # Chamfer2 is two original cap-face derived edges; use verified simple front cap edge segments, not unconfirmed broad chamfer.
 blend('Chamfer2 source front cap edge candidate','chamfer',1.5,lambda e,b:abs(b.zmin-p.depth)<eps and abs(b.zmax-p.depth)<eps and abs(b.ymin-p.front)<eps and abs(b.ymax-p.front)<eps and b.xlen>4)
 blend('Fillet2 source front vertical corners','fillet',4,lambda e,b:abs(b.ymin-p.front)<eps and abs(b.ymax-p.front)<eps and abs(abs(b.xmin)-p.width/2)<eps and b.xlen<eps and b.zlen>1)
 blend('Chamfer3 source side cap edge candidate','chamfer',1,lambda e,b:abs(b.zmin-p.depth)<eps and abs(b.zmax-p.depth)<eps and abs(abs(b.xmin)-p.width/2)<eps and b.xlen<eps and b.ylen>15)
 blend('Chamfer4 source front start cap edge','chamfer',1,lambda e,b:abs(b.zmin)<eps and abs(b.zmax)<eps and abs(b.ymin-p.front)<eps and abs(b.ymax-p.front)<eps and b.xlen>4)
 # Source hole/rail end blends selected by analytic cylinder bounds and positions.
 blend('Chamfer5 source counter start edges','chamfer',1,lambda e,b:e.geomType()=='CIRCLE' and abs(b.zmin-p.counter_z)<eps and abs(b.zmax-p.counter_z)<eps and abs(e.radius()-p.counter_r)<eps)
 blend('Chamfer6 source rail end edges','chamfer',.2,lambda e,b:abs(b.zmin-3)<eps and abs(b.zmax-3)<eps and abs(abs(b.ymin)-17.5)<eps and b.ylen<eps and 1<b.xlen<2.7)
 cut('Extrude19 source rear Ø8 reliefs',*[cq.Solid.makeCylinder(p.rear_relief_r,p.rear_relief_depth,V(sg*p.screw_x,p.rear_relief_y,p.depth-p.rear_relief_depth)) for sg in [-1,1]])
 # Chamfer21 exact detailed edges pending source/reference comparison; never claim full exact.
 rows.append({'name':'Chamfer21 mixed rear and hole edges','valid':False,'omitted':True})
 return s,rows

def placed(s):
 # Source Transform1 (0,19.1,-8), Transform2 180° around Y, Transform3 90° around Z, actual case offset (180,-60,0).
 return s.translate((0,19.1,-8)).rotate((0,0,0),(0,1,0),180).rotate((0,0,0),(0,0,1),90).translate((180,-60,0))
if __name__=='__main__':
 root=Path('out');root.mkdir(exist_ok=True);s,rows=build();w=placed(s);b=w.BoundingBox();print('actual candidate volume',s.Volume(),'world bounds',[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],flush=True)
 for n,t in [('nrf-holder-source-local',s),('nrf-holder-native-positioned',w)]:
  cq.exporters.export(t,str(root/(n+'.step')));cq.exporters.export(t,str(root/(n+'.stl')),tolerance=.025,angularTolerance=.1)
 # Fit native generated negative cutter and actual native case; not actual electronics fit.
 tool=cq.importers.importStep('../out-v3/controller-positioned.step').val();case=cq.importers.importStep('../out-v3/right-controller-integrated.step').val();out=w.cut(tool).Volume();over=w.intersect(case).Volume()
 report=dict(status='source-native positive holder review candidate; original blends/edge assignments incomplete',parameters=asdict(Holder()),rows=rows,volume=s.Volume(),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],outside_native_negative_mm3=out,actual_right_case_overlap_mm3=over,limitations=['actual purchased PCB dimensions not supplied','source positive holder feature subset; Chamfer21 and any failed blends explicitly omitted','no force/stress or real print validation'])
 (root/'positive-holder-audit.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
