"""Build native wires, material split, source branch access witnesses and
stationary female terminal joints from selected control paths."""
from pathlib import Path
import sys,json,math,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();R.mkdir(parents=True,exist_ok=True);CAD=Path(os.environ['SOURCE_CHECKOUT']).resolve()/'cad/v22'
for _p,_sha in json.loads(Path(__file__).with_name('source-sha256.json').read_text()).items():
 assert __import__('hashlib').sha256((CAD.parent.parent/_p).read_bytes()).hexdigest()==_sha,_p
sys.path.insert(0,str(CAD/'dec26-macro15-direct-ref13-matrix/source'))
from matrix_native_witness import native_path,sweep,tube,valid
from matrix_ref13_witness import circuits,PADS
V=cq.Vector
D=Path(__file__).with_name('candidate-tail-layout.json');O=R/'actual';O.mkdir(exist_ok=True)
pins={'row-1':('D16','P0.10'),'row-2':('D10','P0.09'),'row-3':('D8','P1.04'),'column-1':('D2','P0.17'),'column-2':('D3','P0.20'),'column-3':('D4','P0.22'),'column-4':('D5','P0.24'),'column-5':('D6','P1.00')}
ref={n:(p,br,bend)for n,p,br,bend in circuits()}
tailmap=json.loads((CAD/'dec26-nrf-four-strip-sled/actual-solder-tail-guard-map.json').read_text())['rows']
def export(s,n):cq.exporters.export(s,str(O/(n+'.step')))
def build(n):
 r=json.loads(D.read_text())[n];p=r['points'];old,br,bend=ref[n]
 assert p[:len(old)-2]==[list(x)for x in old[:-2]],'unchanged full source prefix'
 w,rs=native_path(p,1.6);g=sweep(w,.4)
 assert min(rs)>=.95,'model bend too tight; reject rather than invent'
 label,px,py,lane=PADS[n];sg=1 if px>-36 else -1
 target=[t for t in tailmap if abs(t['xyz'][0]-px)<1e-8 and abs(t['xyz'][1]-py)<1e-8]
 assert len(target)==1 and label==pins[n][0]
 assert p[-1]==[px+.8*sg,py,12.]
 # 24AWG dead-soft bare bus; 30AWG flexible assumed .7OD.
 es=w.Edges();idx=4 if n.startswith('row') else 2
 for a,b in zip(es,es[1:]):assert (a.endPoint()-b.startPoint()).Length<1e-6
 wa=cq.Wire.assembleEdges(es[:idx]);wb=cq.Wire.assembleEdges(es[idx:])
 sp=es[idx-1].endPoint();ta=es[idx-1].tangentAt(1.).normalized()
 splice=cq.Solid.makeCylinder(.45,1.2,sp-ta*.6,ta)
 bare=sweep(wa,.511/2);flex=sweep(wb,.35)
 # Bare core joint proxy: stationary source contact only, no actual solder
 # blob/iron claim. Female actual solder-tail guard matching fixed position.
 contact=tube((px+.8*sg,py,12.),(px,py,12.),.1275)
 # Source branch channels are diode lead access guards, not direct copper
 # bypasses. Do not depict a 1N4148 as a continuous copper branch.
 branch_guards=[tube(a,b,.4)for a,b in br]
 for k,s in [('guard',g),('bare',bare),('flex',flex),('splice-guard',splice),('tail-contact',contact)]:export(s,n+'-'+k)
 if branch_guards:export(cq.Compound.makeCompound(branch_guards),n+'-diode-branch-access-guard')
 return dict(pin=label,gpio=pins[n][1],points=p,source_branch_points=br,scope='native source-axis bare bus and insulated flexible stationary female-tail jumper; row branch access only, no diode/socket termination fit',main_mm=w.Length(),bare_mm=wa.Length(),flex_mm=wb.Length(),splice_xyz=list(sp.toTuple()),minimum_bend_radius_mm=min(rs),source_tail=target[0],terminal_bare_core_mm=.255,guard_OD_mm=.8,splice_OD_mm=.9)
if __name__=='__main__':
 names=sys.argv[1:] or list(ref)
 for n in names:
  r=build(n);(O/(n+'.json')).write_text(json.dumps(r,indent=2));print(n,r,flush=True)
