"""Actual native old vs lower-open row raceway access coupon, no MX geometry.
Compare real insulated wire insertion and support-off print on chosen material.
"""
from native_row_mouth_relief import *
from raw_mesh_audit_vector import audit
D=Path('row-mouth-fit-coupon');D.mkdir(exist_ok=True);p=Narrow();yy=6.;o=narrow_row(-8,p).translate((0,-yy,0));n=row_relief(-8,p).translate((0,-yy,0));stock=rounded(20,8,.6,0,3,0,0);old=valid(cut(stock,o),'actual old route coupon');new=valid(cut(stock,o,n),'actual new open mouth route coupon');r={'status':'actual isolated native old/current source row access comparison, no physical wire fit claim','old_mouth_mm':2*math.sqrt(1-.9**2),'new_mouth_mm':1.6,'material_removed_mm3':old.Volume()-new.Volume(),'actual_added_cut_bbox':bbox(cut(old,new))}
for lab,s in [('old-0p87-mouth',old),('new-1p6-mouth',new)]:
 cq.exporters.export(s,str(D/(lab+'.step')));f=D/(lab+'-PRINT-REVIEW.stl');s.exportStl(str(f),.015,.08);r[lab]=audit(f);assert r[lab]['topology_pass']
(D/'audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
