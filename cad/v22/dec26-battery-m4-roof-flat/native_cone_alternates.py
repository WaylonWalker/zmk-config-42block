"""Exact same-material native cone reverse axis / axial subdivisions / ruled loft."""
from native_cone_equivalent import *
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections

def alt_rear(p,h,mode):
 z=h.insert_start+h.pilot_depth;r=h.pilot_radius;c=V(0,p.screw_y,z);axis=V(0,0,1);a=body(p,h)
 if mode=='reverse':parts=[cq.Solid.makeCone(0.,r,r,c+axis*r,axis*-1)]
 elif mode.startswith('height'):
  tip=float(mode.split('-')[1]);parts=[cq.Solid.makeCone(r,tip,r-tip,c,axis),cq.Solid.makeCone(tip,0,tip,c+axis*(r-tip),axis)]
 elif mode=='loft':
  w=cq.Wire.makeCircle(r,c,axis);v=cq.Vertex.makeVertex(c.x,c.y,c.z+r);mk=BRepOffsetAPI_ThruSections(True,True,1e-7);mk.AddWire(w.wrapped);mk.AddVertex(v.wrapped);mk.Build();assert mk.IsDone();parts=[cq.Shape.cast(mk.Shape())]
 else:raise ValueError(mode)
 return valid(fuse(a,*parts))

def main():
 p=Battery();h=Hardware();base=load(R/'battery-without-original-insert-local.step');old=load(R/'battery-m4-new-tool-local.step');root=C/'proof-16.5/narrow36';rawcenter=load(root/'center-stock.step');route=load(C/'shared-route/shared-center-route.step');reset=load(P/'out-latch/reset-unblended.step');power=load('../center-power/out/power-tool-positioned.step');front=load(P/'out-latch/original-front-insert-benchmark.step');o=Path('out-alt');o.mkdir(exist_ok=True);rows=[]
 for mode in ['reverse','height-0.2','loft','height-0.8','height-0.05']:
  print('START',mode,flush=True)
  try:
   rr=alt_rear(p,h,mode);b=valid(fuse(base,rr));x,y=cut(old,b),cut(b,old);d=dict(label=mode,old_minus_new_mm3=x.Volume(),new_minus_old_mm3=y.Volume(),valid=x.isValid() and y.isValid(),cone_faces=sum(f.geomType()=='CONE' for f in b.Faces()),spline_faces=sum(f.geomType()=='BSPLINE' for f in b.Faces()));print(d,flush=True);assert d['valid'] and max(x.Volume(),y.Volume())<.001
   w=positioned(b,p);cq.exporters.export(w,str(o/(mode+'-world-tool.step')));center=rawcenter
   for t in [w,reset,power,front,route]:center=valid(cut(center,t))
   cq.exporters.export(center,str(o/(mode+'-compact-center.step')));f=o/(mode+'-compact-center-RAW.stl');center.exportStl(str(f),.025,.1,relative=False);run=subprocess.run([sys.executable,'audit_raw_stl.py',str(f)],capture_output=True,text=True);(o/(mode+'-strict.log')).write_text(run.stdout+run.stderr);d['raw_strict_pass']=run.returncode==0;rows.append(d);print(run.stdout,flush=True);(o/'equivalence-alternate-trials.json').write_text(json.dumps(rows,indent=2))
   if run.returncode==0:break
  except Exception as e:print('BLOCKED',mode,repr(e),flush=True);rows.append(dict(label=mode,error=repr(e)));(o/'equivalence-alternate-trials.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
