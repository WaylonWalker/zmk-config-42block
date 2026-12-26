"""Historical direct-board option: source material split splices and latest reset/power guards.
New removable sled option must obtain new terminal geometry independently.
"""
from pathlib import Path
import argparse,json,hashlib,cadquery as cq
from matrix_native_witness import overlap,valid
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',type=Path,required=True);a.add_argument('--cover',type=Path,required=True);a.add_argument('--matrix',type=Path,required=True);a.add_argument('--materials',type=Path,required=True);a.add_argument('--power-reset',type=Path,required=True);a.add_argument('--output',type=Path,required=True);x=a.parse_args();ld=lambda p:cq.importers.importStep(str(p)).val();b=valid(ld(x.case));c=valid(ld(x.cover));guards={p.stem.removesuffix('-guard'):ld(p)for p in x.matrix.glob('*-guard.step')};joints={p.stem.removesuffix('-through-hole-joint-proxy'):ld(p)for p in x.matrix.glob('*-through-hole-joint-proxy.step')};splices={p.stem.removesuffix('-splice-guard'):ld(p)for p in x.materials.glob('*-splice-guard.step')};power={p.stem.removesuffix('-guard'):ld(p)for p in x.power_reset.glob('*-guard.step')};assert len(guards)==len(joints)==len(splices)==8 and len(power)==5
 rep=dict(scope='Historical direct source-reference nRF pads. Actual owner removable connector not integrated.',case_sha256=hashlib.sha256(x.case.read_bytes()).hexdigest(),body_cover_splice={},latest_power_reset_guard_mutual={},splice_cross_net={})
 for label,g in [('matrix',guards),('joint',joints),('splice',splices)]:
  allg=cq.Compound.makeCompound(list(g.values()));rep['body_cover_splice'][label]={'actual_latest_case_overlap_mm3':overlap(b,allg),'actual_cover_overlap_mm3':overlap(c,allg)}
  print(label,rep['body_cover_splice'][label],flush=True);x.output.write_text(json.dumps(rep,indent=2))
  for k,s in power.items():rep['latest_power_reset_guard_mutual'][label+' / '+k]=overlap(allg,s)
 for k,s in splices.items():
  for n,g in guards.items():
   if n!=k:rep['splice_cross_net'][k+' / '+n]=overlap(s,g)
 vals=[v for r in rep['body_cover_splice'].values()for v in r.values()]+list(rep['latest_power_reset_guard_mutual'].values())+list(rep['splice_cross_net'].values())
 rep['all_exact_clear']=max(vals)<1e-5;x.output.write_text(json.dumps(rep,indent=2));print('actual full material/splice/5-wire mutual',rep['all_exact_clear'],flush=True)
if __name__=='__main__':main()
