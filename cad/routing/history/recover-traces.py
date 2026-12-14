#!/usr/bin/env python3
"""Recover original groove evidence and cut four measured bridge runs.
Usage: python tools/recover-traces.py reference/porta-john-hotswap-with-plate.step /path/to/v6-center-features.step
Requires cadquery, numpy, scipy, trimesh. Does not infer electrical assignments from CAD.
"""
import json,sys,math
from pathlib import Path
import cadquery as cq
import numpy as np
from scipy.spatial import cKDTree
from OCP.BRepAdaptor import BRepAdaptor_Surface
import trimesh
ROOT=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]); baseline=Path(sys.argv[2]); G=ROOT/'generated'; L=ROOT/'layout'
solids=cq.importers.importStep(str(source)).solids().vals()
# Select named bodies by actual volume/extent; independent of STEP solid ordering.
def box(s):return s.BoundingBox()
parts={}
for s in solids:
 b=box(s)
 if b.zlen>22 and s.Volume()>200000:
  label='left' if b.xmax<0 else 'right' if b.xmin>0 else 'center'
  assert label not in parts
  parts[label]=s
assert set(parts)=={'left','right','center'}
raw=[]; pin={}; bridge=[]
for name,s in parts.items():
 pp=[]
 for idx,f in enumerate(s.Faces()):
  if f.geomType()!='CYLINDER':continue
  a=BRepAdaptor_Surface(f.wrapped); c=a.Cylinder(); d=np.array(c.Axis().Direction().Coord()); p=np.array(c.Location().Coord()); radius=c.Radius()
  if abs(radius-1.5)<1e-6 and abs(d[2])>.99999 and abs(f.BoundingBox().zmin-2.55)<.001 and abs(f.BoundingBox().zmax-3.35)<.001:pp.append(p[:2])
  if abs(radius-1)>1e-6 or abs(d[2])>.9:continue
  p0=p+d*a.FirstVParameter();p1=p+d*a.LastVParameter();length=float(np.linalg.norm(p1-p0)); arc=a.LastUParameter()-a.FirstUParameter()
  rec={'body':name,'face':idx,'start_mm':p0.tolist(),'end_mm':p1.tolist(),'length_mm':length,'radius_mm':radius,'angular_span_deg':math.degrees(arc),'status':'analytic face axis interval; trim may be partial; electrical assignment unknown'}
  raw.append(rec)
  if name=='center' and abs(d[0])>.9999 and abs(d[2])<1e-7 and length>50:bridge.append(rec)
 pin[name]=pp
assert len(bridge)==4
bridge.sort(key=lambda r:r['start_mm'][1],reverse=True)
(L/'original-cylinder-evidence.json').write_text(json.dumps({'source':source.name,'status':'Surface evidence only; not a connected netlist or cutter list. Includes partially trimmed and overlapping cylinder faces.','faces':raw},indent=2))
netlist=json.loads((L/'portajohn-firmware-netlist.json').read_text()); keys=netlist['keys']; assert len(keys)==42
for k in keys:
 tree=cKDTree(pin[k['hand']]); angle=math.radians(k['rotation']); rot=np.array([[math.cos(angle),-math.sin(angle)],[math.sin(angle),math.cos(angle)]])
 centers=np.array([[-3.81,2.54],[2.54,5.08]])@rot.T+np.array([k['x'],k['y']]); dist,idx=tree.query(centers); assert max(dist)<.005
 k['pin_reliefs']=[{'id':f'K{k["position"]:02d}_{letter}','center_mm':[float(pin[k['hand']][j][0]),float(pin[k['hand']][j][1]),2.95],'radius_mm':1.5,'z_interval_mm':[2.55,3.35],'match_error_mm':float(e),'role':None} for letter,j,e in zip('AB',idx,dist)]
netlist['status']='Firmware logical netlist plus STEP-matched pin reliefs; A/B terminal assignment and MCU pads unverified; not physical route certification.'
netlist['nets']=[{'id':f'{axis}{i}','gpio':gpio,'positions':[k['position'] for k in keys if k[field]==i]} for axis,field,pins in [('R','row',netlist['rows']),('C','col',netlist['columns'])] for i,gpio in enumerate(pins)]
(L/'firmware-geometry.json').write_text(json.dumps(netlist,indent=2))
# Independently certify the 0.4 mm guard in actual baseline geometry, except intended exits.
s=cq.importers.importStep(str(baseline)).solids().val(); assert s.isValid(); initial=s.Volume(); print('Baseline loaded',flush=True)
lines=(ROOT/'experimental/porta-center-features.sculta').read_text().rstrip().splitlines();lines+=['','# v8 original underside grooves: 2 mm diameter; centerline geometry measured from STEP.','# Physical net labels are not yet assigned; guard excludes bottom and final 2 mm at each end.']
report=[]; end_pad=2; clip=cq.Solid.makeBox(300,300,30,cq.Vector(-150,-150,0))
for i,r in enumerate(bridge):
 a,b=sorted([r['start_mm'],r['end_mm']]); x=round(max(abs(a[0]),abs(b[0])),6); y=round(a[1],6); z=round(a[2],6); assert abs(a[0]+b[0])<.001
 guard=cq.Solid.makeCylinder(1.4,2*x-2*end_pad,cq.Vector(-x+end_pad,y,z),cq.Vector(1,0,0)).intersect(clip)
 missing=guard.cut(s).Volume(); assert abs(missing)<1e-5,(i,missing)
 tool=cq.Solid.makeCylinder(1,2*x+2*end_pad,cq.Vector(-x-end_pad,y,z),cq.Vector(1,0,0)); before=s.Volume(); s=s.cut(tool); assert s.isValid() and len(s.Solids())==1
 points=[[-x-end_pad,y,z],[x+end_pad,y,z]]
 lines += [f'_bridge_groove_{i+1} = tube({[(round(a,6),round(b,6),round(c,6)) for a,b,c in points]},r=1,segs=64)',f'center_body = center_body | cut(_bridge_groove_{i+1})']
 print('Groove',i+1,'guard outside',missing,'volume',s.Volume(),flush=True)
 report.append({'id':f'G{i+1}','original_axis_endpoints_mm':[a,b],'cutter_endpoints_mm':points,'original_length_mm':r['length_mm'],'diameter_mm':2,'opening_width_nominal_mm':2*math.sqrt(1-z*z),'guard_radius_mm':1.4,'guard_volume_mm3':guard.Volume(),'guard_outside_host_mm3':missing,'verified_interior_length_mm':2*x-2*end_pad,'end_exclusion_mm':end_pad,'intentional_underside_opening':True,'removed_mm3':before-s.Volume(),'valid':True,'electrical_net':None})
(ROOT/'native/porta-center-traces.sculta').write_text('\n'.join(lines)+'\n')
cq.exporters.export(s,str(ROOT/'reference-preview/center-traces.step'));cq.exporters.export(s,str(ROOT/'reference-preview/center-traces.stl'),tolerance=.025,angularTolerance=.25)
m=trimesh.load(ROOT/'reference-preview/center-traces.stl');assert m.is_watertight and m.is_winding_consistent
out={'source':source.name,'host':'v6 center-features.step (independent reconstruction)','status':'Four native cutter statements generated; OCC check passes; Sculta not executed for v8','min_wall_mm':.4,'cylinder_face_count':len(raw),'body_face_counts':{k:sum(r['body']==k for r in raw) for k in parts},'pin_reliefs_matched':sum(len(k['pin_reliefs']) for k in keys),'max_pin_match_error_mm':max(p['match_error_mm'] for k in keys for p in k['pin_reliefs']),'net_count':len(netlist['nets']),'pin_role_verified':False,'bridge_grooves':report,'initial_volume_mm3':initial,'final_volume_mm3':s.Volume(),'removed_mm3':initial-s.Volume(),'valid_solid':s.isValid(),'stl':{'triangles':len(m.faces),'watertight':m.is_watertight,'winding':m.is_winding_consistent,'components':len(m.split(only_watertight=False))},'limitations':['Guard is clipped at underside and excludes 2 mm at each end; not whole-part thickness certification.','No net assignment for the four recovered bridge runs; side branches and controller routing outstanding.','Guard verified against independently rebuilt v6 STEP, not final Sculta mesh.','Open underside access is intentional; verify cover plate clearance and retention with real wire.']}
(G/'trace-report.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k not in ('bridge_grooves','limitations')},indent=2))
