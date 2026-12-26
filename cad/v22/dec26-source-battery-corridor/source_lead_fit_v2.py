"""Physical flip of measured source battery to align tape front-right with
original authored connector. Native insulated pair path through actual source
connector/curved sweep; no original geometry, connector identity, polarity or
complete electrical wiring claim. Tangent Bezier lead into exact source curve.
"""
from source_battery_corridor import *
import numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.gp import gp_Pnt,gp_Vec
import sys
R=Path('..');B=R/'center-battery-m4-successor';sys.path.insert(0,str((R/'porta-geometry/lower-v9a').resolve()));from serial_ops import cut,intersect,fuse
def load(p):return cq.importers.importStep(str(p)).val()
def flip(q):return q.rotate((0,0,3.58),(1,0,3.58),180).rotate((0,0,0),(0,0,1),-90).translate((0,25,1))
p=Source();pack=flip(load(B/'out-measured-battery/pack-local.step'));foil=flip(load(B/'out-measured-battery/foil-local.step'));tape=flip(load(B/'out-measured-battery/tape-local.step'));guard=load(B/'out-measured-battery/clearance-world.step');door=load(B/'out-flush-door/door-flush-world.step');vac=valid(fuse(load(R/'battery-cone-native-equivalent/out-flat/battery-m4-roof-flat-world.step'),load(O/'source-battery-corridor-full.step')),'native battery cavity + source connector and sweeps')
for n,s in [('flipped-pack-world',pack),('flipped-foil-world',foil),('flipped-tape-world',tape)]:cq.exporters.export(s,str(O/(n+'.step')))
rep={'status':'physical battery flip, not mirror of electronics, chosen to align source front-right connector entry. Native partial pair reaches authored Sweep10 end, no electrical/polarity/cable product claim. Actual connector dimensions ambiguous; source collar designed 7x5.5 and 6x4.5, conservative detached envelope may not fit','pack_outside_native_union_mm3':cut(pack,vac).Volume(),'guard_outside_native_union_mm3':cut(guard,vac).Volume(),'door_pack_overlap_mm3':intersect(door,pack).Volume(),'wire':[]};print(rep,flush=True)
path0=path(p);t=path0.tangentAt(0);pair=[];gg=[]
def bend(e):
 a=BRepAdaptor_Curve(e.wrapped);out=[]
 for u in np.linspace(a.FirstParameter()+1e-5,a.LastParameter()-1e-5,200):
  q=gp_Pnt();d=gp_Vec();dd=gp_Vec();a.D2(float(u),q,d,dd);out.append(d.Crossed(dd).Magnitude()/max(1e-12,d.Magnitude()**3))
 return 1/max(max(out),1e-12)
for i,zoff in enumerate([-.7,.7]):
 # Physical flip maintains tape corner +Xlocal => front-facing world y≈12, now right end x≈21.6.
 end=path0.startPoint()+V(0,0,zoff);start=V(21.4,12,p.conn_z+zoff);h0=start+V(0,-5,0);h1=end-t*5
 lead=cq.Edge.makeBezier([start,h0,h1,end]);e=path0.translate((0,0,zoff));w=cq.Wire.assembleEdges([lead,e]);assert w.isValid()
 def swept(r):
  q=cq.Wire.makeCircle(r,start,lead.tangentAt(0));return valid(cq.Solid.sweep(q,[],w,True,False),'native actual source-path cable envelope')
 s=swept(.5);g=swept(.65);pair.append(s);gg.append(g);r={'i':i,'length_mm':w.Length(),'min_bend_radius_sampled_mm':min(bend(lead),bend(e)),'guard_outside_source_union_mm3':cut(g,vac).Volume(),'foil_overlap_mm3':intersect(g,foil).Volume(),'tape_termination_overlap_mm3':intersect(g,tape).Volume(),'door_overlap_mm3':intersect(g,door).Volume(),'wire_to_pack_overlap_mm3':intersect(s,pack).Volume()};rep['wire'].append(r);print(r,flush=True);cq.exporters.export(s,str(O/f'source-lead-v2-{i}-world.step'));cq.exporters.export(g,str(O/f'source-lead-v2-guard-{i}-world.step'))
rep['pair_overlap_mm3']=intersect(pair[0],pair[1]).Volume();rep['guard_pair_overlap_mm3']=intersect(gg[0],gg[1]).Volume();rep['remaining_before_actual_plug_and_strain_relief_mm']=78.04-max(r['length_mm']for r in rep['wire']);print(rep,flush=True);(O/'source-lead-v2-flipped-pack-fit.json').write_text(json.dumps(rep,indent=2))
