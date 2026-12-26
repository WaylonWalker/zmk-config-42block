'''Blender studio of actual generated Akko positive native CAD STL material groups. No image generation, mesh edits, or imported OEM geometry.'''
import bpy,math,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parent;P=R/'out/mx-akko-pro-v2';report=json.loads((P/'mx-measured-manifest.json').read_text())
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
materials={}
def mat(name,rgb,rough=.30,metal=0,trans=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');n.inputs['Base Color'].default_value=tuple((v/255)**2.2 for v in rgb)+(1,);n.inputs['Roughness'].default_value=rough;n.inputs['Metallic'].default_value=metal;n.inputs['Transmission Weight'].default_value=trans;n.inputs['IOR'].default_value=1.49
 return m
materials.update(yellow=mat('Pale creamy yellow molded lower',(230,214,143),.32),stem=mat('Cream yellow dustproof stem',(243,227,151),.28),amber_clear=mat('Clear lightly yellow top shell',(250,241,190),.13,0,.92),metal=mat('Silver spring and pins',(187,194,207),.22,.86),copper=mat('Copper leaf representation',(173,105,55),.27,.80))
objects=[]
for a in report['assets']:
 bpy.ops.wm.stl_import(filepath=str((P/a['file']).resolve()));o=bpy.context.object;o.name=a['material'];o.data.materials.append(materials[a['material']]);objects.append(o)
 # Normal shading only, no geometric rewrite.
 try:bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28))
 except Exception:pass
bpy.context.view_layer.update();vs=[o.matrix_world@Vector(v) for o in objects for v in o.bound_box];lo=Vector(tuple(min(v[i] for v in vs) for i in range(3)));hi=Vector(tuple(max(v[i] for v in vs) for i in range(3)));ctr=(lo+hi)/2;span=max(hi-lo)
parent=bpy.data.objects.new('presentation scale, physical CAD unchanged',None);bpy.context.collection.objects.link(parent)
for o in objects:o.parent=parent
parent.scale=(1/span,)*3;parent.location=(-ctr.x/span,-ctr.y/span,-lo.z/span+.015)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,0));bpy.context.object.data.materials.append(mat('Warm neutral studio floor',(225,226,222),.75))
def aim(o,point):o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,pos,energy,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=pos;aim(o,(0,0,.48))
area('Softbox key',(-1.5,-1.2,2.7),170,1.7,(1,.95,.84));area('Broad fill',(1.9,-.2,1.9),110,1.3,(.85,.93,1));area('Rear transmission rim',(.0,1.7,1.9),190,1.3,(1,.98,.92))
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=24;scene.cycles.use_adaptive_sampling=True;scene.cycles.adaptive_threshold=.035;scene.cycles.use_denoising=False;scene.cycles.max_bounces=12;scene.cycles.transmission_bounces=8
scene.world.use_nodes=True;b=scene.world.node_tree.nodes.get('Background');b.inputs[0].default_value=(.52,.55,.61,1);b.inputs[1].default_value=.5
scene.view_settings.view_transform='AgX';scene.render.image_settings.file_format='PNG';scene.render.resolution_percentage=100;scene.render.threads_mode='FIXED';scene.render.threads=3
bpy.ops.object.camera_add(location=(1.55,-2.35,1.85));cam=bpy.context.object;aim(cam,(0,0,.48));cam.data.type='ORTHO';cam.data.ortho_scale=1.52;scene.camera=cam
scene.render.resolution_x=960;scene.render.resolution_y=800;scene.render.filepath=str(R/'mx-akko-pro-v2-native-transparent-studio.png');bpy.ops.render.render(write_still=True)
cam.location=(.10,-.13,3.0);aim(cam,(0,0,.55));cam.data.ortho_scale=1.2;scene.render.resolution_x=640;scene.render.resolution_y=640;scene.cycles.samples=16;scene.render.filepath=str(R/'mx-akko-pro-v2-native-transparent-top.png');bpy.ops.render.render(write_still=True)
