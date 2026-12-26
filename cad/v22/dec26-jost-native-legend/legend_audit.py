"""Independent adaptive mass and directed exact native BRep equivalence + raw topology + projected stroke screen."""
from pathlib import Path
import sys,json,math
import cadquery as cq,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt,maximum_filter,binary_opening,label
R=Path(__file__).resolve().parent;S=R.parent
sys.path.insert(0,str(S/'center-hardware'))
from mesh_audit import mesh_audit
def load(p):s=cq.importers.importStep(str(p)).val();assert s.isValid(),p;return s
def vol(s):return sum(x.Volume(1e-8) for x in s.Solids())
def width_screen(path,pix=.02):
 a=np.fromfile(path,dtype=np.dtype([('n','<f4',(3,)),('p','<f4',(3,3)),('attr','<u2')]),offset=84)['p'][:,:,:2]
 lo=a.reshape(-1,2).min(0)-.08;hi=a.reshape(-1,2).max(0)+.08
 w,h=np.ceil((hi-lo)/pix).astype(int)+1
 im=Image.new('1',(int(w),int(h)),0);d=ImageDraw.Draw(im)
 for t in a:
  pts=(t-lo)/pix;d.polygon([tuple(p) for p in pts],fill=1)
 q=np.array(im.convert('L'))>0;D=distance_transform_edt(q)*pix
 ridge=q&(D>=maximum_filter(D,size=3)-1e-8)
 vals=2*D[ridge]
 def test(nozzle):
  r=nozzle/2;N=int(math.ceil(r/pix));y,x=np.ogrid[-N:N+1,-N:N+1];disk=(x*x+y*y)*pix*pix<=r*r+1e-12
  opened=binary_opening(q,structure=disk)
  return dict(nozzle_mm=nozzle,retained_projected_area_percent=100*opened.sum()/q.sum(),before_components=int(label(q)[1]),after_components=int(label(opened)[1]))
 return dict(path=path.name,raster_mm=pix,projected_area_mm2=float(q.sum()*pix*pix),ridge_min_width_mm=float(vals.min()) if len(vals) else 0,ridge_p5_width_mm=float(np.quantile(vals,.05)) if len(vals) else 0,ridge_median_width_mm=float(np.median(vals)) if len(vals) else 0,nozzle_screens=[test(.4),test(.2)],limitations='Native glyph STL projection raster. Min ridge includes tiny corner endpoints; opening estimates loss of features at nozzle scale, not actual slicer or extrusion width.')
def main():
 for profile,sub,capfile in [('standard','standard-U','standard-cap-poles/standard-v22-transverse-direct.step'),('saddle','saddle-LAlt','saddle-cap/transverse-sphere/native-saddle-transverse.step')]:
  p=R/'inlay-proof'/sub
  basefile=p/'cap-with-inlay-recess.step'
  if not basefile.exists():continue
  cap=load(S/capfile);base=load(basefile);colors=[load(x) for x in sorted(p.glob('*-legend-*.step'))];print(profile,'loaded true native geometry',flush=True)
  allparts=[base,*colors];q=base
  for a in colors:q=q.fuse(a).clean();assert q.isValid()
  old_minus=cap.cut(q);new_minus=q.cut(cap)
  # Valid directed exact Boolean, zero material discrepancies.
  values=dict(old_minus_reassembled_valid=old_minus.isValid(),reassembled_minus_old_valid=new_minus.isValid(),old_minus_reassembled_mm3=vol(old_minus),reassembled_minus_old_mm3=vol(new_minus),adaptive_cap_mm3=vol(cap),adaptive_recombined_mm3=vol(q),adaptive_sum_mm3=sum(vol(s) for s in allparts),base_legend_overlap_mm3=[vol(base.intersect(s)) for s in colors],glyph_outside_cap_mm3=[vol(s.cut(cap)) for s in colors],recombined_valid=q.isValid(),recombined_solids=len(q.Solids()))
  print(profile,values,flush=True)
  raw=[]
  for x in sorted(p.glob('*.stl')):
   a=mesh_audit(x);a['file']=x.name;a['raw_closed_topology_no_faults']=not any(a[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'));raw.append(a)
  widths=[width_screen(x) for x in sorted(p.glob('*-legend-*.stl'))]
  result=dict(profile=profile,vol_tol=1e-8,source_boolean=values,raw_topology=raw,projected_stroke=widths,scope='actual native sample only, no physical slicer/print certification')
  (p/'independent-inlay-audit.json').write_text(json.dumps(result,indent=2))
  print('raw',raw,'strokes',widths,flush=True)
if __name__=='__main__':main()
