"""Optional source-native parametric pictograms (not font fallback).
Matching Jost Bold physical stroke weight; actual analytic polygons/capsule arcs, separate closed BRep color components. Existing text batch untouched."""
from pathlib import Path
import math,json,hashlib,argparse
import cadquery as cq,numpy as np
import native_legend_inlay_cached as native
from legend_audit import mesh_audit,width_screen
from component_stroke_audit import audit as component_stroke
V=cq.Vector;R=Path(__file__).resolve().parent
FONT=R/'jost-native/Jost_700Bold-vector-union.ttf'
SOURCE_FONT_SHA='91be837d35c480fed6cf2eeab95f78f5d868dbce9bdfcbfcc065bd053be47f1b'
DERIVED_FONT_SHA='1389daff567516dab23498702718d8377b13a86c15cc061fb7722b393dc9dd42'
ICONS={'Bksp':'backspace','Backspace':'backspace','Tab':'tab','LAlt':'option','RAlt':'option','L Alt':'option','R Alt':'option','Alt':'option','Esc':'escape','Escape':'escape'}
ORIG_TEXT=native.text_solid
def solid(s,n):assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()));return s
def vol(s):return sum(q.Volume(1e-8)for q in s.Solids())
def poly(pts,z,h):
 w=cq.Wire.makePolygon([V(x,y,z)for x,y in pts],close=True)
 return solid(cq.Solid.extrudeLinear(w,[],V(0,0,h)),'closed analytic polygon')
def inset(pts,d):
 a=np.array(pts,float);u=np.roll(a,-1,axis=0)-a;u/=np.linalg.norm(u,axis=1)[:,None];normal=np.stack([-u[:,1],u[:,0]],axis=1);s=a+normal*d
 out=[]
 for i in range(len(a)):
  j=(i-1)%len(a);t=np.linalg.solve(np.stack([u[j],-u[i]],axis=1),s[i]-s[j])[0];out.append(tuple(s[j]+u[j]*t))
 return out
def capstroke(a,b,d,z,h):
 a,b=np.array(a,float),np.array(b,float);r=d/2;u=b-a;l=np.linalg.norm(u);u/=l;n=np.array([-u[1],u[0]])*r
 t=poly([tuple(a-n),tuple(b-n),tuple(b+n),tuple(a+n)],z,h)
 c=[cq.Solid.makeCylinder(r,h,V(x,y,z))for x,y in (a,b)]
 return solid(t.fuse(*c).clean(),'native analytic round capsule stroke')
def pathstroke(pts,d,z,h):
 s=capstroke(pts[0],pts[1],d,z,h)
 for a,b in zip(pts[1:-1],pts[2:]):s=solid(s.fuse(capstroke(a,b,d,z,h)).clean(),'native connected icon stroke')
 return s
def design(kind,w,stroke,z,h):
 # w is requested physical outline scale; absolute stroke is clamped to printable .66-.82, not scaled down with text.
 d=stroke;t=w/7.2
 def sc(p):return (p[0]*t,p[1]*t)
 def st(pts):return pathstroke([sc(p)for p in pts],d,z,h)
 if kind=='backspace':
  pts=[(-w/2,0),(-w*.22,-w*.31),(w/2,-w*.31),(w/2,w*.31),(-w*.22,w*.31)]
  outline=solid(poly(pts,z,h).cut(poly(inset(pts,d),z-.1,h+.2)).clean(),'native constant inset erase outline')
  a=st([(-.12,-.77),(1.42,.77)]);b=st([(-.12,.77),(1.42,-.77)]);cross=solid(a.fuse(b).clean(),'native erase X')
  parts=[outline,cross]
 elif kind=='tab':
  arrow=st([(-3.1,0),(1.55,0)]).fuse(st([(.2,1.35),(1.55,0),(.2,-1.35)])).clean();arrow=solid(arrow,'native tab arrow')
  bar=st([(3.0,-1.9),(3.0,1.9)])
  parts=[arrow,bar]
 elif kind=='option':
  main=st([(-3.15,1.65),(-1.3,1.65),(1.06,-1.65),(3.1,-1.65)])
  bar=st([(1.02,1.65),(3.1,1.65)])
  parts=[main,bar]
 elif kind=='escape':
  # True circular broken ring and separate NW egress arrow. Gap spans 100 degrees around NW.
  rout=2.55*t;rin=rout-d;ring=cq.Solid.makeCylinder(rout,h,V(0,0,z)).cut(cq.Solid.makeCylinder(rin,h+.2,V(0,0,z-.1))).clean()
  r=w*2;angles=(85,185);wedge=poly([(0,0),*(tuple(r*np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]))for a in angles)],z-.1,h+.2)
  ring=solid(ring.cut(wedge).clean(),'actual broken circle escape contour')
  arrow=st([(.55,-.55),(-2.75,2.75)]).fuse(st([(-2.75,1.15),(-2.75,2.75),(-1.15,2.75)])).clean();arrow=solid(arrow,'actual escape arrow')
  parts=[ring,arrow]
 else:raise ValueError(kind)
 for i,a in enumerate(parts):
  for b in parts[i+1:]:assert vol(a.intersect(b))<1e-8,('icon component overlap',kind)
 q=cq.Compound.makeCompound(parts);assert q.isValid()
 return q
def icon_text(l,cap,p):
 kind=ICONS.get(l.text)
 if not kind:return ORIG_TEXT(l,cap,p)
 w=min(l.max_width*.92,l.size*1.38);d=max(.65,min(.82,l.size*.16));h=cap.BoundingBox().zmax-p.floor_z+1.
 q=design(kind,w,d,p.floor_z,h);b=q.BoundingBox();q=q.translate((l.x-(b.xmin+b.xmax)/2,l.y-(b.ymin+b.ymax)/2,0));print('ICON',kind,'stroke',d,'width',b.xlen,'components',len(q.Solids()),flush=True);return q,w
def run(positions,out):
 assert hashlib.sha256(FONT.read_bytes()).hexdigest()==DERIVED_FONT_SHA
 # Process-local optional callback. No text source batch changes; same original firmware mapping and exact native skin.
 native.text_solid=icon_text;out.mkdir(exist_ok=True,parents=True);entries=json.loads((R/'legends-map.json').read_text())['entries'];manifest=out/'batch-progress.json';records=json.loads(manifest.read_text())['positions'] if manifest.exists() else {}
 for i in positions:
  e=entries[i];p=out/f'{i:02}-{e["hand"]}-{e["cad_key"]:02}'
  if records.get(str(i),{}).get('status')=='native_icon_material_raw_pass' and (p/'native-icon-raw-audit.json').exists():print('ALREADY ACCEPTED',i,flush=True);continue
  try:
   native.generate_positions([i],font='Jost',font_kind='bold',outroot=out,font_path=str(FONT));a=json.loads((p/'inlay-audit.json').read_text());expected={'cap-with-inlay-recess.stl':1}
   icon_names=[];icon_specs=[]
   for j,l in enumerate(a['legends']):
    name=f'{l["legend"]["color"]}-legend-{j}.stl';expected[name]=l['expected_font_solids']
    if l['legend']['text']in ICONS:
     icon_names.append(name);z=l['legend'];icon_specs.append(dict(file=name,kind=ICONS[z['text']],firmware_label=z['text'],designed_stroke_mm=max(.65,min(.82,z['size']*.16)),requested_outline_scale_mm=min(z['max_width']*.92,z['size']*1.38),actual_native_component_count=l['expected_font_solids']))
   raw=[];width=[];comp=[]
   for name,n in expected.items():
    q=mesh_audit(p/name);q.update(file=name,expected_components=n);assert q['connected_components']==n and not any(q[k]for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'));raw.append(q)
    if 'legend' in name:width.append(width_screen(p/name));comp.append(component_stroke(p/name))
   icon_comp=[x for x in comp if x['file']in icon_names];assert all(v['pass_each']['0.4'] and v['pass_each']['0.2']for v in icon_comp),('icon projected component failure',icon_comp)
   src={'standard':R/'../standard-cap-poles/standard-v22-transverse-direct.step','saddle':R/'../saddle-cap/transverse-sphere/native-saddle-transverse.step'}[e['profile']]
   source=native.load(src);body=native.load(p/'cap-with-inlay-recess.step')
   for x in sorted(p.glob('*-legend-*.step')):
    t=cq.importers.importStep(str(x)).val();body=solid(body.fuse(t).clean(),'actual native material reassembly')
   dif=[vol(source.cut(body)),vol(body.cut(source))];assert max(dif)<1e-7,('actual native material difference',dif)
   report=dict(position=i,profile=e['profile'],status='native_icon_material_raw_pass',firmware_labels=[l['printed']for l in e['layers']],native_icons=icon_names,native_icon_specs=icon_specs,raw=raw,whole_color_projected_width=width,individual_components=comp,exact_material_reassembled_difference_mm3=dif,scope='actual conformal native icon color inlays .32mm, matching Jost bold measured stroke; not fallback font, physical slice/print unverified.')
   (p/'native-icon-raw-audit.json').write_text(json.dumps(report,indent=2));records[str(i)]={k:report[k]for k in ('position','status','profile','firmware_labels','native_icons','exact_material_reassembled_difference_mm3')};print('ICON PASS',i,dif,flush=True)
  except Exception as ex:
   import traceback;traceback.print_exc();records[str(i)]=dict(position=i,status='rejected',reason=repr(ex));print('ICON REJECT',i,repr(ex),flush=True)
  (out/'batch-progress.json').write_text(json.dumps(dict(style='custom-native-icons',source_font_sha256=SOURCE_FONT_SHA,derived_font_sha256=DERIVED_FONT_SHA,positions=records,source_map='legends-map.json',scope='optional native icon style, text batch unchanged'),indent=2))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('positions',nargs='*',type=int);a.add_argument('--all-icon-positions',action='store_true');a.add_argument('--out',type=Path,default=R/'icon-native'/'Jost-bold-icons');u=a.parse_args();mapping=json.loads((R/'legends-map.json').read_text())['entries'];positions=[e['position']for e in mapping if any(l.get('printed')in ICONS for l in e['layers'])] if u.all_icon_positions else u.positions or [0,11,12,37];run(positions,u.out)
