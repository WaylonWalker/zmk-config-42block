"""Source-native lower molding successor only; no OEM imported shape, no changes to V9a."""
from dataclasses import dataclass
from pathlib import Path
import sys, json, hashlib
import cadquery as cq
HERE=Path(__file__).resolve().parent
V=cq.Vector
@dataclass(frozen=True)
class Pocket:
    # Photo: rectangular stepped surround beside each lower pin. All microdims inferred.
    mouth_x:float=2.65
    mouth_y:float=1.90
    mouth_radius:float=.23
    shoulder_x:float=2.25
    shoulder_y:float=1.55
    shoulder_radius:float=.17
    depth:float=.28
    lead_depth:float=.13
    existing_pin_x:float=1.4
    existing_pin_y:float=1.
def refine(base,p=Pocket(),m=None):
    assert 0<p.lead_depth<p.depth<.5
    assert p.mouth_x>p.shoulder_x>p.existing_pin_x
    assert p.mouth_y>p.shoulder_y>p.existing_pin_y
    z=m.switch_bottom
    def wire(w,h,r,d,x,y):
        return cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((x,y,d))
    tools=[];out=base
    for x,y in (m.pin_a,m.pin_b):
        # Native loft is a shallow drafted entry followed by a flat-bottom recessed shoulder.
        ws=[wire(p.mouth_x,p.mouth_y,p.mouth_radius,z-.07,x,y),
            wire(p.mouth_x,p.mouth_y,p.mouth_radius,z,x,y),
            wire(p.shoulder_x,p.shoulder_y,p.shoulder_radius,z+p.lead_depth,x,y),
            wire(p.shoulder_x,p.shoulder_y,p.shoulder_radius,z+p.depth,x,y)]
        tool=cq.Solid.makeLoft(ws,ruled=True)
        assert tool.isValid() and len(tool.Solids())==1
        assert tool.BoundingBox().zmax < z+m.floor-.2
        out=out.cut(tool).clean()
        assert out.isValid() and len(out.Solids())==1
        tools.append(tool)
    return out,tools
def volume(s):return sum(v.Volume(1e-8) for v in s.Solids())
def audit(cadroot,out):
    sys.path.insert(0,str(cadroot/'dec26-akko-visible-shell-precision'))
    from mx_akko_pro_v3 import build,MeasuredMX
    sys.path.insert(0,str(cadroot/'native-proof-ci'))
    from raw_audit import audit as raw
    sys.path.insert(0,str(cadroot/'dec26-compact-full-source-ci/lower_v9'))
    from assemble_negative_v9 import build as negative
    m=MeasuredMX();parts=build(m);a=parts[0][1]
    assert parts[0][0]=='yellow-bottom-molding'
    b,tools=refine(a,m=m);assert b.isValid()
    n=negative()
    stock=cq.Solid.makeBox(26,26,23,V(-13,-13,0))
    def bounds(s):
        q=s.BoundingBox();return [q.xmin,q.xmax,q.ymin,q.ymax,q.zmin,q.zmax]
    removed=a.cut(b);added=b.cut(a)
    rows=dict(scope='Photo-informed LOWER positive visual only, inferred pocket microdimensions; negative frozen; unresolved physical seat',baseline_source_sha256=hashlib.sha256((cadroot/'dec26-akko-visible-shell-precision/mx_akko_pro_v3.py').read_bytes()).hexdigest(),negative_source_sha256=hashlib.sha256((cadroot/'dec26-compact-full-source-ci/lower_v9/assemble_negative_v9.py').read_bytes()).hexdigest(),old_volume_mm3=volume(a),new_volume_mm3=volume(b),old_bbox=bounds(a),new_bbox=bounds(b),old_faces=len(a.Faces()),new_faces=len(b.Faces()),removed_mm3=volume(removed),added_mm3=volume(added),old_uncut_native_stock_mm3=volume(a.intersect(stock).cut(n)),new_uncut_native_stock_mm3=volume(b.intersect(stock).cut(n)),negative_valid=n.isValid(),negative_volume_mm3=volume(n),other_components_unchanged=[i[0] for i in parts[1:]])
    assert rows['added_mm3']<1e-8 and rows['removed_mm3']>0
    assert max(abs(i-j) for i,j in zip(rows['old_bbox'],rows['new_bbox']))<1e-6
    assert rows['new_uncut_native_stock_mm3']<=rows['old_uncut_native_stock_mm3']+1e-5
    rows['other_intersections']=[]
    for label,q,_ in parts[1:]:
        old=volume(a.intersect(q));new=volume(b.intersect(q))
        assert new<=old+1e-5
        rows['other_intersections'].append(dict(part=label,old=old,new=new))
    rows['stem_travel']=[]
    for t in (0,.4125,.825,1.2375,1.65,2.0625,2.475,2.8875,3.3):
        q=parts[2][1].translate((0,0,-t))
        v=volume(b.intersect(q));assert v<1e-7
        rows['stem_travel'].append(dict(travel=t,lower_overlap_mm3=v))
    variant,_=refine(a,Pocket(depth=.34,lead_depth=.15),m)
    assert variant.isValid() and abs(volume(variant)-volume(b))>.01
    rows['editable_depth_variant_volume_mm3']=volume(variant)
    out.mkdir(exist_ok=True,parents=True)
    for label,s in [('old-lower',a),('new-lower',b),('removed-inferred-pockets',removed)]+[(label,q) for label,q,_ in parts[1:]]:
        cq.exporters.export(s,str(out/(label+'.step')))
        if label.startswith(('new-','old-')):
            cq.exporters.export(s,str(out/(label+'.stl')),tolerance=.022,angularTolerance=.12)
            rows[label+'_raw']=raw(out/(label+'.stl'));assert rows[label+'_raw']['topology_pass']
    (out/'audit.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2),flush=True)
if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve(),HERE/'out')
