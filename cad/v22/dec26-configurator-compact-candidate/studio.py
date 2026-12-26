"""Blender Cycles studio render of generated CAD STL. No fabricated visual geometry."""
import bpy, sys, math
from mathutils import Vector
from pathlib import Path
args=sys.argv[sys.argv.index("--")+1:]
src,dst,quality=args[:3]
material=args[3] if len(args)>3 else "slate"
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.wm.stl_import(filepath=str(Path(src).resolve()))
model=bpy.context.object; model.name="Native CAD plate"
# mm STL units normalized around mesh center for controllable render.
coords=[model.matrix_world @ v.co for v in model.data.vertices]
lo=Vector(tuple(min(v[i] for v in coords) for i in range(3)))
hi=Vector(tuple(max(v[i] for v in coords) for i in range(3)))
span=max(hi.x-lo.x,hi.y-lo.y,hi.z-lo.z)
center=(lo+hi)/2
for v in model.data.vertices:
    v.co=(v.co-center)/span
model.location.z=(hi.z-lo.z)/span/2 + .012
# Leave the exported geometry unmodified; only render material and transform.
def mat(name,color,roughness,metallic=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Roughness"].default_value=roughness
    bs.inputs["Metallic"].default_value=metallic
    return m
palette={"slate":("Slate-blue",(.045,.18,.26)),"charcoal":("Charcoal",(.035,.040,.05)),"ivory":("Warm ivory",(.70,.61,.45))}
label,color=palette[material]
model.data.materials.append(mat(label+" printed polymer",color,.32,.08))
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,0))
floor=bpy.context.object;floor.name="Studio sweep";floor.data.materials.append(mat("Warm charcoal floor",(.12,.13,.145),.64))
def aim(obj,point):
    obj.rotation_euler=(Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name,xyz,power,size,color):
    data=bpy.data.lights.new(name,'AREA');data.energy=power;data.shape='DISK';data.size=size;data.color=color
    ob=bpy.data.objects.new(name,data);bpy.context.collection.objects.link(ob);ob.location=xyz;aim(ob,(0,0,0))
area("Large key",(-1.1,-1.5,2.2),100,1.4,(1,.93,.82))
area("Soft fill",(1.6,-.8,1.2),55,1.2,(.75,.88,1))
area("Rim",(-.1,1.8,1.7),120,1.1,(1,.99,.94))
bpy.ops.object.camera_add(location=(1.22,-1.7,1.53));cam=bpy.context.object;aim(cam,(0,0,model.location.z))
cam.data.type='ORTHO'
bpy.context.view_layer.update()
inv=cam.matrix_world.inverted()
pts=[inv @ (model.matrix_world @ v.co) for v in model.data.vertices]
dx=max(v.x for v in pts)-min(v.x for v in pts)
dy=max(v.y for v in pts)-min(v.y for v in pts)
cam.data.ortho_scale=max(dx,dy*4/3)*1.24
sc=bpy.context.scene;sc.camera=cam;sc.render.engine='CYCLES';sc.cycles.device='CPU'
sc.cycles.samples=96 if quality=="studio" else 16;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.025 if quality=="studio" else .08
sc.world.use_nodes=True;sc.world.node_tree.nodes.get("Background").inputs[0].default_value=(.15,.17,.20,1);sc.world.node_tree.nodes.get("Background").inputs[1].default_value=.32
sc.render.resolution_x=1200 if quality=="studio" else 640;sc.render.resolution_y=900 if quality=="studio" else 480;sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX';sc.render.image_settings.file_format='PNG';sc.render.filepath=str(Path(dst).resolve())
bpy.ops.render.render(write_still=True)
