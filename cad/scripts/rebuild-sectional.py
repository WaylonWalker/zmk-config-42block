import json,numpy as np,trimesh
from pathlib import Path
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import make_valid
root=Path(__file__).resolve().parents[1]
def parts(p):
 if p.geom_type=='Polygon':return [p]
 if hasattr(p,'geoms'):return [x for g in p.geoms for x in parts(g)]
 return []
def section(m,z):
 s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1]);
 if s is None:return []
 loops=[]
 for l in s.discrete:
  if len(l)<4:continue
  p=Polygon(l[:,:2]);
  if p.area<.002:continue
  loops.extend(parts(make_valid(p)))
 p=Polygon()
 for q in sorted(loops,key=lambda x:-x.area):p=p.symmetric_difference(q)
 return [orient(q,sign=1) for q in parts(make_valid(p.simplify(.025,preserve_topology=True))) if q.area>.002]
def vec(xy):return '('+','.join(f'{x:.5f}' for x in xy)+')'
def ring(r):return '['+','.join(vec(x) for x in list(r.coords)[:-1])+']'
def prim(q,a,b):return 'extrude2d('+ring(q.exterior)+f',{a:.5f},{b:.5f}'+(',holes=['+','.join(ring(h) for h in q.interiors)+']' if q.interiors else '')+')'
all_scripts=[]; stats=[]; data={}
for f in sorted((root/'assets').glob('porta-*.stl')):
 name=f.stem.removeprefix('porta-');m=trimesh.load(f,force='mesh');lo,hi=m.bounds[:,2]
 lo=0 if abs(lo)<.5 else round(lo,2);hi=23 if abs(hi-23)<.2 else 2 if abs(hi-2)<.02 else 8 if abs(hi-8)<.05 else round(hi,2)
 if 'holder' in name:lo=1
 if 'body' in name:levels=sorted(set([round(float(x),5) for x in np.r_[np.arange(0,3,.25),np.arange(3,3.51,.025),[3.75],np.arange(4,11,.5),np.arange(11,19,1),np.arange(19,23,.5),23] if lo<=x<=hi]+[lo,hi]))
 else:levels=list(np.linspace(lo,hi,max(2,round((hi-lo)/.25)+1)))
 lines=[f'# {name}: native sectional reconstruction from original STEP-derived contours.','# Review only: stepped approximations, no wall/fit certification.','units("mm")'];slabs=[];vol=0.;prev=[];min_join=1e99;missing=0;profile=[]
 for i,(a,b) in enumerate(zip(levels,levels[1:])):
  pp=section(m,(a+b)/2)
  if not pp:missing+=1;continue
  if prev:min_join=min(min_join,unary_union(prev).intersection(unary_union(pp)).area)
  prev=pp;vol+=(b-a)*sum(q.area for q in pp)
  profile.append({'z0':a,'z1':b,'polygons':[{'outer':list(q.exterior.coords)[:-1],'holes':[list(h.coords)[:-1] for h in q.interiors]} for q in pp]})
  for j,q in enumerate(pp):
   v=f'_{name}_s{i}_{j}';lines.append(v+' = '+prim(q,a-(min(.01,(b-a)/5) if i else 0),b+(min(.01,(b-a)/5) if i<len(levels)-2 else 0)));slabs.append(v)
 if not slabs:raise RuntimeError(name)
 lines.append(f'{name} = {slabs[0]}')
 for v in slabs[1:]:lines.append(f'{name} = {name} | add({v})')
 (root/'experimental'/f'porta-section-{name}.sculta').write_text('\n'.join(lines)+'\n');all_scripts.extend(lines[3:]);data[name]=profile
 stats.append({'part':name,'reference_mesh_volume_mm3':m.volume,'sampled_section_volume_mm3':vol,'volume_delta_pct':100*(vol/m.volume-1),'slabs':len(levels)-1,'prisms':len(slabs),'empty_sections':missing,'minimum_adjacent_layer_intersection_mm2':min_join if min_join<1e98 else None,'reference_mesh_watertight':m.is_watertight});print(name,len(slabs),round(vol/m.volume*100,3),flush=True)
(root/'experimental'/'porta-sectional-assembly.sculta').write_text('# All nine components, native profile extrusions. Review only.\nunits("mm")\n'+'\n'.join(all_scripts)+'\n');(root/'generated'/'section-report.json').write_text(json.dumps(stats,indent=2));(root/'layout'/'section-profiles.json').write_text(json.dumps(data,separators=(',',':')))
