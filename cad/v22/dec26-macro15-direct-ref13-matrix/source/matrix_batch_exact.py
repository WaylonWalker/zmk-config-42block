"""Batched exact native matrix clearance audit with intended through-hole gold contact.
A zero whole-compound intersection proves every constituent guard is clear.
On nonzero collision, diagnose individual native conductors, never trim.
"""
from pathlib import Path
import argparse,json,hashlib,math,cadquery as cq
from matrix_native_witness import overlap,valid,V
from matrix_ref13_witness import PADS
def main():
 a=argparse.ArgumentParser();a.add_argument('--wires',type=Path,required=True);a.add_argument('--case',type=Path,required=True);a.add_argument('--hardware',nargs='*',type=Path,default=[]);a.add_argument('--gold',type=Path,required=True);x=a.parse_args();d=x.wires
 p=json.loads((d/'matrix-native-witness.json').read_text());assert len(p['paths'])==8 and max(p['pairwise_guard_overlaps'].values())<1e-7
 ld=lambda f:cq.importers.importStep(str(f)).val();parts={'case':valid(ld(x.case)),**{f.stem:ld(f)for f in x.hardware},'target-gold':ld(x.gold)}
 p['actual_native_input_sha256']={f.stem:hashlib.sha256(f.read_bytes()).hexdigest()for f in [x.case,*x.hardware,x.gold]}
 guards={k:valid(ld(d/f'{k}-guard.step'))for k in p['paths']};joints={}
 for k,g in guards.items():
  pad,px,py,lane=PADS[k];wire=cq.Solid.makeCylinder(.2,1.4,V(px,py,.5));cone=cq.Solid.makeCone(.35,.75,.66,V(px,py,1.9));core=cq.Solid.makeCylinder(.2,1.54,V(px,py,2.56));q=valid(wire.fuse(cone,core).clean());joints[k]=q;cq.exporters.export(q,str(d/f'{k}-through-hole-joint-proxy.step'));p['paths'][k]['joint_proxy']={'pad':pad,'center_xy_mm':[px,py],'wire_core_od_mm':.4,'solder_cone_base_od_mm':.7,'solder_cone_top_od_mm':1.5,'length_mm':3.6,'scope':'source-reference terminal proxy; physical board and solder geometry unverified'}
 A=cq.Compound.makeCompound(list(guards.values()));J=cq.Compound.makeCompound(list(joints.values()))
 p['actual_batches']={};p['fit_proof_complete']=False
 def save():(d/'matrix-batch-actual-fit.json').write_text(json.dumps(p,indent=2)+'\n')
 for name,s in parts.items():
  av=overlap(A,s);jv=overlap(J,s);r=dict(insulated_guard_overlap_mm3=av,joint_proxy_overlap_mm3=jv);p['actual_batches'][name]=r
  print('batch actual',name,r,flush=True);save()
  if av>1e-7:r['insulated_diagnostics']={k:overlap(g,s)for k,g in guards.items()}
  if jv>1e-7 and name!='target-gold':r['joint_diagnostics']={k:overlap(g,s)for k,g in joints.items()}
  if name=='target-gold':
   r['target_contacts']={}
   for k,g in joints.items():
    pad,px,py,_=PADS[k];near=cq.Solid.makeCylinder(.95,3.7,V(px,py,.5));total=overlap(g,s);target=overlap(g,s.intersect(near));r['target_contacts'][k]=dict(pad=pad,total_gold_mm3=total,intended_local_target_gold_mm3=target,other_gold_mm3=max(0,total-target))
  save()
 p['joint_cross_net_overlaps']={a+' / '+b:overlap(g,h)for a,g in joints.items()for b,h in guards.items()if a!=b}
 p['joint_pairwise_overlaps']={a+' / '+b:overlap(g,h)for i,(a,g)in enumerate(joints.items())for b,h in list(joints.items())[i+1:]}
 err=[*p['pairwise_guard_overlaps'].values(),*p['joint_cross_net_overlaps'].values(),*p['joint_pairwise_overlaps'].values()]
 for n,r in p['actual_batches'].items():
  err.append(r['insulated_guard_overlap_mm3'])
  if n!='target-gold':err.append(r['joint_proxy_overlap_mm3'])
  else:err.extend(q['other_gold_mm3']for q in r['target_contacts'].values())
 p['fit_proof_complete']=max(err)<1e-5 and all(q['intended_local_target_gold_mm3']>1e-5 for q in p['actual_batches']['target-gold']['target_contacts'].values());p['scope']+='; exact actual body/positive clearance and intended reference pad gold contact only, physical prototype not verified';save();print('complete exact fit',p['fit_proof_complete'],flush=True)
if __name__=='__main__':main()
