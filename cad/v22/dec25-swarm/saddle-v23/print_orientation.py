"""Source print transform reconstruction. No reference geometry used for generated cap.
Non-print cap is assembly canonical, positive-Y toroidal dish aligns audited source.
FS Transform4 rotates 180° about stem axis before Transform1 (102° about
Frontplane's sketch-6 horizontal line) and translations 8.55+.4mm.
Non-print reference may already include Transform4; source print transforms
are evaluated as two signed X tilts. Drop generated print mesh to bed.
"""
import cadquery as cq,sys,json
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from pathlib import Path
V=cq.Vector
def bbox(s):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False);return b.Get()
def orient(s,angle=102,flip=False):
 if flip:s=s.rotate((0,0,0),(0,0,1),180)
 if angle:s=s.rotate((0,0,0),(1,0,0),angle)
 b=bbox(s);return s.translate((0,0,-b[2])),b
if __name__=='__main__':
 s=cq.importers.importStep(sys.argv[1]).solids().val()
 out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
 info=[]
 for angle,flip,label in [(0,False,'upright'),(102,False,'source-102'),(-102,False,'source-minus102'),(102,True,'source-flip-102')]:
  a,b=orient(s,angle,flip);actual=bbox(a)
  file=out/(label+'.stl')
  a.exportStl(str(file),.015,.1,relative=False)
  print(label,'valid',a.isValid(),len(a.Solids()),'pre-drop bbox',b,'dropped',actual,flush=True)
  info.append({'label':label,'rotate_x':angle,'flip_stem_z':flip,'pre_drop_bbox':b,'bed_bbox':actual,'source_translation_z':8.95,'source_translated_min_z':b[2]+8.95})
 (out/'orientation.json').write_text(json.dumps(info,indent=2))
