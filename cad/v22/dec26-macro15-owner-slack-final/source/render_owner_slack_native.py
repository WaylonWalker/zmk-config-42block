"""Native actual solid successor underside, no AI image edits. Optional wire witnesses separately displayed on underside."""
from pathlib import Path
import bpy
from mathutils import Vector
D=Path('narrow-merged/owner-slack-successor');V=Path('visual');bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(n,c):m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
def imp(p,n,m):bpy.ops.wm.stl_import(filepath=str(p.resolve()));o=bpy.context.object;o.name=n;o.data.materials.clear();o.data.materials.append(m);return o
body=imp(D/'case-RAW-REVIEW.stl','Actual native owner pocket successor',mat('case',(.12,.19,.22)))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=195;sc.render.engine='BLENDER_WORKBENCH';sc.render.resolution_x=1400;sc.render.resolution_y=1100;sc.render.resolution_percentage=100;sc.world.color=(.14,.17,.20);sh=sc.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.5;sh.curvature_valley_factor=1.5;sh.show_specular_highlight=True;sh.background_type='WORLD';sc.view_settings.view_transform='Standard';cam.location=(100,-170,-210);cam.rotation_euler=(Vector((0,-18,6))-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str((V/'narrow-owner-slack-native-underside.png').resolve());bpy.ops.render.render(write_still=True)
loop=imp(D/'slack-loop-witness.stl','Native R4 slack loop',mat('blue wire',(.1,.42,.8)));incoming=imp(D/'incoming-wire-witness.stl','Native nRF row wire path',mat('red wire',(.8,.08,.14)));cam.data.ortho_scale=104;cam.location=(15,-100,-130);cam.rotation_euler=(Vector((-34,-35,2))-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=str((V/'narrow-owner-slack-native-wires.png').resolve());bpy.ops.render.render(write_still=True)
