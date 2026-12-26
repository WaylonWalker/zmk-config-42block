"""Actual native body/cover/door + common true steel SHCS positives, exterior
underside. Bosses visibly distinct, no generated-image alteration."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector
P=Path('narrow-merged/original-plate-recess-successor');B=Path('narrow-merged/owner-slack-successor');J=Path('../joint-m4/direct-seam-study/common-m4-shcs');D=Path('visual');bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(n,c):m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
bodymat=mat('Charcoal body',(.07,.11,.13));covermat=mat('Bronze cover',(.47,.31,.18));door=mat('Battery access',(.49,.34,.2));metal=mat('Black oxide steel',(.22,.25,.28))
def imp(p,n,m,loc=(0,0,0)):
 bpy.ops.wm.stl_import(filepath=str(p.resolve()));o=bpy.context.object;o.name=n;o.location=loc;o.data.materials.clear();o.data.materials.append(m);return o
b=imp(B/'case-RAW-REVIEW.stl','Actual body',bodymat);c=imp(P/'bottom-cover-RAW-REVIEW.stl','Actual 2mm external cover',covermat,(0,0,-2));d=imp(P/'battery-door-RAW-REVIEW.stl','Actual battery door',door,(0,0,-2));s=[]
for k,(x,y) in enumerate([(-38,49.5),(38,49.5),(10,-83.5),(49,-83.5),(44.5,-53.5)]):
 if not s:o=imp(J/'socket-head-major-envelope.stl','Actual native M4x8 SHCS',metal,(x,y,2.45))
 else:o=s[0].copy();o.data=s[0].data;bpy.context.collection.objects.link(o);o.location=(x,y,2.45)
 s.append(o)
scene=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=225;scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=1400;scene.render.resolution_y=1240;scene.render.resolution_percentage=100;scene.world.color=(.15,.18,.21);sh=scene.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.7;sh.curvature_valley_factor=1.6;sh.show_specular_highlight=True;sh.background_type='WORLD';scene.view_settings.view_transform='Standard'
cam.location=(0,-45,-260);cam.rotation_euler=(Vector((-1,-17,0))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str((D/'narrow-original-profile-M4-exterior.png').resolve());bpy.ops.render.render(write_still=True)
# Exploded underside with actual screws hanging away from their holes.
c.location.z=-26;d.location.z=-26
for o in s:o.location.z=-38
cam.data.ortho_scale=240;cam.location=(145,-230,-200);cam.rotation_euler=(Vector((0,-17,-9))-cam.location).to_track_quat('-Z','Y').to_euler();scene.render.filepath=str((D/'narrow-original-profile-M4-exploded.png').resolve());bpy.ops.render.render(write_still=True)
