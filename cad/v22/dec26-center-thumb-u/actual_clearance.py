from pathlib import Path
import cadquery as cq,json
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
def load(p):return cq.importers.importStep(str(p)).val()
a=load('out/thumb-native-center-tool.step');b=load('../center-battery-m4-successor/out/battery-m4-new-tool-world.step');d=BRepExtrema_DistShapeShape(a.wrapped,b.wrapped);d.Perform();assert d.IsDone();r={'min_distance_mm':d.Value(),'point_on_thumb_tool':[d.PointOnShape1(1).X(),d.PointOnShape1(1).Y(),d.PointOnShape1(1).Z()],'point_on_battery_tool':[d.PointOnShape2(1).X(),d.PointOnShape2(1).Y(),d.PointOnShape2(1).Z()],'reason':'AABB+1mm guard overlaps; exact shape clearance distance determined independently'};print(r,flush=True);Path('out/thumb-battery-actual-clearance.json').write_text(json.dumps(r,indent=2))
