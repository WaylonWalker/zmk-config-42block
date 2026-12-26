"""Separate reference 13-position nice!nano v2 geometry in actual Macro15
native mounted source sled. Physical board variant not confirmed.
"""
from pathlib import Path
import sys,cadquery as cq,json
sys.path[:0]=['.'];from narrow_merged import overlap,bbox,valid
R=Path('..');D=Path('power-harness/reference13');D.mkdir(exist_ok=True);N=R/'recovered-positive-hardware/out/nrf-v2-ref13-reference-13-position';ld=lambda p:cq.importers.importStep(str(p)).val()
def pose(q):return q.translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
h=ld(D.parent/'macro-nrf-holder.step');b=ld(D.parent/'v2/native-body-front-crop.step');r={'scope':'reference nice!nano v2 official relative pin order and native representative 13-position CAD; not confirmed owner board','parts':{}}
for k in ['pcb','gold','metal','chip','cream']:
 q=pose(ld(N/f'nrf-v2-ref13-installed-{k}.step'));r['parts'][k]={'bounds':bbox(q),'actual_holder_overlap':overlap(h,q),'actual_source_case_local_overlap':overlap(b,q)};print(k,r['parts'][k],flush=True);cq.exporters.export(q,str(D/f'ref13-macro-{k}.step'));q.exportStl(str(D/f'ref13-macro-{k}.stl'),.025,.1)
# Official user-facing reference placement relative order; absolute symmetric
# 13-position pitch is a native estimate, not caliper-measured hardware.
labels={'left':['B−/GND','D1/P0.06','D0/P0.08','GND','GND','D2/P0.17','D3/P0.20','D4/P0.22','D5/P0.24','D6/P1.00','D7/P0.11','D8/P1.04','D9/P1.06'],'right':['B+','RAW/B+','GND','RESET','3V3','D21/P0.31','D20/P0.29','D19/P0.02','D18/P1.15','D15/P1.13','D14/P1.11','D16/P0.10','D10/P0.09']}
r['pad_proxy_centers']=[{'side':side,'label':label,'xy_mm':[x,-87.14+2.54*i],'board_underside_z':2.54,'official_relative_index':i}for side,x in [('left',-43.62),('right',-28.38)]for i,label in enumerate(labels[side])];r['sources']=['https://nicekeyboards.com/docs/nice-nano/pinout-schematic/','https://github.com/zmkfirmware/zmk/blob/main/app/module/boards/nicekeyboards/nice_nano/arduino_pro_micro_pins.dtsi'];(D/'reference13-fit.json').write_text(json.dumps(r,indent=2))
