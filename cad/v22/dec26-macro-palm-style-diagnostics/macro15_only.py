"""Bounded blank-only palm style experiment; no accepted case modifications."""
from pathlib import Path
import cadquery as cq,math,json,sys,hashlib
import numpy as np
R=Path(__file__).resolve().parent
O=R/'out15';O.mkdir(exist_ok=False)
sys.path.insert(0,str(R/'source-macro15'))
from raw_mesh_audit_vector import audit
V=cq.Vector
def valid(q,n):
 assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()))
 return q
def bbox(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ld(p,expected=None):
 if expected:assert sha(p)==expected,(p,sha(p))
 return cq.importers.importStep(str(p)).val()
def overlap(a,b):
 x,y=bbox(a),bbox(b)
 if any(x[i+1]<y[i] or y[i+1]<x[i] for i in (0,2,4)):return dict(method='disjoint exact BRep AABBs',mm3=0.,guard_bounds=y)
 c=a.intersect(b)
 assert c.isValid(),('invalid guard common',y)
 return dict(method='native common',mm3=sum(s.Volume(1e-9) for s in c.Solids()),guard_bounds=y)
def rr(w,d,r,z,h,x=0,y=0):
 w0=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((x,y,z))
 return valid(cq.Solid.extrudeLinear(w0,[],V(0,0,h)),'native rounded stock')
def emit(q,name):
 p=O/(name+'.step');m=O/(name+'.stl')
 cq.exporters.export(q,str(p));q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(m),.025,.1,relative=False)
 a=audit(m);a.update(step_sha256=sha(p),stl_sha256=sha(m),world_bounds=bbox(q));print(name,a,flush=True);return a
def shape_tool(x0,x1,y0,y1,H,R=60):
 # extend 1mm below front Y, arc retains exact radius; full-height closure.
 def z(d):return H-R+math.sqrt(R*R-d*d)
 d=y1-y0+1
 a=V(x0-1,y1,H);b=V(x0-1,y1-d/2,z(d/2));c=V(x0-1,y1-d,z(d))
 es=[cq.Edge.makeThreePointArc(a,b,c),cq.Edge.makeLine(c,V(x0-1,y1-d,H+2)),cq.Edge.makeLine(V(x0-1,y1-d,H+2),V(x0-1,y1,H+2)),cq.Edge.makeLine(V(x0-1,y1,H+2),a)]
 w=cq.Wire.assembleEdges(es)
 t=valid(cq.Solid.extrudeLinear(w,[],V(x1-x0+2,0,0)),'true R60 subtract tool')
 return t,dict(radius_mm=es[0].radius(),run_mm=y1-y0,theoretical_drop_mm=H-z(y1-y0),front_height_mm=z(y1-y0),tangent_at_start='exact horizontal circle tangent by center construction')
def dfam(stl):
 import struct
 with open(stl,'rb') as f:f.seek(80);n=struct.unpack('<I',f.read(4))[0]
 dt=np.dtype([('normal','<f4',(3,)),('pts','<f4',(3,3)),('attr','<u2')])
 v=np.memmap(stl,mode='r',dtype=dt,offset=84,shape=(n,))['pts'].astype(float)
 t=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(t,axis=1);nz=t[:,2]/np.maximum(l,1e-60)
 ground=(np.max(np.abs(v[:,:,2]),axis=1)<1e-5)
 risky=(nz < -math.sqrt(.5)-1e-4)&(~ground)
 return dict(triangles=n,unsupported_downward_faces_over45_except_bed=int(sum(risky)),area_mm2=float(sum(l[risky]/2)),note='external blank mesh normal screen, not populated case layer/slicer or physical support certification')
def proof(name,blank,params,guards):
 t,profile=shape_tool(*params)
 print(name,'tool',profile,flush=True)
 c=valid(blank.cut(t),'native single stock cut')
 expect=blank.intersect(t);assert expect.isValid() and len(expect.Solids())==1
 # Local stock-only signed material witnesses, unchanged old scalar threshold.
 before=blank.Volume();after=c.Volume();ex=expect.Volume()
 report=dict(profile=profile,before_mm3=before,after_mm3=after,expected_mm3=ex,balance_abs_mm3=abs((before-after)-ex),guard={},raw={},scope='blank style prototype only, not accepted keyboard')
 report['same_bottom_bounds']=bool(abs(c.BoundingBox().zmin-blank.BoundingBox().zmin)<1e-7)
 bot=box(params[0]-1,params[1]+1,blank.BoundingBox().ymin-1,blank.BoundingBox().ymax+1,blank.BoundingBox().zmin-.1,blank.BoundingBox().zmin+.5)
 report['bed_witness_loss']=overlap(expect,bot)
 report['raw']['before']=emit(blank,name+'-baseline-stock');report['raw']['after']=emit(c,name+'-curved-stock')
 report['support']=dfam(O/(name+'-curved-stock.stl'))
 (O/(name+'-partial-audit.json')).write_text(json.dumps(report,indent=2));print('written partial native geometry audit before guards',flush=True)
 for key,g in guards.items():
  report['guard'][key]=overlap(expect,g)
  (O/(name+'-partial-audit.json')).write_text(json.dumps(report,indent=2));print('guard',key,report['guard'][key],flush=True)
 report['guard_pass']=max(a['mm3'] for a in report['guard'].values())<1e-6
 report['local_style_pass']=report['guard_pass'] and report['balance_abs_mm3']<1e-5 and report['same_bottom_bounds'] and report['bed_witness_loss']['mm3']==0 and all(a['topology_pass'] for a in report['raw'].values()) and report['support']['unsupported_downward_faces_over45_except_bed']==0
 (O/(name+'-audit.json')).write_text(json.dumps(report,indent=2));print(name,'local style pass',report['local_style_pass'],'largest',sorted(((x['mm3'],n)for n,x in report['guard'].items()),reverse=True)[:5],flush=True)
 return report
def prism(r,z0,z1,x,y):
 return cq.Solid.makeCylinder(r,z1-z0,V(x,y,z0))
def main():
 p=R/'input9'
 neg=ld(p/'fresh-negative.step','e831de56b74287bd972920415a01c3029bfac42a610eae381ce4b158ed915319')
 assert abs(neg.Volume()-9998.614783565328)<1e-5
 pins=json.loads((R/'macro15-git-source-pins.json').read_text())
 for rel,pin in pins.items():
  blob=(R/'source-macro15'/rel).read_bytes();assert hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()==pin
 assert all(json.loads((R/'input-source-function-comparison.json').read_text()).values())
 print('verified generic source cutter and all 40 Git blobs',flush=True)
 # Source-native Macro15 blank, original unchanged source features.
 from narrow_merged import Narrow,blank,rounded,native_hardware,mounts
 print('native Macro15 modules imported',flush=True)
 from narrow_merged import narrow_shared,narrow_row,narrow_branch,col_guide,service
 from natural_manifold_asymmetric import manifold
 from native_clean_ledge import tools as ledge_tools
 from native_row_mouth_relief import row_relief,branch_relief
 from power_relief_candidate import build as power_tools
 from reset_relief_candidate import tool as reset_tool
 from measured_eemb import build as battery_pack
 from narrow_merged import Layout,Slack,place
 p15=Narrow();assert p15.body==18
 blank15=valid(blank(p15).cut(rounded(98,60,3,10.1,8.9,0,11)),'source blank and native well')
 g={}
 # Macro15 generic cutter modules match Macro9 functions: use exact generic native
 # artifact only if AST function identity check passed before execution.
 for x in [-38,-19,0,19,38]:
  for y in [-8,11,30]:
   g[f'key-negative-{x},{y}']=neg.translate((x,y,0))
   g[f'marker-{x},{y}']=prism(.025,2.2,2.7,x-.635,y+3.81)
   g[f'row-branch-{x},{y}']=narrow_branch(x,y,p15)
   g[f'branch-mouth-{x},{y}']=branch_relief(x,y,p15)
 for y in [-8,11,30]:
  g[f'row-{y}']=narrow_row(y,p15);g[f'row-mouth-{y}']=row_relief(y,p15)
 for x in [-38,-19,0,19,38]:g[f'col-{x}']=col_guide(x,p15)
 g['capwell']=rounded(98,60,3,10.1,8.9,0,11)
 print('building native hardware guard tools',flush=True)
 g.update({'native-hardware-'+k:v for k,v in native_hardware(p15).items()})
 print('hardware source tools generated',flush=True)
 g['original-depth-main']=narrow_shared(p15)[0]
 g['asymmetric-manifold']=manifold()
 g.update({f'native-ledge-{i}':v for i,v in enumerate(ledge_tools())})
 g.update({f'front-service-{i}':v for i,v in enumerate(service(p15))})
 g.update({f'power-relief-{k}':v for k,v in power_tools().items()})
 g['reset-relief']=reset_tool()
 g['battery-throat-conservative']=box(-22.8,-7.2,-73.25,-68.65,-.1,4.8)
 L=Layout(width=p15.stock_width,back=p15.back_y);S=Slack();by=L.battery_y+S.battery_shift_y
 pack=battery_pack();g['pack-clearance']=place(pack['clearance'],L.battery_x,by,-90,0)
 g['pack-terminal']=place(pack['terminal_guard'],L.battery_x,by,-90,0)
 for x,y in mounts(p15)+[(44.5,-53.5)]:
  g[f'historical-M4-guard-{x},{y}']=prism(6,-2,14 if x==44.5 else 12,x,y)
 # Conservative entire roof/keeper/wire height; source actual hardware cut already checked.
 g['nominal-controller-roof-clearance']=box(-55,-17,-91,-44,0,15.6)
 g['cover-plane']=box(-59,57,-91,57,-2,0)
 g['USB-approach-nominal']=box(-42.6,-29.4,-110,-88,.2,6.6)
 b=proof('Macro15',blank15,(-59,57,-91,-76,18),g)
 (O/'summary.json').write_text(json.dumps({'Macro15':b['local_style_pass'],'status':'only native blank profile, no complete case or source acceptance change','remaining':'actual measured purchased hardware, fixed-sled harness, complete raw case, assembled tilt/desk, physical tests'},indent=2))
if __name__=='__main__':main()
