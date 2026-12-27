"""Blender/Cycles scene for one exact-base native STL; no model edits."""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1 :]
mesh_path, output_path, part = Path(args[0]), Path(args[1]), args[2]
output_path.parent.mkdir(parents=True, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.wm.stl_import(filepath=str(mesh_path))
models = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if len(models) != 1:
    raise RuntimeError(f"expected one imported native mesh, got {len(models)}")
model = models[0]
model.name = f"canonical joined Porta John 42 | {part} native full-lower mesh"
model.data.name = f"CI exact-base {part}.stl import"

mat = bpy.data.materials.new("Graphite polymer | presentation material")
mat.diffuse_color = (0.22, 0.36, 0.39, 1.0)
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs["Base Color"].default_value = (0.22, 0.36, 0.39, 1.0)
bsdf.inputs["Metallic"].default_value = 0.12
bsdf.inputs["Roughness"].default_value = 0.31
model.data.materials.clear()
model.data.materials.append(mat)

corners = [model.matrix_world @ Vector(corner) for corner in model.bound_box]
minimum = Vector(tuple(min(v[i] for v in corners) for i in range(3)))
maximum = Vector(tuple(max(v[i] for v in corners) for i in range(3)))
center = (minimum + maximum) * 0.5
span = max(maximum[i] - minimum[i] for i in range(3))

floor_mat = bpy.data.materials.new("Matte studio floor")
floor_mat.diffuse_color = (0.04, 0.055, 0.065, 1.0)
floor_mat.use_nodes = True
floor_mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.035, 0.05, 0.058, 1.0)
floor_mat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
bpy.ops.mesh.primitive_plane_add(size=span * 3.2, location=(center.x, center.y, minimum.z - span * 0.015))
floor = bpy.context.object
floor.name = "studio floor | not product geometry"
floor.data.materials.append(floor_mat)

world = bpy.data.worlds.new("dark studio")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.12, 0.15, 0.17, 1.0)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
bpy.context.scene.world = world

def area(name, location, energy, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (center - obj.location).to_track_quat("-Z", "Y").to_euler()

area("key softbox", center + Vector((span * 0.2, -span * 0.65, span * 1.15)), 52000, span * 0.65, (0.76, 0.88, 1.0))
area("warm fill", center + Vector((-span * 0.8, span * 0.4, span * 0.65)), 38000, span * 0.7, (1.0, 0.72, 0.5))
area("rim", center + Vector((span * 0.6, span * 0.8, span * 0.9)), 42000, span * 0.55, (0.35, 0.75, 1.0))

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 8
scene.cycles.use_denoising = True
scene.render.resolution_x = 1280
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.view_settings.view_transform = "AgX"
scene.render.film_transparent = False

camera_data = bpy.data.cameras.new("presentation camera")
camera = bpy.data.objects.new("presentation camera", camera_data)
bpy.context.collection.objects.link(camera)
camera_data.type = "ORTHO"
camera_data.ortho_scale = span * 1.40
scene.camera = camera

direction = Vector((1.05, -1.25, 1.6))
camera.location = center + direction.normalized() * span * 1.65
camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
scene.render.filepath = str(output_path)
bpy.ops.render.render(write_still=True)
print(f"rendered {scene.render.filepath}")
