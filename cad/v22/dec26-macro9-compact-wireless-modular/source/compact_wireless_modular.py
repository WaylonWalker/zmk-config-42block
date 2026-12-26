"""Compact wireless true modular native shape candidate.
No full V9a cutter translated into battery: upper key slab is independently
native stock at original local Z0; lower open-top electronics module cut
from fresh stock. No imported old donor shape. Assembly support and actual
screw/insert/connector installation gates remain separate."""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from raw_mesh_audit_vector import audit
R=Path('..');O=R/'macro9/compact-native/wireless-modular';O.mkdir(exist_ok=True);C=R/'center-battery-m4-successor/out-measured-battery';B=Path('power-harness/reference13');V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
def box(x,y,z,w,d,h):return cq.Solid.makeBox(w,d,h,V(x,y,z))
def center(q,x,y,z):
 b=q.BoundingBox();return q.translate((x-(b.xmin+b.xmax)/2,y-(b.ymin+b.ymax)/2,z-b.zmin))
def emit(q,stem,print_orientation=False):
 cq.exporters.export(q,str(O/(stem+'.step')))
 m=q.translate((0,0,-q.BoundingBox().zmin))if print_orientation else q
 m.exportStl(str(O/(stem+'.stl')),.025,.1);return audit(O/(stem+'.stl'))
z=11.;w=92.;d=84.;keyx=9.;ks=[(x,y)for y in (-19,0,19)for x in (-10,9,28)];mounts=[(-38,34),(38,34),(-10,-35),(38,-34)]
# Source key stock original floor in own local coords, not full combined
# stock with overlong tool extending beneath the assembly interface.
top=rounded(w,d,5,0,18,0,0);well=rounded(60,60,3,10.1,8.9,9,0);top=valid(cut(top,well),'source compact native key stock and well');neg=ld(R/'negative-refinement/v9-final-checkpoint/negative-0.05.step');nn=[neg.translate((x,y,0))for x,y in ks]
for j in range(3):top=valid(cut(top,*nn[3*j:3*j+3]),'actual nine native key cuts');print('module keys row',j+1,flush=True)
mark=cq.Compound.makeCompound([cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in ks]);vv=[q.Volume()for q in intersect(top,mark).Solids()];assert len(vv)==9 and max(abs(v-math.pi*.025**2*.5)for v in vv)<1e-10
# Move the finished independent key slab, not its raw cutter, to assembly Z11.
top=top.translate((0,0,z));base=rounded(w,d,5,0,z,0,0)
# Lower electronics base opens at both bottom and top; the 11mm-deep physical
# cavity has a wider upper rebate at z9.5. Native barrier removable downward/
# upward only after upper key slab detached; electrical shield validation pending.
pack= center(ld(C/'pack-local.step'),9,0,.4);guard=center(ld(C/'clearance-local.step'),9,0,.4);terminal=ld(C/'terminal_guard-local.step').translate(pack.Center()-ld(C/'pack-local.step').Center())
packvoid=box(-8,-24,-.1,34,48,11.2);rebate=box(-9,-25,9.5,36,50,1.6);barrier=box(-8.8,-24.8,9.6,35.6,49.6,1.0)
bay=box(-44,-42,-.1,22,39,14.1);base=valid(cut(base,packvoid,rebate,bay),'open bottom+top native battery and controller base');top=valid(cut(top,bay),'source native upper slab side bay');
r={'scope':'actual source-native compact separate upper MX module and lower electronics base; barrier mechanical envelope, no purchased electrical or final mounts certification','body_external_mm':[w,d,29.0],'assembled_with_optional_2mm_cover_mm':[w,d,31.0],'upper_module_bottom_world_z':z,'all9_marker_volumes_mm3':vv,'candidate_mounts':[],'native_static':{k:overlap(a,b)for k,a,b in [('top/base',top,base),('top/pack',top,pack),('top/noncompression',top,guard),('top/terminal_guard',top,terminal),('base/pack',base,pack),('base/noncompression',base,guard),('base/terminal_guard',base,terminal),('barrier/pack',barrier,pack),('barrier/noncompression',barrier,guard),('barrier/terminal_guard',barrier,terminal),('barrier/base',barrier,base),('barrier/top',barrier,top),('barrier/controller_bay',barrier,bay)]}}
for x,y in mounts:
 # Full stock witness of a 12mm-diameter structural envelope in lower part
 # and upper insert station, before any actual screw feature is accepted.
 bg=cq.Solid.makeCylinder(6,11,V(x,y,0));tg=cq.Solid.makeCylinder(6,6.5,V(x,y,z));r['candidate_mounts'].append({'xy':[x,y],'base_stock_missing_mm3':cut(bg,base).Volume(),'upper_stock_missing_mm3':cut(tg,top).Volume()})
 print('mount',r['candidate_mounts'][-1],flush=True)
r['raw']={}
for stem,q,pr in [('upper-key-module',top,True),('lower-electronics-base',base,True),('nonconductive-barrier-envelope',barrier,True),('measured-pack',pack,False),('measured-pack-clearance',guard,False),('measured-terminal-guard',terminal,False)]:
 r['raw'][stem]=emit(q,stem,pr);print(stem,r['raw'][stem],flush=True)
(O/'modular-native-fit-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
