"""Prepare validated successful engineering proof archives for an unpublished release draft."""
import argparse,json,shutil
from pathlib import Path
from publish_gallery import validate_artifact
from variants import VARIANTS

def main():
 a=argparse.ArgumentParser();a.add_argument('--incoming',type=Path,required=True);a.add_argument('--sha',required=True);a.add_argument('--run-id',required=True);a.add_argument('--output',type=Path,required=True);x=a.parse_args();x.output.mkdir(exist_ok=True);rows=[]
 for name in VARIANTS:
  p=x.incoming/('gallery-'+name)
  if not p.is_dir():continue
  m=validate_artifact(p,x.sha,x.run_id)
  if m['variant']!=name:raise ValueError('variant/archive mismatch')
  shutil.copy2(p/m['archive']['name'],x.output/m['archive']['name']);rows.append(m)
 if not rows:raise RuntimeError('no successful engineering proof archive')
 (x.output/'proof-index.json').write_text(json.dumps({'source_sha':x.sha,'run_id':x.run_id,'engineering_preview_only':True,'print_eligible':False,'native_label_verified':False,'variants':rows},indent=2));(x.output/'RELEASE-NOTES.md').write_text('# Engineering preview only\n\nNative outputs are not a production keyboard kit, slicer certification, firmware or full assembly. Current native part/revision labels and print eligibility are not verified. Representative geometry is intentionally not fully populated.\n\nSource '+x.sha+'\n\n'+'\n'.join('- '+m['title']+': '+m['caption'] for m in rows)+'\n')
if __name__=='__main__':main()
