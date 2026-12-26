"""Two genuine native shoulder-offset parameter exercises, not range certification."""
from dataclasses import replace
from family import *
from family_proof import cut,common,valid,placed,make_lower,bounds
from family_rim import build_rim
from pathlib import Path
import json,sys
def main(offset):
 f=replace(PRESETS['wide36'],outward_offset_mm=float(offset))
 # Already-generated native stock is identical for all wide variants.
 stock=cq.importers.importStep('proof/original42/stock.step').solids().val()
 seam=build_seam(f);parts=cut(stock,seam,seam.mirror('YZ')).clean();assert valid(parts,3)
 right=sorted(parts.Solids(),key=lambda s:s.Center().x)[2]
 well,r=build_rounded_well(f);case=cut(right,well);assert valid(case)
 rim,m=build_rim(f);case=cut(case,rim);assert valid(case)
 tool=make_lower();keys=build_layout(f);chosen=keys[0]
 case=cut(case,placed(tool,chosen,'right'));assert valid(case)
 # All nominal cap envelope conservative extent inside stock width.
 from split_stock import envelope
 x0,y0,x1,y1=envelope()
 outer_extent=max(k['x']+rotate(x,y,k['rotation'])[0] for k in keys for x in (x0,x1) for y in (y0,y1))
 report=dict(offset_mm=offset,valid_three_part_split=True,valid_rounded_well=True,valid_1mm_rim=True,representative_actual_switch_valid=True,case_volume_mm3=case.Volume(),conservative_outer_negative_X_extent_mm=outer_extent,stock_right_edge_margin_mm=180-outer_extent,
    note='two discrete proof edits only, not continuous range or complete case hardware validation')
 print(report,flush=True);Path(f'wide-offset-{offset:g}-proof.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main(float(sys.argv[1]))
