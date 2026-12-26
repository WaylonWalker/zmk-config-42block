"""Actual native three-piece uncut seam stock, exploded visual translation only."""
import bpy,math,sys
from mathutils import Vector
from pathlib import Path
args=sys.argv[sys.argv.index("--")+1:]
folder,out,quality,material,spacing=args
folder=Path(folder);spacing=float(spacing)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,color):
 m=bpy.data.materials.new(name);m.use_nodes=True;bs=m.node_tree.nodes.get("Principled BSDF")
 bs.inputs["Base Color"].default_value=(*color,1);bs.inputs["Roughness"].default_value=.34;bs.inputs["Metallic"].default_value=.04
 return m
side=mat("Printed polymer",{"slate":(.045,.18,.26),"charcoal":(.035,.04,.05),"ivory":(.7,.61,.45)}[material]);centerMat=mat("Graphite polymer",(.075,.09,.11));floorMat=mat("Studio gray",(.12,.13,.145))
objects=[]
# 28 mm exaggerated inspection spacing, NOT the designed cutter gap.
for name,offset,material in [("left",-spacing,side),("center",0,centerMat),("right",spacing,side)]:
 bpy.ops.wm.stl_import(filepath=str((folder/(name+"-stock.stl")).resolve()));o=bpy.context.object;o.name=name.title()+" native uncut stock"
 o.location.x=offset;o.data.materials.append(material);objects.append(o)
bpy.context.view_layer.update()
coords=[o.matrix_world@v.co for o in objects for v in o.data.vertices]
lo=Vector(tuple(min(v[i] for v in coords) for i in range(3)));hi=Vector(tuple(max(v[i] for v in coords) for i in range(3)));span=max(hi-lo);ctr=(lo+hi)/2
root=bpy.data.objects.new("Visual framing transform, no CAD edit",None);bpy.context.collection.objects.link(root)
for o in objects:o.parent=root
root.scale=(1/span,)*3;root.location=(-ctr.x/span,-ctr.y/span,-lo.z/span+.012)
bpy.context.view_layer.update()
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,xyz,power,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color
 o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=xyz;aim(o,(0,0,0))
bpy.ops.mesh.primitive_plane_add(size=200);bpy.context.object.data.materials.append(floorMat)
area("Key",(-1.1,-1.5,2.2),100,1.4,(1,.93,.82));area("Fill",(1.6,-.8,1.2),55,1.2,(.75,.88,1));area("Rim",(-.1,1.8,1.7),120,1.1,(1,.99,.94))
# Elevated front oblique view to reveal interlocking seam outlines.
bpy.ops.object.camera_add(location=(.42,-1.38,2.05));cam=bpy.context.object;aim(cam,(0,0,(hi.z-lo.z)/span/2));cam.data.type='ORTHO';bpy.context.view_layer.update()
inv=cam.matrix_world.inverted();proj=[inv@(o.matrix_world@v.co) for o in objects for v in o.data.vertices]
dx=max(v.x for v in proj)-min(v.x for v in proj);dy=max(v.y for v in proj)-min(v.y for v in proj);cam.data.ortho_scale=max(dx,dy*4/3)*1.16
sc=bpy.context.scene;sc.camera=cam;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=96 if quality=='studio' else 16;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.025 if quality=='studio' else .08
sc.world.use_nodes=True;sc.world.node_tree.nodes.get("Background").inputs[0].default_value=(.15,.17,.20,1);sc.world.node_tree.nodes.get("Background").inputs[1].default_value=.32
sc.render.resolution_x=1200 if quality=='studio' else 640;sc.render.resolution_y=900 if quality=='studio' else 480;sc.render.resolution_percentage=100;sc.view_settings.view_transform='AgX'
sc.render.image_settings.file_format='PNG';sc.render.filepath=str(Path(out).resolve());bpy.ops.render.render(write_still=True)
