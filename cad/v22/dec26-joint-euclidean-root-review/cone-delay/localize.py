"""Read-only native 2D section diagnostic of three saved center layer failures.
No solid model generation or edits; exact section face offsets reproduce original screen."""
from pathlib import Path
import argparse,json,math
import cadquery as cq
from cadquery import Vector as V
A=argparse.ArgumentParser();A.add_argument('--proof',type=Path,required=True);A.add_argument('--out',type=Path,required=True);a=A.parse_args();d=a.proof.resolve();o=a.out.resolve();o.mkdir(parents=True,exist_ok=True)
R=json.loads((d/'auxiliary-correction-audit.json').read_text());S=json.loads((d/'staged-root-audit.json').read_text())
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def bbox(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def section(q,z):
 return [f for f in cq.Workplane(obj=q).section(z).val().Faces()if f.Area()>1e-10]
def buffer_face(f,dist):
 out=[]
 inner=[]
 for w in f.innerWires():inner+=w.offset2D(-dist,kind='arc')
 for w in f.outerWire().offset2D(dist,kind='arc'):
  q=cq.Face.makeFromWires(w,inner);assert q.isValid();out.append(q)
 return out
def area(q):return sum(f.Area()for f in q.Faces())
def section_face_data(q):
 return [{'area_mm2':f.Area(),'bbox_mm':bbox(f),'center_mm':f.Center().toTuple(),'types':[e.geomType()for e in f.Edges()],'vertices':[v.Center().toTuple()for v in f.Vertices()]}for f in q if f.Area()>1e-10]
rows=[]
for i in range(2):
 Q=load(f'station-{i}-concept-corrected-center');Side=load(f'station-{i}-concept-corrected-side')
 Rec=load(f'station-{i}-corrected-receiver');Aux=load(f'station-{i}-corrected-aux-positive')
 st=S['selected_transition']['stations'][i];cy=st['hip_cy_local'];w=st['plateau_halfwidth_mm'];wcut=w+.1*math.sqrt(2)
 for r in R['attempts'][i]['center_native_section_growth']:
  if r['new_area_beyond45_mm2']<1e-7:continue
  z=r['z'];dz=r['layer_height'];prev=section(Q,z-dz);cur=section(Q,z);old=[f.translate((0,0,dz))for f in prev];buf=[q for f in old for q in buffer_face(f,dz)]
  missing=[]
  for f in cur:
   q=f
   for b in buf:q=q.cut(b).clean();assert q.isValid()
   missing+=q.Faces()
  data=section_face_data(missing)
  # The bounding bands are dimensional exact source parameters of receiver
  # strip and staged root cut, not guesses. Native sections are read-only.
  xcut=min(3.95,max(-.05,-.05+z-15))
  wcutnow=wcut if z<=19 else max(0,wcut-(z-19))
  # Actual upper auxiliary and receiver sections at failed plane (if any).
  row={'station':i,'z_mm':z,'prior_z_mm':z-dz,'layer_height_mm':dz,'source_saved_unsupported_area_mm2':r['new_area_beyond45_mm2'],'replayed_unsupported_area_mm2':sum(x['area_mm2']for x in data),'unsupported_faces':data,'root_cut_X_boundary_mm':xcut,'root_cut_hip_Y_band_mm':[cy-wcutnow,cy+wcutnow],'native_receiver_section':section_face_data(section(Rec,z)),'native_aux_section':section_face_data(section(Aux,z)),'center_section_count_prior':len(prev),'center_section_count_current':len(cur),'center_current_section':section_face_data(cur),'center_previous_section':section_face_data(prev)}
  rows.append(row);print('FAIL',i,z,'areas',row['replayed_unsupported_area_mm2'],'bbox',[(x['area_mm2'],x['bbox_mm'])for x in data],'root',xcut,row['root_cut_hip_Y_band_mm'],flush=True)
  cq.exporters.export(cq.Compound.makeCompound(missing),str(o/f'station-{i}-z{z:.2f}-unsupported-section.step'))
(o/'section-localization.json').write_text(json.dumps({'scope':'light read-only native exact saved 2D sections; no geometry edit or new model','rows':rows},indent=2))
