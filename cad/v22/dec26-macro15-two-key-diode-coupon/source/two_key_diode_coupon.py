"""Two-key current Macro15 exact source V9a / row-column / diode physical fit coupon.
The frozen negative and topology marker never changed. Isolated native stock
recreates actual keywell floor and current lower row-mouth/column traces.
Compare against actual generated case local region, not owner reference mesh.
"""
from pathlib import Path
import argparse,sys,json,math,hashlib
import cadquery as cq
V=cq.Vector
def main():
 a=argparse.ArgumentParser();a.add_argument('--macro-source',type=Path,required=True);a.add_argument('--actual-case',type=Path,required=True);a.add_argument('--output',type=Path,required=True);x=a.parse_args();src=x.macro_source.resolve();sys.path.insert(0,str(src));sys.path.insert(0,str(src/'hardware'))
 from narrow_merged import Narrow,col_guide,narrow_row,narrow_branch,cut,intersect,overlap
 from native_row_mouth_relief import row_relief,branch_relief
 from assemble_negative_v9 import build as native_negative
 from raw_mesh_audit_vector import audit
 p=Narrow();D=x.output.resolve();D.mkdir(parents=True,exist_ok=True);keys=[(0.,-8.),(0.,11.)];body=cq.Solid.makeBox(26,53,10.1,V(-13,-25,0));assert body.isValid();n=native_negative(marker_diameter=.05);assert n.isValid() and len(n.Solids())==1;steps=[]
 def removal(name,tool):
  nonlocal body
  v=body.Volume();r=cut(body,tool);assert r.isValid() and len(r.Solids())==1,name;steps.append(dict(name=name,removed_mm3=v-r.Volume(),valid=True));body=r;print(steps[-1],flush=True)
 for xx,y in keys:removal('native full V9a key',n.translate((xx,y,0)))
 removal('source current column guide',col_guide(0,p))
 for xx,y in keys:
  removal('source current row trace',narrow_row(y,p));removal('source current branch',narrow_branch(xx,y,p));removal('source lower-only row mouth',row_relief(y,p));removal('source lower-only branch mouth',branch_relief(xx,y,p))
 marks=[cq.Solid.makeCylinder(.025,.5,V(xx-.635,y+3.81,2.2))for xx,y in keys]
 m=[overlap(body,w)for w in marks];expected=math.pi*.025**2*.5;assert all(abs(z-expected)<1e-10 for z in m)
 # Local physical 0.8mm nominal guards, same source matrix levels. Row
 # horizontal and column vertical overlap in XY, but separated in Z.
 col=cq.Solid.makeCylinder(.4,50,V(-6.9,-23,1.3),V(0,1,0));rows=[cq.Solid.makeCylinder(.4,24,V(-12,y+14,.45),V(1,0,0))for xx,y in keys];br=[cq.Solid.makeCylinder(.4,8.15,V(6.9,y+6,.45),V(0,1,0))for xx,y in keys]
 guards={'col':overlap(body,col),'rows':[overlap(body,g)for g in rows],'branches':[overlap(body,g)for g in br],'row_col':[overlap(col,g)for g in rows]};assert max(guards['col'],*guards['rows'],*guards['branches'],*guards['row_col'])<1e-5,guards
 cover=cq.Solid.makeBox(26,53,2,V(-13,-25,-2));assert cover.isValid();assert overlap(body,cover)<1e-5
 actual=cq.importers.importStep(str(x.actual_case)).val();assert actual.isValid()
 # Actual material comparison confined to central keyfield inside coupon,
 # excludes adjacent cells' omitted geometry. Both shapes are native BRep.
 g=cq.Solid.makeBox(18.4,37.2,10.1,V(-9.2,-17.2,0));orig=intersect(actual,g);new=intersect(body,g);scope=dict(bounds_mm=[-9.2,9.2,-17.2,20.,0.,10.1],actual_missing_mm3=cut(orig,new).Volume(),actual_added_mm3=cut(new,orig).Volume());print('actual local source material comparison',scope,flush=True)
 # If adjacent omitted geometry touches this local region, label difference,
 # do not silently claim identical. The key/route source features remain exact.
 rep=dict(scope='Two-key source V9a/direct matrix local calibration coupon; physical socket/diode/fit and support not verified',dimensions_mm=[26,53,10.1],cover_thickness_mm=2,keys=keys,stock_orientation='base Z0 on build plate; source original same upright print intent',steps=steps,marker_volumes_mm3=m,expected_marker_mm3=expected,actual_wire_guard_overlaps_mm3=guards,actual_case_local_compare=scope,source_case_sha256=hashlib.sha256(x.actual_case.read_bytes()).hexdigest())
 for name,s in [('two-key-matrix-diode-fit-coupon',body),('two-key-flat-cover-clearance-gauge',cover)]:
  f=D/(name+'.step');cq.exporters.export(s,str(f));z=s if name.startswith('two-key-matrix') else s.translate((0,0,2));raw=D/(name+'.stl');z.exportStl(str(raw),.025,.1,relative=False);rep[name+'_raw']=audit(raw);print(name,rep[name+'_raw'],flush=True);assert rep[name+'_raw']['topology_pass']
 (D/'audit.json').write_text(json.dumps(rep,indent=2)+'\n')
 (D/'READ-FIRST.md').write_text('''# Two-key matrix / 1N4148 physical fit calibration
Print the body upright with the original Z=0 underside on the build plate; use the same material/line width/layer as the intended keyboard. The 2mm flat gauge is separately oriented on its own underside. Do not add support until assessing the source support-free features.
1. Fit both MX switches and actual Durock hotswap sockets. Do not remove or enlarge the Ø0.05 mathematical topology marker in CAD.
2. Fit actual 1N4148 axial diode on each socket, stripe/cathode toward row. Check glass body and folded lead/terminal clearance; the exact installed terminal pose remains physically unresolved. Do not carve the prototype before photographing/recording any blockage.
3. Seat 24 GA bare round copper in the native column trace, and independently in both row traces. Keep row/column crossings physically separate. Check continuity only through closed switch plus diode; verify no unintended net short.
4. Place the 2mm flat gauge against the underside; verify no solder, diode or wire protrusion compresses the cover. Report glass diameter/length and close side-on actual terminal position if interference remains.
Engineering calibration only, not released print kit.
''')
if __name__=='__main__':main()
