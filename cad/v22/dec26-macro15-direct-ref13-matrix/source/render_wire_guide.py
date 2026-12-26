"""Render each known source-native conductor against an actual case cross-section.

Inputs are generated native STL solids and their route report, not illustrative
centerlines. Lengths are CAD centerline measurements, never cut-length claims.
The copy of the actual report travels with rendered files; no hardware fit claims.
"""
from pathlib import Path
import argparse,json,hashlib,os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Patch
from support_screen import load,mask_at
COLORS={'battery-positive-feed':'#dc463c','switch-positive-return':'#ec9b27','battery-negative-direct':'#29374a'}
LABELS={'battery-positive-feed':'Battery B+ to switch common (verify terminal)','switch-positive-return':'Switch output to board B+ (verify terminals)','battery-negative-direct':'Battery B− to board B− (verify polarity)'}

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def meta(p):return dict(name=p.name,sha256=sha(p),bytes=p.stat().st_size)
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',type=Path,required=True);a.add_argument('--route-report',type=Path,required=True);a.add_argument('--mesh-dir',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--hardware',type=Path,nargs='*',default=[]);a.add_argument('--source-sha',default=os.environ.get('GITHUB_SHA'));a.add_argument('--fit-report',type=Path);a.add_argument('--require-pass',action='store_true');x=a.parse_args()
 doc=json.loads(x.route_report.read_text());out=x.output;out.mkdir(parents=True,exist_ok=True)
 fit=json.loads(x.fit_report.read_text()) if x.fit_report else None
 if x.require_pass:
  assert x.source_sha and fit and fit.get('fit_proof_complete') is True and fit.get('source_commit')==x.source_sha and doc.get('source_commit')==x.source_sha, 'refuse final publication without same-source actual clearance gate'
 PADS={'row-1':'D16','row-2':'D10','row-3':'D8','column-1':'D2','column-2':'D3','column-3':'D4','column-4':'D5','column-5':'D6'}
 case=load(x.case);lo=case.min(axis=(0,1));hi=case.max(axis=(0,1));xs=np.arange(lo[0]-1,hi[0]+1,.22);ys=np.arange(lo[1]-1,hi[1]+1,.22)
 section_z=.55013;section=mask_at(case,section_z,xs,ys)
 hardware=[(p,load(p))for p in x.hardware]
 report=dict(scope='Actual native CAD section and conductor meshes; path lengths measured in CAD, provisional physical fit and terminals',source_sha=x.source_sha,case=meta(x.case),route_report=meta(x.route_report),section_z_mm=section_z,fit_report=meta(x.fit_report) if x.fit_report else None,actual_clearance_gate=bool(fit and fit.get('fit_proof_complete')),hardware=[meta(p)for p,_ in hardware],wires=[])
 for n,r in doc['paths'].items():
  f=x.mesh_dir/(n+'-wire.stl')
  if not f.is_file():raise ValueError('missing generated actual conductor '+n)
  t=load(f);assert np.isfinite(t).all() and t.size and r['length_mm']>0
  cl=np.array(r['control_points']);assert cl.shape[1]==3
  qlo=t.min(axis=(0,1));qhi=t.max(axis=(0,1));assert np.all(cl.min(0)>=qlo-4) and np.all(cl.max(0)<=qhi+4)
  label=LABELS.get(n,n.replace('-',' ').title()+(f' → {PADS[n]} reference pad' if n in PADS else ''));color=COLORS.get(n,'#087f8c')
  fig,axes=plt.subplots(1,2,figsize=(13,8),facecolor='#f5f8fb',layout='constrained',gridspec_kw={'width_ratios':[.9,1.25]})
  for ax in axes:
   ax.set_aspect('equal');ax.set_facecolor('#fbfdff');ax.imshow(section,extent=[xs[0],xs[-1],ys[0],ys[-1]],origin='lower',cmap=matplotlib.colors.ListedColormap(['#f9fbfc','#ced5df']),interpolation='nearest')
   for p,h in hardware:ax.add_collection(PolyCollection(h[:,:,:2],facecolors='#7398ab',edgecolors='none',alpha=.30,rasterized=True))
   ax.add_collection(PolyCollection(t[:,:,:2],facecolors=color,edgecolors='none',rasterized=True))
   for text,pt in [('A',cl[0]),('B',cl[-1])]:
    ax.annotate(text,pt[:2],xytext=(pt[0]+3,pt[1]+3),fontsize=13,fontweight='bold',color=color,arrowprops=dict(arrowstyle='-',color=color))
   ax.set_xlabel('X · mm');ax.set_ylabel('Y · mm');ax.grid(alpha=.12)
  axes[0].set_xlim(lo[0]-2,hi[0]+2);axes[0].set_ylim(lo[1]-2,hi[1]+2);axes[0].set_title('Whole native case · underside plan')
  axes[1].set_xlim(qlo[0]-7,qhi[0]+7);axes[1].set_ylim(qlo[1]-7,qhi[1]+7);axes[1].set_title('Actual conductor detail')
  fig.suptitle(label+'\n'+f'{r["length_mm"]:.1f} mm CAD path · native swept conductor · Z{section_z:.2f} case section\nPROVISIONAL · actual terminals and physical slack must be checked',fontsize=18,fontweight='bold',color='#20354d')
  h=[Patch(fc=color,label='Actual native swept wire'),Patch(fc='#ced5df',label='Actual case material at section')]
  if hardware:h.append(Patch(fc='#7398ab',label='Actual native hardware mesh projections'))
  axes[1].legend(handles=h,loc='upper center',bbox_to_anchor=(.5,-.12),frameon=False,fontsize=9)
  png=out/(n+'.png');fig.savefig(png,dpi=125);plt.close(fig)
  report['wires'].append(dict(name=n,caption=label,centerline_mm=r['length_mm'],minimum_arc_radius_mm=r.get('minimum_arc_radius_mm'),wire=meta(f),image=meta(png),cut_length='Measure physical endpoints and service loop; CAD path excludes arbitrary trim allowance.'))
 (out/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
