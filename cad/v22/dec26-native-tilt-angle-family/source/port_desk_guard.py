"""Actual source native wedge vs conservative nominal exterior envelope and desk."""
from build_wedge_family import *
for p in Path('angle-family/out').glob('*/*/preview/wedge-replacement-cover.step'):
 tag,m=p.parts[2:4];small=m=='macro9-wireless';angle=float(tag.split('-')[0]);s=math.sin(math.radians(angle));c=math.cos(math.radians(angle));front=10.5 if tag=='30-raised' else 15 if tag=='45-raised' else 4.5;tz=front-((-42 if small else -91)*s-2*c)
 def rot(q):return q.rotate((0,0,0),(1,0,0),angle).translate((0,0,tz))
 w=ld(p);guards={'USB-proposed-mouth':box(-39.6,-62,-.8,13.2,20,8),'future-right-power-guard':box(46,-8.2,.9,6,16.4,10.2)} if small else {'USB-source-envelope':box(-42.6,-109,-1,13.2,18,8),'power-source-exterior-travel-envelope':box(21.9,-97,.9,16.2,6,10.2)}
 r={'angle_deg':angle,'front_height_mm':front,'scope':'actual independent BRep conservative desk guard; actual purchased plug unmeasured','guards':{k:{'wedge_overlap_mm3':overlap(w,rot(q)),'minimum_desk_clearance_mm':rot(q).BoundingBox().zmin}for k,q in guards.items()}}
 (p.parent/'port-desk-clearance-supplement.json').write_text(json.dumps(r,indent=2));print(tag,m,r['guards'],flush=True)
