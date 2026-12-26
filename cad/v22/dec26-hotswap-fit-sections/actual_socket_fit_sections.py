'''Read-only actual source negative vs V9a, actual detailed positive, exact native slab section visualization. No cutter or source case modifications or inferred removal.'''
from pathlib import Path
import cadquery as cq,json
R=Path(__file__).resolve().parent;S=R.parent;P=R/'out/socket-fit-sections';P.mkdir(exist_ok=True,parents=True);V=cq.Vector
load=lambda q:cq.importers.importStep(str(q)).val();v=lambda q:sum(x.Volume(1e-8) for x in q.Solids());ref=load(S/'negative-refinement/key-tool-hot-swap.step');nat=load(S/'negative-refinement/v9-final-checkpoint/negative-0.05.step');src=R/'out/socket-detail-v2';parts=[load(p).translate((0,0,1.52)) for p in sorted(src.glob('*.step')) if '-material-' not in p.name];positive=cq.Compound.makeCompound(parts);rows=[]
for name,neg in [('original',ref),('native',nat)]:
 for z in (1.0,2.8):
  slab=cq.Solid.makeBox(22,14,.08,V(-11,-3,z-.04));material=slab.cut(neg);pos=positive.intersect(slab);common=material.intersect(pos);available=pos.cut(material)
  r=dict(source=name,z_mm=z,slab_thickness=.08,case_material_valid=material.isValid(),positive_section_valid=pos.isValid(),actual_common_valid=common.isValid(),overlap_section_area_equiv_mm2=v(common)/.08,available_positive_area_equiv_mm2=v(available)/.08)
  rows.append(r);print(r,flush=True)
  # Separate actual native geometry, only rendering Z-explode so red overlap not hidden by coplanar top faces.
  files=[]
  for label,s,rgb,d in [('case',material,(155,172,181),0),('positive',available,(57,78,92),.10),('overlap',common,(209,81,64),.20)]:
   if not s.Solids():continue
   q=P/f'{name}-{z}-{label}.stl';cq.exporters.export(s,str(q),tolerance=.025,angularTolerance=.12);files.append(' '.join(map(str,[q,*rgb,0,0,d,0])))
  (P/f'{name}-{z}.txt').write_text('\n'.join(files)+'\n')
(P/'sections-report.json').write_text(json.dumps(dict(scope='read-only exact native slabs 0.08mm, real material intersection, pin-up positive ring top2.95 from source contact relief; no inferred removal',rows=rows),indent=2))
