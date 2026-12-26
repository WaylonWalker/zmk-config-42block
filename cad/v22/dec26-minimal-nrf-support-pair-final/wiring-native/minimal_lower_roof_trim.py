"""Optional minimal lower controller support trimmed to actual native roof-
bearing footprint, actual structural case unchanged. Native actual case
positive thin-band intersection defines support footprint; no original
reference geometry or mesh operations. Conservative prior optional
maximum removal prism remains superset.
"""
import json,math,cadquery as cq
from row_route_native import R,V,load,cut,fuse,intersect,fastover
def trim(base,roof_band,roof_z=8.,gap=.2,rib=1.2,skin=.8,end_inset=1.5):
 z=roof_z-gap;fs=[f for f in roof_band.Faces() if abs(f.BoundingBox().zmin-roof_z)<1e-6 and abs(f.BoundingBox().zmax-roof_z)<1e-6];assert fs
 f=(fs[0] if len(fs)==1 else fuse(fs[0],*fs[1:]).clean().Faces()[0]);assert f.isValid();w=f.outerWire().translate((0,0,-roof_z));holes=[q.translate((0,0,-roof_z)) for q in f.innerWires()]
 prism=cq.Solid.extrudeLinear(w,holes,V(0,0,z));assert prism.isValid();bb=prism.BoundingBox();x0,x1,y0,y1=bb.xmin,bb.xmax,bb.ymin,bb.ymax;pitch=(x1-x0-2*end_inset)/2;xs=[x0+end_inset+i*pitch for i in range(3)];yc=(y0+y1)/2
 mask=[cq.Solid.makeBox(x1-x0+2,y1-y0+2,skin,V(x0-1,y0-1,z-skin))]
 mask += [cq.Solid.makeBox(rib,y1-y0+2,z,V(x-rib/2,y0-1,0)) for x in xs]
 mask += [cq.Solid.makeBox(x1-x0+2,rib,z,V(x0-1,yc-rib/2,0))]
 q=intersect(intersect(base,prism),fuse(mask[0],*mask[1:]));assert q.isValid() and len(q.Solids())==1
 return q,dict(roof_footprint_area_mm2=f.Area(),x_rib_stations=xs,nominal_pitch_mm=pitch,nominal_internal_bridge_mm=pitch-rib,nominal_outer_edge_overhang_mm=end_inset-rib/2,roof_top_skin_mm=skin,rib_width_mm=rib)
if __name__=='__main__':
 out=R/'out';base=load(out/'79-lower-extension-optional-controller-support.step');band=load(out/'lower-support-actual-roof-bearing-band.step');q,meta=trim(base,band);p=load(out/'79-lower-extension-optional-controller-support-continuous-guard.step');r=dict(source='optional lower support rebuilt only inside actual native case roof band footprint',valid=q.isValid(),solids=len(q.Solids()),volume_mm3=q.Volume(),source_envelope_outside_mm3=cut(q,base).Volume(),prior_continuous_prism_outside_mm3=cut(q,p).Volume(),**meta);print(r,flush=True);cq.exporters.export(q,str(out/'79-lower-actual-roof-minimal-support.step'));q.exportStl(str(out/'79-lower-actual-roof-minimal-support.stl'),.025,.1);(out/'79-lower-actual-roof-minimal-support-proof.json').write_text(json.dumps(r,indent=2))
