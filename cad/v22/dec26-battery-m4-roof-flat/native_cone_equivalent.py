"""Exact same-material native M4 battery rear cone apex topology.
No apex truncation, no mesh repair, no reference geometry operand. Source M4
profile dimensions unchanged, native analytic primitive/sector construction.
"""
from pathlib import Path
import cadquery as cq,json,sys,math,subprocess
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut
V=cq.Vector
R=Path('../center-battery-m4-successor/out');C=Path('../joined-compact36');P=Path('../center-battery');sys.path.insert(0,str(P.resolve()));from battery import Battery,positioned
# Exact source Hardware dimensions, same actual source rear tool profile.
from door_m4 import Hardware

def valid(s):assert s.isValid() and len(s.Solids())==1;return s
def load(path):return valid(cq.importers.importStep(str(path)).solids().val())
def fuse(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Fuse(),parallel=False)
def cut(a,*b):return a._bool_op((a,),b,BRepAlgoAPI_Cut(),parallel=False)
def body(p,h):
 recess=h.boss_radius+h.boss_clearance;roof=h.boss_top+.3;z=h.insert_start+h.pilot_depth
 pts=[(0,-4),(recess,-4),(recess,roof),(h.pilot_radius,roof+recess-h.pilot_radius),(h.pilot_radius,z),(0,z)]
 return valid(cq.Workplane('XZ').polyline(pts).close().revolve(360,(0,0),(0,1)).val()).translate((0,p.screw_y,0))
def rear(p,h,n,angle):
 z=h.insert_start+h.pilot_depth;c=V(0,p.screw_y,z);axis=V(0,0,1);a=body(p,h);pieces=[]
 for i in range(n):
  t=cq.Solid.makeCone(h.pilot_radius,0.,h.pilot_radius,c,axis,360/n);t=t.rotate(c,c+axis,angle+i*360/n);assert t.isValid();pieces.append(t)
 b=valid(fuse(a,*pieces));return b

def main():
 p=Battery();h=Hardware();base=load(R/'battery-without-original-insert-local.step');old=load(R/'battery-m4-new-tool-local.step');root=C/'proof-16.5/narrow36';rawcenter=load(root/'center-stock.step');route=load(C/'shared-route/shared-center-route.step');reset=load(P/'out-latch/reset-unblended.step');power=load('../center-power/out/power-tool-positioned.step');front=load(P/'out-latch/original-front-insert-benchmark.step')
 o=Path('out');o.mkdir(exist_ok=True);rows=[]
 for n,ang in [(1,0),(1,45),(2,0),(2,45),(4,0),(4,22.5)]:
  label=f'cone-{n}-{ang:g}';print('START',label,flush=True)
  try:
   rr=rear(p,h,n,ang);b=valid(fuse(base,rr));x,y=cut(old,b),cut(b,old);d=dict(label=label,old_minus_new_mm3=x.Volume(),new_minus_old_mm3=y.Volume(),valid=x.isValid() and y.isValid(),cone_faces=sum(f.geomType()=='CONE' for f in b.Faces()));print(d,flush=True);assert d['valid'] and max(d['old_minus_new_mm3'],d['new_minus_old_mm3'])<.001
   w=positioned(b,p);cq.exporters.export(w,str(o/(label+'-world-tool.step')))
   center=rawcenter
   for t in [w,reset,power,front,route]:center=valid(cut(center,t))
   cq.exporters.export(center,str(o/(label+'-compact-center.step')));f=o/(label+'-compact-center-RAW.stl');center.exportStl(str(f),.025,.1,relative=False)
   run=subprocess.run([sys.executable,'audit_raw_stl.py',str(f)],capture_output=True,text=True);(o/(label+'-strict.log')).write_text(run.stdout+run.stderr);d['raw_strict_pass']=run.returncode==0;rows.append(d);print(run.stdout,flush=True);(o/'equivalence-trials.json').write_text(json.dumps(rows,indent=2))
   if run.returncode==0:break
  except Exception as e:
   print('BLOCKED',label,repr(e),flush=True);rows.append(dict(label=label,error=repr(e)));(o/'equivalence-trials.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
