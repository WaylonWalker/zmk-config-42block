"""Source cavity-constrained placeholder volumes ONLY, not purchased PCB dimensions."""
from positive_holder import *
from pathlib import Path
# Native holder source pocket 18×34 and 4mm depth. Explicit illustrative board envelope
# 0.10mm edge clearance each side, standard assumed 1.6mm thick (not measured PCB).
board=box(17.8,33.8,1.6,0,0,3.05)
# Native source port opening 9x3.5, USB notch11x1.3. Illustrative capsule
# connector clearance volume 8.6x3.1 centered z=4.75 in source local Y axis.
# Render as a clearance envelope, not metal contact geometry, no OEM model.
wire=cq.Workplane('XZ',origin=(0,-18.7,4.75)).slot2D(8.6,3.1,0).val()
# Workplane XZ normal −Y, extrude towards inside +Y manually.
port=cq.Solid.extrudeLinear(wire,[],V(0,2.0,0))
O=Path('out-v2');holder=cq.importers.importStep(str(O/'nrf-holder-source-local.step')).val()
for name,s in [('nrf-board-envelope',board),('usb-connector-envelope',port)]:
 w=placed(s);cq.exporters.export(w,str(O/(name+'.step')));cq.exporters.export(w,str(O/(name+'.stl')),tolerance=.025,angularTolerance=.1); print(name,'local holder overlap',s.intersect(holder).Volume(),flush=True)
