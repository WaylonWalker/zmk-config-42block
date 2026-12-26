"""Measured M4 × 6 heat-set insert, separate hardware component only.
The photo-constrained dimensional envelope is the only collision guard.
Knurl geometry is a deliberately indicative BRep, not a recovered exact thread.
Part coordinate: z=0 screw-entry/setting-face, +Z inward toward smooth lead.
All length units mm; no imported meshes/photos or modified coupon geometry.
"""
from dataclasses import dataclass, asdict
from pathlib import Path
import argparse, math, json, hashlib
import cadquery as cq
V=cq.Vector
@dataclass(frozen=True)
class MeasuredInsert:
    length:float=6.00
    max_od:float=6.01
    other_band_od:float=5.87
    lead_od:float=5.16
    # Probable 4.44mm total patterned span and 1.85 first band.
    # Partial reading 1.55 and 3.24 not forced to match uncertain endpoints.
    patterned_span:float=4.44
    first_band:float=1.85
    separator:float=.45              # illustrative, unmeasured
    separator_od:float=5.16          # illustrative, unmeasured
    tooth_count:int=12                # illustrative, NOT counted from photo
    tooth_depth:float=.24             # radial, illustrative
    tooth_twist_deg:float=28          # per-band signed angle, illustrative
    first_band_phase_deg:float=0.
    second_band_phase_deg:float=0.
    crest_fraction:float=.20
    loft_intervals:int=3
    minor_read:float=3.39             # indicative ID; calipers cannot certify pitch/form
    entry_read:float=4.24             # indicative ID; depth and angle not measured
    entry_relief_depth:float=.425     # hypothetical 45 degree entry only
    @property
    def lead_length(self): return self.length-self.patterned_span
    @property
    def second_band(self): return self.patterned_span-self.first_band-self.separator
    def validate(self):
        assert 0<self.first_band<self.patterned_span<self.length
        assert self.separator>0 and self.second_band>0
        assert self.max_od>=self.other_band_od>=self.lead_od>self.entry_read>self.minor_read>0
        assert self.max_od>=self.separator_od>self.minor_read
        assert self.tooth_count>=6 and self.tooth_count%4==0 and self.loft_intervals>=1
        assert 0<self.crest_fraction<.5 and 0<self.tooth_depth<self.other_band_od/2-self.entry_read/2
        assert 0<self.entry_relief_depth<self.first_band

def cylinder(r,z0,z1):
    return cq.Solid.makeCylinder(r,z1-z0,V(0,0,z0))

def valid(q):
    assert q.isValid() and len(q.Solids())==1
    return q

def envelope(p=MeasuredInsert()):
    """Full observed max diameter and overall length; not manufacturing tolerance."""
    p.validate()
    return cylinder(p.max_od/2,0,p.length)

def band_wire(p,r,z,angle):
    pts=[]; pitch=2*math.pi/p.tooth_count;phase=math.radians(angle)
    # Flat crests, broad valleys, one repeating profile. All vertices <= peak OD.
    for i in range(p.tooth_count):
        for frac,rr in [(-.5,p.tooth_depth),(-p.crest_fraction/2,0),(p.crest_fraction/2,0),(.5-.06,p.tooth_depth)]:
            theta=phase+(i+frac)*pitch
            pts.append(V((r-rr)*math.cos(theta),(r-rr)*math.sin(theta),z))
    return cq.Wire.makePolygon(pts+[pts[0]])

def knurl_band(p,r,z0,z1,phase,twist):
    wires=[band_wire(p,r,z0+(z1-z0)*i/p.loft_intervals,phase+twist*i/p.loft_intervals)
           for i in range(p.loft_intervals+1)]
    return valid(cq.Solid.makeLoft(wires,ruled=True))

def visual(p=MeasuredInsert()):
    """Native two-band BRep, opposite-handed indicator knurls, smooth through bore."""
    p.validate()
    first=knurl_band(p,p.max_od/2,0,p.first_band,p.first_band_phase_deg,p.tooth_twist_deg)
    second=knurl_band(p,p.other_band_od/2,p.first_band+p.separator,p.patterned_span,p.second_band_phase_deg,-p.tooth_twist_deg)
    # A continuous native cylindrical core joins the bands and smooth lead.
    core=cylinder(min(p.lead_od,p.separator_od)/2,0,p.length)
    sep=cylinder(p.separator_od/2,p.first_band,p.first_band+p.separator)
    lead=cylinder(p.lead_od/2,p.patterned_span,p.length)
    outer=valid(core.fuse(first,second,sep,lead).clean())
    cutter=cylinder(p.minor_read/2,-.05,p.length+.05)
    # Illustrative chamfer only. No internal helical/threaded geometry claimed.
    cone=cq.Solid.makeCone(p.entry_read/2,p.minor_read/2,p.entry_relief_depth,V(0,0,0))
    return valid(outer.cut(cutter,cone).clean())

def placed(q,setting_face,axis):
    """Orient +Z into actual pilot, setting face maps to local origin."""
    n=axis.normalized();up=V(0,0,1);a=up.getAngle(n)
    if abs(a)>1e-9:
        v=up.cross(n);v=V(1,0,0) if v.Length<1e-9 else v
        q=q.rotate((0,0,0),v,math.degrees(a))
    return q.translate(setting_face)

def vol(q):return sum(s.Volume(1e-7) for s in q.Solids())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()

def generate(out):
    p=MeasuredInsert();out.mkdir(parents=True,exist_ok=True)
    e=envelope(p);v=visual(p)
    # Exact containment; if geometric kernel reports any escape larger than numerical noise, fail.
    outside=vol(v.cut(e));assert outside<1e-5,outside
    # Confirm axial length independently; peak envelope is analytically circular.
    assert abs(v.BoundingBox().zlen-p.length)<1e-5
    native_bounds=[v.BoundingBox().xlen,v.BoundingBox().ylen,v.BoundingBox().zlen]
    files={}
    for k,q in [('measured-maximum-envelope',e),('indicative-knurled-visual',v)]:
        path=out/(k+'.step');mesh=out/(k+'.stl')
        cq.exporters.export(q,str(path));q.exportStl(str(mesh),.015,.1,relative=False)
        files[path.name]=sha(path);files[mesh.name]=sha(mesh)
    report=dict(part='M4 × 6 measured hardware (provisional reference, not printable hardware)',coordinate='z0 setting face; +Z inward',params=asdict(p),second_band_inferred_mm=p.second_band,lead_length_inferred_mm=p.lead_length,envelope_mm3=vol(e),visual_mm3=vol(v),visual_outside_envelope_mm3=outside,visual_bounds=native_bounds,native_valid=True,files=files,scope='Measured high-confidence overall length and maximum observed OD only; two band OD assignments probable; tooth count/depth/twist/phase and separator dimensions illustrative; no true thread, tolerance, or load proof. Do not use the visual as a cutter.')
    (out/'audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
    return e,v,p
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();generate(a.out)
