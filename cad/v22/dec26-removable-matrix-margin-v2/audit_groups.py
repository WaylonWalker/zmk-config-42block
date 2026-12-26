"""Exact BRep partition audit; each pair is represented in at least one
partition intersection. Zero group intersections prove all covered pairs."""
from pathlib import Path
import json,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
R=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();A=R/'actual';D=Path(os.environ['WITHDRAWAL_OUTPUT']).resolve()/'native'
def ld(p):return cq.importers.importStep(str(p)).val()
def co(a,b):return sum(x.Volume()for x in a.intersect(b).Solids())
def comp(a):return cq.Compound.makeCompound(a)
names=[x+'-'+str(i)for x,k in [('row',3),('column',5)]for i in range(1,k+1)]
g={}
for n in names:
 p=[ld(A/(n+'-'+t+'.step'))for t in ['guard','splice-guard','tail-contact']]
 if n.startswith('row'):p.append(ld(A/(n+'-diode-branch-access-guard.step')))
 g[n]=p
power={n:ld(D/(n+'-final-guard.step'))for n in ('battery-positive-feed','switch-positive-return','battery-negative-direct','reset-RST','reset-GND')}
rep={'matrix_partitions':[],'matrix_power':[]}
def save():(A/'exact-partition-audit.json').write_text(json.dumps(rep,indent=2))
# Three binary partitions cover all 28 distinct net pairs (each distinct
# integer index differs in at least one bit). Each pair tested at least once.
for bit in range(3):
 a=[n for i,n in enumerate(names)if (i>>bit)&1];b=[n for i,n in enumerate(names)if not (i>>bit)&1]
 q=co(comp([t for n in a for t in g[n]]),comp([t for n in b for t in g[n]]))
 r=dict(left=a,right=b,covered_pair_count=len(a)*len(b),measured_overlap_mm3=q)
 print('PARTITION',bit,r,flush=True);rep['matrix_partitions'].append(r);save()
# Test all matrix conductors & terminals against each power wire. Forty
# pairs covered in five exact aggregates. Any nonzero requires isolation.
for n,t in power.items():
 q=co(comp([t0 for k in names for t0 in g[k]]),t);r=dict(power_guard=n,matrix_nets=names,covered_pair_count=8,measured_overlap_mm3=q)
 print('POWER',r,flush=True);rep['matrix_power'].append(r);save()
