"""Replay initial conceptual top source-mask vs actual owner diagnostic."""
import argparse,json,pathlib,cadquery as cq
A=argparse.ArgumentParser();A.add_argument('proof',type=pathlib.Path);d=A.parse_args().proof;V=cq.Vector
def box(x,X,y,Y,z,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,V(x,y,z))
def v(q):return sum(x.Volume(1e-8)for x in q.Solids())
r=[]
for i in range(2):
 a=cq.importers.importStep(str(d/f'station-{i}-concept-upper-source-center.step')).val();b=cq.importers.importStep(str(d/f'station-{i}-concept-upper-source-side.step')).val()
 oldc=box(-22.5,3.95,-9,9,22.99,23);olds=box(4.05,12,-9,9,22.99,23)
 ac=a.intersect(box(-23,13,-9,9,22.99,23)).clean();bc=b.intersect(box(-23,13,-9,9,22.99,23)).clean()
 miss=oldc.cut(ac).clean();extra=ac.cut(oldc).clean();ms=olds.cut(bc).clean();es=bc.cut(olds).clean()
 q={'station':i,'center_top_source_missing_mm3':v(miss),'center_top_extra_mm3':v(extra),'side_top_source_missing_mm3':v(ms),'side_top_extra_mm3':v(es),'top_slab_thickness_mm':.01,'scope':'conceptual rectangular top owner only (not actual source cap material); confirms native old receiver remnant, not full exterior release'}
 r.append(q)
 if miss.isValid()and v(miss)>0:cq.exporters.export(miss,str(d/f'station-{i}-concept-top-missing.step'))
(d/'concept-owner-top-slit-audit.json').write_text(json.dumps(r,indent=2))
