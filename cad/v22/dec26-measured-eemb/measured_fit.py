"""Measure static fit against generated native chamber/door; no hardware connection implied."""
from measured_eemb import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
def load(p):return cq.importers.importStep(str(p)).val()
def common(a,b):return a.intersect(b).Volume()
def outside(a,b):return a.cut(b).Volume()
P=Pack();parts=build(P);tool=load('out/battery-without-original-insert-local.step');newtool=load('out/battery-m4-new-tool-local.step');door=load('out-flush-door/door-flush-local.step');old=load('../center-roof-orientation/out/battery-transverse.step')
rep={'fit':[],'nominal_chamber':{'width':32,'length':50,'depth':10,'roof_radius':4},'notes':'Solid vacancy vs original native tool and deliberate M4 tool; static not thermal or electrical certification.'}
for z in [.15,.35,.65,1.0]:
 row={'floor_z':z};dz=z-P.floor_z
 for n in ['pack','clearance','terminal_guard']:
  s=parts[n].translate((0,0,dz));row[n]={'outside_source_vacancy_mm3':outside(s,old),'outside_new_vacancy_mm3':outside(s,newtool),'door_overlap_mm3':common(s,door)}
 rep['fit'].append(row);print(row,flush=True)
# Source cavity extension along +X is the candidate first leg. Nominal wire pair Ø1.0 each (assumption), stow path terminates in cavity; no continuity claim.
# Actual tape corner exits at y−21.75 near +X. Smooth path follows the outer edge and ends just before source extension taper.
pts=[(13,-21.6,3.1),(14.8,-22.2,3.1),(16.9,-21.6,3.1),(17.7,-18.5,3.1),(17.7,-8,3.1),(17.7,3,3.1),(16.8,7,3.1)]
for j,offset in enumerate([-.55,.55]):
 p=[V(x,y,z+offset*1.1) for x,y,z in pts];e=cq.Edge.makeSpline(p);tangent=e.tangentAt(0);prof=cq.Wire.makeCircle(.50,p[0],tangent);w=cq.Wire.assembleEdges([e]);s=cq.Solid.sweep(prof,[],w,True,False);assert s.isValid();cq.exporters.export(s,str(O/f'partial-lead-{j}-local.step'));cq.exporters.export(position(s),str(O/f'partial-lead-{j}-world.step'));rep.setdefault('partial_lead',[]).append({'length_mm':e.Length(),'outside_new_vacancy_mm3':outside(s,newtool),'door_overlap_mm3':common(s,door),'pack_overlap_mm3':common(s,parts['pack'])})
print(rep['partial_lead'],flush=True);(O/'measured-fit.json').write_text(json.dumps(rep,indent=2))
