"""Actual CAD geometry exploded visualization; native STL, instances linked,
explicit pose and displacements only; no assembly fit or purchased OEM assertion."""
import bpy,json,math
from pathlib import Path
from mathutils import Vector
here=Path(__file__).resolve().parent
root=here.parents[1]
data=json.loads((here/'exploded-scene.json').read_text())
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
materials={};templates={};objects=[]
def mat(rgb,metal=0,rough=.37):
 key=tuple(rgb)+(metal,rough)
 if key in materials:return materials[key]
 m=bpy.data.materials.new('CAD material '+str(rgb));m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 # CAD palette approximates printed plastic and visual hardware only.
 bs.inputs['Base Color'].default_value=tuple((x/255)**2.2 for x in rgb)+(1,)
 bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 materials[key]=m;return m
for p in data['assets']:
 mesh=root/p['mesh'];key=(str(mesh),tuple(p['rgb']))
 if key in templates:
  o=templates[key].copy();bpy.context.collection.objects.link(o)
 else:
  bpy.ops.wm.stl_import(filepath=str(mesh.resolve()));o=bpy.context.object
  metal=.55 if ('screw' in p['label'].lower() or 'insert-envelope' in p['label']) else .02
  o.data.materials.append(mat(p['rgb'],metal));templates[key]=o
 o.name=p['label']
 o.location=tuple(a+b for a,b in zip(p['pose'],p['explode']))
 o.rotation_euler=(0,0,math.radians(p['yaw']))
 objects.append(o)
bpy.context.view_layer.update()
coords=[o.matrix_world@Vector(v) for o in objects for v in o.bound_box]
lo=Vector(tuple(min(v[i] for v in coords) for i in range(3)));hi=Vector(tuple(max(v[i] for v in coords) for i in range(3)));span=max(hi-lo);ctr=(lo+hi)/2
parent=bpy.data.objects.new('Visual framing only CAD unchanged',None);bpy.context.collection.objects.link(parent)
for o in objects:o.parent=parent
parent.scale=(1/span,)*3;parent.location=(-ctr.x/span,-ctr.y/span,-lo.z/span+.015);bpy.context.view_layer.update()
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,0));bpy.context.object.data.materials.append(mat((45,54,64),0,.7))
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,pos,energy,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=pos;aim(o,(0,0,.25))
area('Large key softbox',(-1.2,-1.2,2.4),125,1.5,(1,.91,.84));area('Cool fill',(1.3,-.7,1.7),95,1.2,(.75,.87,1));area('Rear rim',(.0,1.6,1.5),130,1.0,(1,.95,.88))
z=(hi.z-lo.z)/span/2;bpy.ops.object.camera_add(location=(.14,-2.3,z+1.15));cam=bpy.context.object;aim(cam,(0,0,z));cam.data.type='ORTHO';bpy.context.view_layer.update()
inv=cam.matrix_world.inverted();coords=[inv@(o.matrix_world@Vector(v)) for o in objects for v in o.bound_box];dx=max(v.x for v in coords)-min(v.x for v in coords);dy=max(v.y for v in coords)-min(v.y for v in coords);cam.data.ortho_scale=max(dx,dy*1.42)*1.1
sc=bpy.context.scene;sc.camera=cam;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=48;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.04;sc.cycles.use_denoising=False
sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.15,.17,.20,1);sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.37
sc.render.resolution_x=1420;sc.render.resolution_y=1000;sc.render.resolution_percentage=100;sc.view_settings.view_transform='AgX';sc.render.image_settings.file_format='PNG';sc.render.filepath=str(here/'staged-studio-exploded.png')
print('Actual',len(objects),'native mesh instances. Review only:',data['stage'],flush=True)
bpy.ops.render.render(write_still=True)
