"""Local native support-intent reset wiring raceway candidate. Native 45°
peaked roof sections connect the source top-open reset holder to the lower
side of actual nRF sled; no reference geometry and no case mutation here.
"""
from pathlib import Path
import sys,json,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
D=Path('power-harness/reference13-harness-v2');R=Path('..');P=Path('narrow-merged/original-plate-recess-successor');C=Path('narrow-merged/complete');V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
def tool():
 def wire(x,y,w,h):
  k=w/2;return cq.Wire.makePolygon([V(x,y-k,-.1),V(x,y+k,-.1),V(x,y+k,h-k),V(x,y,h),V(x,y-k,h-k)],close=True)
 ss=[(-22,-80.5,4.4,2.5),(-19.5,-80.5,4.4,2.5),(-16,-80.5,4.4,5.5),(-10,-80.5,4.4,11.2),(-5,-80.5,4.4,11.2)]
 pp=[valid(cq.Solid.makeLoft([wire(*a),wire(*b)],ruled=True),'native ramp section')for a,b in zip(ss,ss[1:])];return valid(pp[0].fuse(*pp[1:]).clean(),'native reset 45 roof ramp')
if __name__=='__main__':
 t=tool();cq.exporters.export(t,str(D/'reset-wire-source-tool.step'));t.exportStl(str(D/'reset-wire-source-tool.stl'),.025,.1)
 b=ld(D.parent/'reference13-harness/actual-final-power-body-crop.step');actual=intersect(b,t);p={'pack':ld(C/'measured-pack-REVIEW.step'),'pack-clearance':ld(C/'measured-clearance-REVIEW.step'),'door':ld(P/'battery-door.step'),'cover':ld(P/'bottom-cover.step'),'M4':ld(P/'all-five-common-SHCS.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step'),'nrf-holder':ld(D.parent/'macro-nrf-holder.step')}
 r={'scope':'candidate local reset wire opening in actual existing native power body; actual positive reset terminals unconfirmed','native_tool_valid':t.isValid(),'actual_removed_mm3':actual.Volume(),'actual_removed_bbox':bbox(actual),'actual_removed_positive_guards':{k:overlap(actual,q)for k,q in p.items()},'mount_guards':[overlap(actual,cylinder(6,12,x,y,0))for x,y in mounts(Narrow())],'wire_residual':{}}
 for n in ['reset-RST','reset-GND']:
  g=ld(D/f'{n}-guard.step');rem=cut(intersect(b,g),t);r['wire_residual'][n]=rem.Volume();print('residual',n,rem.Volume(),[(a.Volume(),bbox(a))for a in rem.Solids()if a.Volume()>1e-7],flush=True)
 print(r,flush=True);(D/'reset-relief-candidate-audit.json').write_text(json.dumps(r,indent=2))
