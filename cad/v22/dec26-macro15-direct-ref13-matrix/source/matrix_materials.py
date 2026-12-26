"""Actual owner-confirmed wire types on existing source-native route centerlines.
24 GA bare copper nominal .511 mm; 30 AWG silicone jumper core nominal .255 mm,
assumed finished OD .7 (actual caliper still needs zeroing). Entire path remains
inside previously tested .8 mechanical guard. Splices need independent fit.
"""
from pathlib import Path
import argparse,json,hashlib,math,cadquery as cq
from matrix_native_witness import V,native_path,sweep,valid,overlap
from matrix_ref13_witness import PADS,circuits
from diode_1n4148_native import Diode,parts as diode_parts
BARE_D=.127*92**((36-24)/39)
FLEX_CORE_D=.127*92**((36-30)/39)
FLEX_OD=.7
SPLICE_OD=.9
def ordered(w):
 es=w.Edges()
 for a,b in zip(es,es[1:]):assert (a.endPoint()-b.startPoint()).Length<1e-6
 return es
def bbox_meta(s):
 b=s.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def main():
 a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);x=a.parse_args();d=x.output;d.mkdir(parents=True,exist_ok=True);report=dict(scope='Source-native split material guide: confirmed actual wire types, silicone OD assumed, measured CAD centerline not physical cut length',bare_material='Craftwire USA 24 GA round 99.9% pure dead-soft copper',bare_nominal_diameter_mm=BARE_D,flex_material='BNTECHGO super flexible silicone 30 AWG',flex_core_nominal_diameter_mm=FLEX_CORE_D,flex_assumed_od_mm=FLEX_OD,splice_guard_assumed_od_mm=SPLICE_OD,wires={})
 splices={};bare={};flex={}
 for n,pts,br,bend in circuits():
  w,rs=native_path(pts,bend);es=ordered(w);idx=4 if n.startswith('row') else 2
  wa=cq.Wire.assembleEdges(es[:idx]);wb=cq.Wire.assembleEdges(es[idx:]);assert wa.isValid() and wb.isValid();pt=es[idx-1].endPoint();tan=es[idx-1].tangentAt(1.0);tan=tan.normalized()
  # Actual source path split after transition into the roomy deep manifold.
  # Sleeve/solder local mechanical guard extends .6mm each side of splice.
  s=valid(cq.Solid.makeCylinder(SPLICE_OD/2,1.2,pt-tan*.6,tan))
  a=sweep(wa,BARE_D/2);b=sweep(wb,FLEX_OD/2)
  assert abs(wa.Length()+wb.Length()-w.Length())<1e-7
  splices[n]=s;bare[n]=a;flex[n]=b
  r=dict(pad=PADS[n][0],actual_bare_centerline_mm=wa.Length(),actual_flexible_centerline_mm=wb.Length(),splice_point_mm=tuple(pt),splice_guard_bounds_mm=bbox_meta(s),total_centerline_mm=w.Length(),diode_lead_note='Separate glass diode + formed leads connect each row (not a direct copper branch)' if n.startswith('row') else 'Direct bare copper terminal taps, physical solder pose unverified')
  report['wires'][n]=r;print(n,r,flush=True)
  for key,q in [('bare-copper',a),('flex-jumper',b),('splice-guard',s)]:
   cq.exporters.export(q,str(d/f'{n}-{key}.step'));q.exportStl(str(d/f'{n}-{key}.stl'),.025,.1,relative=False)
 report['splice_pairwise']={n+' / '+k:overlap(s,t)for i,(n,s)in enumerate(splices.items())for k,t in list(splices.items())[i+1:]}
 (d/'matrix-materials-manifest.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
