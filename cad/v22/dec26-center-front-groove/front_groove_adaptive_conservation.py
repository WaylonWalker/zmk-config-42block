"""Actual native source Boolean adaptive mass conservation on complex spline/fillet
surfaces, no mesh edits or original reference. Compare source common to removed.
"""
import cadquery as cq,json,sys
from pathlib import Path
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
R=Path('..');O=Path('out');sys.path.insert(0,str((R/'porta-geometry/lower-v9a').resolve()));from serial_ops import intersect,cut
def ld(p):return cq.importers.importStep(str(p)).val()
def vol(s,eps):p=GProp_GProps();e=BRepGProp.VolumeProperties_s(s.wrapped,p,eps,True,False);return {'mass_mm3':p.Mass(),'estimated_relative_error':e}
b=ld(O/'center-source-corridor-review.step');a=ld(O/'center-battery-front-groove-review.step');t=ld(O/'front-groove-center-tool.step');r={}
for e in [1e-6,1e-8]:
 x=vol(b,e);y=vol(a,e);r[str(e)]={'before':x,'after':y,'adaptive_removed_mm3':x['mass_mm3']-y['mass_mm3']};print('adaptive',e,r[str(e)],flush=True)
q=intersect(b,t);assert q.isValid();res=intersect(a,t);r['common_valid']=q.isValid();r['residual_valid']=res.isValid();r['residual_mm3']=res.Volume();print('actual residual',r['residual_mm3'],flush=True)
for e in [1e-6,1e-8]:
 z=vol(q,e);row=r[str(e)];row['actual_native_common']=z;row['conservation_difference_mm3']=row['adaptive_removed_mm3']-z['mass_mm3'];print('conservation',e,row,flush=True)
(O/'front-groove-adaptive-conservation.json').write_text(json.dumps(r,indent=2))
