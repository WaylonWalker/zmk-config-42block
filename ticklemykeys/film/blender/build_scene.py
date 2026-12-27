#!/usr/bin/env python3
"""Build the iterated Porta John 42 product scene from verified CAD meshes.

Run:
  blender -b -P build_scene.py -- --source DIR --out FILE.blend --shot assembled --still PATH.png
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Euler, Vector


CASE_PARTS = (
    ("artifact/left-full-lower.stl", "PJ_Left", "graphite", "b0782180980647e1283a7d7a146317f252948ee2b8950becca00b66a4f969fdb"),
    ("artifact/right-full-lower.stl", "PJ_Right", "graphite", "0908211411652cc4477e3dc229ba1360641eac87cc4be0dd54feb6ff73c58aad"),
    ("artifact/center-full-lower.stl", "PJ_Center", "cream", "e3c888a8cf599c4e5f18890fdc84eea06ca07129fe547712bc099ecc72bf0bf8"),
)

NATIVE_HASHES = {
    "native/standard-v22-transverse-direct.stl": "23d2374be00ed9f53d2941ea8a407e1188a1fc5efb59629d3339e8e277bb853f",
    "native/native-saddle-transverse.stl": "0a6ec55ccb7fd344daf4f4cc91a4d327b325425535cdec291cd435f4bfdd269a",
    "native/socket-head-illustrative-thread.stl": "a2a3dc9e736f0ed5024ba4d13c1a34bb4cbb3dfce0fe6635e07ee9b7683ebcbb",
    "native/reset-holder-installed.stl": "e2defc2ff101eb70dfda99052ae734defa11fc129ee317bbe7afab2b2d167908",
    "artifact/power-holder-installed.stl": "d5a29063f4b313e87305c1824f92d7a5e4b62b7fe8cd2899be80a750bc8c5f8a",
    "artifact/power-grip-installed.stl": "d0ef4b9acca4a663e79e01ff0b0d2d28fce69b6f4c5a489b587bf4e8149bb488",
    "native/akko-v3/mx-measured-material-yellow.stl": "9e5bec7b310a966b65e61fdd1fc2b49a547c26548f80aa0a55f144f2b1d052eb",
    "native/akko-v3/mx-measured-material-amber_clear.stl": "fda9cae4bda6363779270e0caa4abf177448a3962d2290629eea9b554ac8d1bf",
    "native/akko-v3/mx-measured-material-stem.stl": "628d73fe07e675262333d3bf4da433474196e79b0f45548f4917e6fae70bb4a0",
    "native/akko-v3/mx-measured-material-metal.stl": "a9efad573a8c95d3b31110f7f7bd18eae07583cc61d0523e85c84808e4c91578",
    "native/akko-v3/mx-measured-material-copper.stl": "0dd592873b08d1279729dd10c89db519c0fe259e8837040f41dc77501d3d0eba",
}

GRAPHITE = (0.122, 0.123, 0.127, 1.0)
CREAM = (0.312, 0.286, 0.244, 1.0)
CAP = (0.348, 0.322, 0.274, 1.0)
FLOOR = (0.176, 0.170, 0.160, 1.0)
WORLD = (0.176, 0.170, 0.160, 1.0)
SWITCH_YELLOW = (0.38, 0.34, 0.22, 1.0)
SWITCH_CLEAR = (0.55, 0.50, 0.38, 1.0)
SWITCH_STEM = (0.62, 0.56, 0.42, 1.0)
METAL = (0.28, 0.29, 0.30, 1.0)
COPPER = (0.36, 0.22, 0.12, 1.0)
PCB = (0.05, 0.055, 0.05, 1.0)
GOLD = (0.42, 0.32, 0.14, 1.0)
BATTERY = (0.18, 0.18, 0.19, 1.0)
TAPE = (0.34, 0.28, 0.16, 1.0)

BOARD_CENTER = Vector((0.0, -0.0155, 0.018))
# Documented native layout proxy. Sitting datum is unverified; do not fudge for camera.
CAP_Z_MM = 17.0
SWITCH_EXPLODE_Z_MM = 64.0
CAP_EXPLODE_LIFT_MM = 102.0
CASE_EXPLODE_X_M = 0.108
CASE_EXPLODE_Z_M = 0.040
# Switch install Z is unverified. Reveal them only after caps have lifted,
# starting just above the 23 mm rim so the explode does not fake a seated pose.
SWITCH_REVEAL_Z_MM = 26.0
EXPLODEVID_END = 240
HARDWARE_EXPLODE_OFFSETS = {
    "PJ_PowerHolder": Vector((0.0, -0.072, 0.072)),
    "PJ_PowerGrip": Vector((0.0, -0.102, 0.098)),
    "PJ_ResetHolder": Vector((0.0, 0.078, 0.086)),
    "PJ_NrfHolder": Vector((0.118, -0.018, 0.088)),
    "PJ_NrfPcb": Vector((0.118, -0.018, 0.112)),
    "PJ_NrfGold": Vector((0.118, -0.018, 0.112)),
    "PJ_NrfMetal": Vector((0.118, -0.018, 0.112)),
    "PJ_NrfChip": Vector((0.118, -0.018, 0.112)),
    "PJ_NrfCream": Vector((0.118, -0.018, 0.112)),
    "PJ_BatteryFoil": Vector((-0.132, 0.018, 0.078)),
    "PJ_BatteryTape": Vector((-0.132, 0.018, 0.078)),
    "PJ_BatteryPack": Vector((-0.132, 0.018, 0.078)),
}


def parse_args(argv):
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--source", required=True)
    p.add_argument("--out", required=True)
    p.add_argument(
        "--shot",
        default="assembled",
        choices=(
            "proof",
            "assembled",
            "closeup",
            "exploded",
            "hero",
            "arc",
            "explode",
            "end",
            "explodevid",
        ),
    )
    p.add_argument("--aspect", default="16:9", choices=("16:9", "9:16"))
    p.add_argument("--res", type=int, default=1280)
    p.add_argument("--samples", type=int, default=0)
    p.add_argument("--still", default="")
    p.add_argument("--anim", default="")
    p.add_argument("--frame", type=int, default=0)
    p.add_argument("--frame-end", type=int, default=0)
    return p.parse_args(argv)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.unit_settings.length_unit = "MILLIMETERS"
    return scene


def enable_cycles(scene, samples, still):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.012 if still else 0.02
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 4
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.use_light_tree = True
    scene.cycles.use_animated_seed = True
    scene.render.use_motion_blur = not still
    scene.render.motion_blur_shutter = 0.35
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = -0.22
    scene.display_settings.display_device = "sRGB"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for device in prefs.devices:
        device.use = device.type in {"OPTIX", "CUDA"}


def node_socket(node, identifier, output=False):
    sockets = node.outputs if output else node.inputs
    for socket in sockets:
        if socket.identifier == identifier:
            return socket
    raise KeyError(f"{node.bl_idname} missing socket {identifier}")


def principled(name, color, roughness, metallic=0.0, layers=True, specular=0.08):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["IOR"].default_value = 1.46
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = 0.18 if metallic == 0.0 else 0.0
        if "Sheen Roughness" in bsdf.inputs:
            bsdf.inputs["Sheen Roughness"].default_value = 0.70

    if not layers:
        return mat

    # Part-local Object-Z FDM bands at 0.2 mm after mesh scale is applied.
    # Visualization only. Not a measured scan and not a brushed-metal look.
    coord = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(coord.outputs["Object"], sep.inputs["Vector"])

    pitch = nt.nodes.new("ShaderNodeMath")
    pitch.operation = "DIVIDE"
    pitch.inputs[1].default_value = 0.0002
    nt.links.new(sep.outputs["Z"], pitch.inputs[0])

    wave_in = nt.nodes.new("ShaderNodeMath")
    wave_in.operation = "MULTIPLY"
    wave_in.inputs[1].default_value = math.tau
    nt.links.new(pitch.outputs["Value"], wave_in.inputs[0])

    sine = nt.nodes.new("ShaderNodeMath")
    sine.operation = "SINE"
    nt.links.new(wave_in.outputs["Value"], sine.inputs[0])

    layer = nt.nodes.new("ShaderNodeMath")
    layer.operation = "MULTIPLY_ADD"
    layer.inputs[1].default_value = 0.5
    layer.inputs[2].default_value = 0.5
    nt.links.new(sine.outputs["Value"], layer.inputs[0])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    bump.inputs["Distance"].default_value = 0.000040
    nt.links.new(layer.outputs["Value"], bump.inputs["Height"])

    # Light Z-band albedo so close-ups show layer direction without a metal look.
    band = nt.nodes.new("ShaderNodeMath")
    band.operation = "MULTIPLY_ADD"
    band.inputs[1].default_value = 0.08
    band.inputs[2].default_value = 0.96
    nt.links.new(layer.outputs["Value"], band.inputs[0])
    tint = nt.nodes.new("ShaderNodeMix")
    tint.data_type = "RGBA"
    tint.blend_type = "MULTIPLY"
    node_socket(tint, "Factor_Float").default_value = 1.0
    node_socket(tint, "A_Color").default_value = color
    combine = nt.nodes.new("ShaderNodeCombineColor")
    nt.links.new(band.outputs["Value"], combine.inputs["Red"])
    nt.links.new(band.outputs["Value"], combine.inputs["Green"])
    nt.links.new(band.outputs["Value"], combine.inputs["Blue"])
    nt.links.new(combine.outputs["Color"], node_socket(tint, "B_Color"))
    nt.links.new(node_socket(tint, "Result_Color", output=True), bsdf.inputs["Base Color"])

    micro = nt.nodes.new("ShaderNodeTexNoise")
    micro.inputs["Scale"].default_value = 1800.0
    micro.inputs["Detail"].default_value = 2.0
    micro.inputs["Roughness"].default_value = 0.45
    nt.links.new(coord.outputs["Object"], micro.inputs["Vector"])

    rough = nt.nodes.new("ShaderNodeMath")
    rough.operation = "MULTIPLY_ADD"
    rough.inputs[1].default_value = 0.05
    rough.inputs[2].default_value = roughness
    nt.links.new(micro.outputs["Fac"], rough.inputs[0])
    nt.links.new(rough.outputs["Value"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def import_stl(path: Path, name: str):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(
        filepath=str(path),
        global_scale=0.001,
        use_scene_unit=False,
        forward_axis="Y",
        up_axis="Z",
    )
    imported = [obj for obj in bpy.data.objects if obj not in before]
    if not imported:
        raise RuntimeError(f"STL import failed: {path}")
    obj = imported[0]
    obj.name = name
    obj.data.name = name
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    # STL import keeps millimetre vertices and a 0.001 object scale.
    # Apply scale so Object coordinates are metres for the 0.2 mm layer shader.
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    # Keep planar faces crisp and smooth only shallow fillet angles.
    try:
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28.0))
    except Exception:
        bpy.ops.object.shade_flat()
    obj.select_set(False)
    return obj


def checked_import(source: Path, rel: str, name: str, expected: str | None):
    path = source / rel
    digest = sha256_file(path)
    if expected and digest != expected:
        raise RuntimeError(f"Hash mismatch for {rel}: {digest}")
    return import_stl(path, name), digest


def link_instance(src, name, loc, rot_z=0.0):
    obj = src.copy()
    obj.data = src.data
    obj.name = name
    obj.location = loc
    obj.rotation_euler = Euler((0.0, 0.0, rot_z))
    obj.hide_render = False
    obj.hide_viewport = False
    bpy.context.collection.objects.link(obj)
    return obj


def look_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def add_area(name, loc, target, size, size_y, energy, color, spread_deg):
    light = bpy.data.lights.new(name, "AREA")
    light.shape = "RECTANGLE"
    light.size = size
    light.size_y = size_y
    light.energy = energy
    light.color = color
    if hasattr(light, "spread"):
        light.spread = math.radians(spread_deg)
    if hasattr(light, "use_shadow"):
        light.use_shadow = True
    cycles = getattr(light, "cycles", None)
    if cycles is not None and hasattr(cycles, "use_multiple_importance_sampling"):
        cycles.use_multiple_importance_sampling = True
    obj = bpy.data.objects.new(name, light)
    obj.location = loc
    look_at(obj, target)
    bpy.context.collection.objects.link(obj)
    return obj


def add_cyc():
    mesh = bpy.data.meshes.new("Cyc")
    bm = bmesh.new()
    width = 3.6
    y0 = -2.4
    y_curve = 0.55
    radius = 0.72
    wall_top = 1.55
    segs_x = 24
    segs_curve = 16
    rows = []
    xs = [-width / 2 + width * i / segs_x for i in range(segs_x + 1)]
    ys = [y0 + (y_curve - y0) * i / 10 for i in range(11)]
    for y in ys:
        rows.append([bm.verts.new((x, y, 0.0)) for x in xs])
    for i in range(1, segs_curve + 1):
        ang = (math.pi / 2) * i / segs_curve
        y = y_curve + radius * math.sin(ang)
        z = radius * (1.0 - math.cos(ang))
        rows.append([bm.verts.new((x, y, z)) for x in xs])
    rows.append([bm.verts.new((x, y_curve + radius, wall_top)) for x in xs])
    for r in range(len(rows) - 1):
        for c in range(segs_x):
            bm.faces.new((rows[r][c], rows[r][c + 1], rows[r + 1][c + 1], rows[r + 1][c]))
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("Cyc", mesh)
    bpy.context.collection.objects.link(obj)
    mat = bpy.data.materials.new("Cyc_mat")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = FLOOR
    bsdf.inputs["Roughness"].default_value = 0.78
    obj.data.materials.append(mat)
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def make_camera(name, loc, target, lens, fstop):
    cam = bpy.data.cameras.new(name)
    cam.lens = lens
    cam.sensor_width = 36.0
    cam.sensor_fit = "HORIZONTAL"
    cam.dof.use_dof = True
    cam.dof.aperture_fstop = fstop
    cam.dof.focus_distance = (Vector(target) - Vector(loc)).length
    cam.clip_start = 0.005
    cam.clip_end = 20.0
    obj = bpy.data.objects.new(name, cam)
    obj.location = loc
    look_at(obj, target)
    bpy.context.collection.objects.link(obj)
    return obj


def set_resolution(scene, aspect, long_edge):
    if aspect == "16:9":
        scene.render.resolution_x = long_edge
        scene.render.resolution_y = int(round(long_edge * 9 / 16))
    else:
        scene.render.resolution_y = long_edge
        scene.render.resolution_x = int(round(long_edge * 9 / 16))
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False


def keyframe_loc_rot(obj, frame, loc, target):
    obj.location = loc
    look_at(obj, target)
    obj.keyframe_insert("location", frame=frame)
    obj.keyframe_insert("rotation_euler", frame=frame)
    if obj.data and hasattr(obj.data, "dof"):
        obj.data.dof.focus_distance = (Vector(target) - Vector(loc)).length
        obj.data.keyframe_insert("dof.focus_distance", frame=frame)


def iter_fcurves(action):
    if action is None:
        return
    if hasattr(action, "fcurves"):
        yield from action.fcurves
        return
    for layer in getattr(action, "layers", []):
        for strip in layer.strips:
            for bag in getattr(strip, "channelbags", []):
                yield from bag.fcurves


def animated_actions(obj):
    ad = obj.animation_data
    if not ad:
        return []
    actions = []
    if ad.action:
        actions.append(ad.action)
    for track in getattr(ad, "nla_tracks", []):
        for strip in track.strips:
            if strip.action:
                actions.append(strip.action)
    return actions


def ease_fcurves(obj):
    seen = set()
    for action in animated_actions(obj):
        if action in seen:
            continue
        seen.add(action)
        for fc in iter_fcurves(action):
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.easing = "EASE_IN_OUT"


def clamp_fcurves(obj):
    seen = set()
    for action in animated_actions(obj):
        if action in seen:
            continue
        seen.add(action)
        for fc in iter_fcurves(action):
            stepped = fc.data_path in {"hide_render", "hide_viewport"}
            for kp in fc.keyframe_points:
                if stepped:
                    kp.interpolation = "CONSTANT"
                else:
                    kp.interpolation = "BEZIER"
                    kp.handle_left_type = "AUTO_CLAMPED"
                    kp.handle_right_type = "AUTO_CLAMPED"


def key_hide(obj, frame, hidden):
    obj.hide_render = hidden
    obj.hide_viewport = hidden
    obj.keyframe_insert("hide_render", frame=frame)
    obj.keyframe_insert("hide_viewport", frame=frame)


def ramp_location(obj, start, end, frames, fractions=(0.0, 0.12, 0.78, 1.0), hold_end=EXPLODEVID_END):
    start = Vector(start)
    end = Vector(end)
    obj.location = start
    obj.keyframe_insert("location", frame=1)
    for frame, amount in zip(frames, fractions):
        obj.location = start.lerp(end, amount)
        obj.keyframe_insert("location", frame=frame)
    obj.location = end
    obj.keyframe_insert("location", frame=hold_end)
    clamp_fcurves(obj)


def report_bounds(parts):
    report = {}
    for obj in parts:
        corners = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
        xs = [c.x for c in corners]
        ys = [c.y for c in corners]
        zs = [c.z for c in corners]
        report[obj.name] = {
            "min_mm": [min(xs) * 1000, min(ys) * 1000, min(zs) * 1000],
            "max_mm": [max(xs) * 1000, max(ys) * 1000, max(zs) * 1000],
            "tris": len(obj.data.polygons),
        }
    print("BOUNDS", json.dumps(report))
    return report


def setup_studio(explodevid=False):
    add_cyc()
    target = BOARD_CENTER
    # Large diffused softbox, subtle fill, narrow rim. Soft contact, not a hard pool.
    add_area("Softbox", (-0.55, -0.35, 0.95), target, 1.80, 1.20, 6.6, (1.0, 0.97, 0.93), 155)
    add_area("Fill", (0.62, -0.48, 0.38), target, 1.35, 0.95, 3.15, (0.94, 0.96, 1.0), 165)
    add_area("Bounce", (-0.10, -0.72, 0.22), target, 1.50, 0.78, 1.85, (0.96, 0.95, 0.92), 165)
    add_area("FrontFill", (0.02, -0.88, 0.16), target, 1.70, 0.55, 1.70, (0.97, 0.96, 0.93), 170)
    rim_energy = 1.45 if explodevid else 0.95
    add_area("Rim", (0.08, 0.62, 0.42), target, 0.70, 0.08, rim_energy, (1.0, 0.98, 0.95), 28)
    if explodevid:
        # Narrow strip for a travelling highlight. Shine comes from the moving
        # source, not from turning printed plastic glossy.
        add_area("Sweep", (-0.34, -0.22, 0.42), target, 0.16, 1.25, 0.40, (1.0, 0.97, 0.92), 32)
        cyc = bpy.data.objects.get("Cyc")
        if cyc and cyc.data.materials:
            cyc.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
                0.128,
                0.124,
                0.116,
                1.0,
            )
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    if explodevid:
        bg.inputs["Color"].default_value = (0.118, 0.114, 0.108, 1.0)
        bg.inputs["Strength"].default_value = 0.28
    else:
        bg.inputs["Color"].default_value = WORLD
        bg.inputs["Strength"].default_value = 0.38


def camera_for_explodevid(aspect, end=False):
    portrait = aspect == "9:16"
    if portrait:
        if end:
            return Vector((0.02, -0.68, 0.90)), Vector((0.0, -0.01, 0.086)), 50.0, 8.0
        return Vector((0.10, -0.36, 0.46)), Vector((0.0, -0.016, 0.024)), 50.0, 7.1
    if end:
        return Vector((0.03, -0.92, 0.60)), Vector((0.0, -0.01, 0.084)), 56.0, 8.5
    return Vector((-0.18, -0.64, 0.33)), Vector((0.0, -0.016, 0.022)), 56.0, 7.1


def camera_for(shot, aspect):
    portrait = aspect == "9:16"
    if shot == "explodevid":
        return camera_for_explodevid(aspect, end=False)
    if shot == "closeup":
        if portrait:
            return Vector((-0.096, -0.118, 0.072)), Vector((-0.076, -0.010, 0.014)), 82.0, 8.0
        return Vector((-0.142, -0.128, 0.062)), Vector((-0.088, -0.018, 0.014)), 85.0, 9.0
    if shot == "exploded":
        if portrait:
            return Vector((0.02, -0.66, 0.88)), Vector((0.0, -0.01, 0.082)), 52.0, 8.0
        return Vector((0.02, -0.90, 0.58)), Vector((0.0, -0.01, 0.078)), 58.0, 9.0
    if shot == "proof":
        if portrait:
            return Vector((0.09, -0.30, 0.42)), Vector((0.0, -0.02, 0.02)), 52.0, 7.1
        return Vector((-0.22, -0.78, 0.34)), Vector((0.0, -0.02, 0.02)), 70.0, 7.1
    # assembled / hero / end / arc / explode fallback
    if portrait:
        # Dedicated diagonal overhead, larger product, title-safe margins.
        return Vector((0.118, -0.272, 0.428)), Vector((0.0, -0.018, 0.02)), 49.0, 8.0
    return Vector((-0.20, -0.86, 0.38)), Vector((0.0, -0.016, 0.02)), 72.0, 8.0


def setup_camera(scene, shot, aspect):
    loc, target, lens, fstop = camera_for(shot, aspect)
    cam = make_camera("Camera", loc, target, lens, fstop)
    scene.camera = cam
    if shot == "proof":
        scene.frame_start = 1
        scene.frame_end = 72
        end_loc = loc + Vector((0.03, 0.05, -0.02))
        keyframe_loc_rot(cam, 1, loc, target)
        keyframe_loc_rot(cam, 72, end_loc, target)
        ease_fcurves(cam)
    elif shot == "explodevid":
        scene.frame_start = 1
        scene.frame_end = EXPLODEVID_END
    elif shot in {"arc", "explode", "end", "hero"}:
        scene.frame_start = 1
        scene.frame_end = 96
    else:
        scene.frame_start = 1
        scene.frame_end = 1
    return cam


def load_layout(source: Path):
    data = json.loads((source / "native/native-cap-layout.json").read_text())
    placements = data["placements"]
    if len(placements) != 42:
        raise RuntimeError(f"Expected 42 cap placements, got {len(placements)}")
    return placements


def hide_template(obj):
    obj.hide_render = True
    obj.hide_viewport = True


def place_caps(source, mats, placements, exploded):
    standard, _ = checked_import(
        source, "native/standard-v22-transverse-direct.stl", "CAP_STANDARD_SRC", NATIVE_HASHES["native/standard-v22-transverse-direct.stl"]
    )
    saddle, _ = checked_import(
        source, "native/native-saddle-transverse.stl", "CAP_SADDLE_SRC", NATIVE_HASHES["native/native-saddle-transverse.stl"]
    )
    standard.data.materials.append(mats["cap"])
    saddle.data.materials.append(mats["cap"])
    hide_template(standard)
    hide_template(saddle)
    caps = []
    for item in placements:
        src = standard if item["profile"] == "standard" else saddle
        z = CAP_Z_MM + (CAP_EXPLODE_LIFT_MM if exploded else 0.0)
        loc = Vector((item["x"] / 1000.0, item["y"] / 1000.0, z / 1000.0))
        name = f"CAP_{item['hand']}_{item['key']:02d}"
        caps.append(link_instance(src, name, loc, math.radians(item["rotation"])))
    return caps


def place_switches(source, mats, placements, z_mm=SWITCH_EXPLODE_Z_MM, hidden=False):
    parts = {}
    for material in ("yellow", "amber_clear", "stem", "metal", "copper"):
        rel = f"native/akko-v3/mx-measured-material-{material}.stl"
        obj, _ = checked_import(source, rel, f"SW_SRC_{material}", NATIVE_HASHES[rel])
        obj.data.materials.append(mats[f"sw_{material}"])
        hide_template(obj)
        parts[material] = obj
    switches = []
    for item in placements:
        rot = math.radians(item["rotation"])
        base = Vector((item["x"] / 1000.0, item["y"] / 1000.0, z_mm / 1000.0))
        for material, src in parts.items():
            inst = link_instance(src, f"SW_{item['hand']}_{item['key']:02d}_{material}", base, rot)
            if hidden:
                inst.hide_render = True
                inst.hide_viewport = True
            switches.append(inst)
    return switches


def place_hardware(source, mats, exploded):
    hardware = []
    specs = (
        ("artifact/power-holder-installed.stl", "PJ_PowerHolder", "cream", NATIVE_HASHES["artifact/power-holder-installed.stl"]),
        ("artifact/power-grip-installed.stl", "PJ_PowerGrip", "graphite", NATIVE_HASHES["artifact/power-grip-installed.stl"]),
        ("native/reset-holder-installed.stl", "PJ_ResetHolder", "cream", NATIVE_HASHES["native/reset-holder-installed.stl"]),
        ("native/derived/nrf-holder-native-positioned.stl", "PJ_NrfHolder", "graphite", None),
        ("native/derived/nrf-v2-installed-pcb.stl", "PJ_NrfPcb", "pcb", None),
        ("native/derived/nrf-v2-installed-gold.stl", "PJ_NrfGold", "gold", None),
        ("native/derived/nrf-v2-installed-metal.stl", "PJ_NrfMetal", "metal", None),
        ("native/derived/nrf-v2-installed-chip.stl", "PJ_NrfChip", "graphite", None),
        ("native/derived/nrf-v2-installed-cream.stl", "PJ_NrfCream", "cream", None),
    )
    for rel, name, mat_key, expected in specs:
        obj, _ = checked_import(source, rel, name, expected)
        obj.data.materials.append(mats[mat_key])
        hardware.append(obj)

    foil, _ = checked_import(source, "native/derived/battery-foil-local.stl", "PJ_BatteryFoil", None)
    tape, _ = checked_import(source, "native/derived/battery-tape-local.stl", "PJ_BatteryTape", None)
    pack, _ = checked_import(source, "native/derived/battery-pack-local.stl", "PJ_BatteryPack", None)
    for obj, mat_key in ((foil, "battery"), (tape, "tape"), (pack, "battery")):
        obj.data.materials.append(mats[mat_key])
        # Documented source transform: rotate -90 Z, translate (0, 25, 1) mm.
        obj.rotation_euler = Euler((0.0, 0.0, math.radians(-90.0)))
        obj.location = Vector((0.0, 0.025, 0.001))
        hardware.append(obj)

    m4, _ = checked_import(
        source,
        "native/socket-head-illustrative-thread.stl",
        "PJ_M4",
        NATIVE_HASHES["native/socket-head-illustrative-thread.stl"],
    )
    m4.data.materials.append(mats["metal"])
    # Station placement is unverified. Show one native M4 as separated hardware.
    m4.location = Vector((0.268, -0.092, 0.018 if exploded else -0.05))
    if not exploded:
        m4.hide_render = True
        m4.hide_viewport = True
    hardware.append(m4)

    if exploded:
        for obj in hardware:
            if obj.name in HARDWARE_EXPLODE_OFFSETS:
                obj.location = obj.location + HARDWARE_EXPLODE_OFFSETS[obj.name]
    else:
        for obj in hardware:
            if obj.name != "PJ_M4":
                obj.hide_render = True
                obj.hide_viewport = True
    return hardware


def explode_case(parts):
    bpy.data.objects["PJ_Left"].location.x = -CASE_EXPLODE_X_M
    bpy.data.objects["PJ_Right"].location.x = CASE_EXPLODE_X_M
    bpy.data.objects["PJ_Center"].location.z = CASE_EXPLODE_Z_M


def animate_reassembly(scene, parts, caps):
    """Keyed for a later cut: exploded at frame 1, reassembled by frame 72."""
    scene.frame_start = 1
    scene.frame_end = 96
    movers = list(parts) + list(caps)
    assembled = {obj.name: obj.location.copy() for obj in movers}
    explode_case(parts)
    for obj in caps:
        obj.location.z += CAP_EXPLODE_LIFT_MM / 1000.0
    for obj in movers:
        obj.keyframe_insert("location", frame=1)
        obj.location = assembled[obj.name]
        obj.keyframe_insert("location", frame=72)
        obj.keyframe_insert("location", frame=96)
        ease_fcurves(obj)


def key_light_energy(obj, frame, energy):
    obj.data.energy = energy
    obj.data.keyframe_insert("energy", frame=frame)


def animate_explodevid(scene, cam, aspect, parts, caps, switches, hardware):
    """Assembled hold, one speed-ramped explode, then a readable exploded hold."""
    scene.frame_start = 1
    scene.frame_end = EXPLODEVID_END
    scene.render.motion_blur_shutter = 0.42

    start_loc, start_target, _lens, _fstop = camera_for_explodevid(aspect, end=False)
    end_loc, end_target, _lens, _fstop = camera_for_explodevid(aspect, end=True)
    mid_loc = start_loc.lerp(end_loc, 0.42)
    mid_target = start_target.lerp(end_target, 0.55)
    keyframe_loc_rot(cam, 1, start_loc, start_target)
    keyframe_loc_rot(cam, 24, start_loc, start_target)
    keyframe_loc_rot(cam, 72, mid_loc, mid_target)
    keyframe_loc_rot(cam, 120, end_loc, end_target)
    drift = end_loc + Vector((0.018, 0.012, 0.010))
    keyframe_loc_rot(cam, EXPLODEVID_END, drift, end_target)
    clamp_fcurves(cam)
    clamp_fcurves(cam.data)

    cap_lift = Vector((0.0, 0.0, CAP_EXPLODE_LIFT_MM / 1000.0))
    for obj in caps:
        start = obj.location.copy()
        # Tiny left/right stagger keeps the two halves readable without scatter.
        delay = 2 if obj.name.startswith("CAP_right_") else 0
        ramp_location(obj, start, start + cap_lift, (24 + delay, 36 + delay, 54 + delay, 96 + delay))

    for obj in switches:
        start = obj.location.copy()
        end = start.copy()
        end.z = SWITCH_EXPLODE_Z_MM / 1000.0
        key_hide(obj, 1, True)
        key_hide(obj, 45, True)
        key_hide(obj, 46, False)
        ramp_location(obj, start, end, (46, 58, 78, 108))
        clamp_fcurves(obj)

    m4_end = Vector((0.268, -0.092, 0.018))
    for obj in hardware:
        if obj.name == "PJ_M4":
            obj.location = m4_end
            key_hide(obj, 1, True)
            key_hide(obj, 109, True)
            key_hide(obj, 110, False)
            obj.keyframe_insert("location", frame=1)
            obj.keyframe_insert("location", frame=EXPLODEVID_END)
            clamp_fcurves(obj)
            continue
        start = obj.location.copy()
        end = start + HARDWARE_EXPLODE_OFFSETS.get(obj.name, Vector((0.0, 0.0, 0.0)))
        key_hide(obj, 1, True)
        key_hide(obj, 55, True)
        key_hide(obj, 56, False)
        ramp_location(obj, start, end, (56, 68, 88, 114))
        clamp_fcurves(obj)

    case_ends = {
        "PJ_Left": Vector((-CASE_EXPLODE_X_M, 0.0, 0.0)),
        "PJ_Right": Vector((CASE_EXPLODE_X_M, 0.0, 0.0)),
        "PJ_Center": Vector((0.0, 0.0, CASE_EXPLODE_Z_M)),
    }
    for obj in parts:
        start = obj.location.copy()
        ramp_location(obj, start, start + case_ends[obj.name], (64, 76, 96, 120))

    sweep = bpy.data.objects["Sweep"]
    sweep_start = Vector((-0.34, -0.22, 0.42))
    sweep_mid = Vector((0.02, -0.20, 0.46))
    sweep_end = Vector((0.34, -0.18, 0.42))
    sweep_target = BOARD_CENTER
    for frame, loc in ((1, sweep_start), (24, sweep_start), (54, sweep_mid), (108, sweep_end), (168, sweep_mid), (240, sweep_start)):
        sweep.location = loc
        look_at(sweep, sweep_target)
        sweep.keyframe_insert("location", frame=frame)
        sweep.keyframe_insert("rotation_euler", frame=frame)
    clamp_fcurves(sweep)
    for frame, energy in ((1, 0.32), (24, 0.62), (54, 1.35), (96, 0.95), (168, 1.20), (240, 0.72)):
        key_light_energy(sweep, frame, energy)
    clamp_fcurves(sweep.data)

    rim = bpy.data.objects["Rim"]
    for frame, energy in ((1, 1.20), (24, 1.30), (54, 1.70), (120, 1.50), (240, 1.38)):
        key_light_energy(rim, frame, energy)
    clamp_fcurves(rim.data)

    print(
        "EXPLODEVID",
        json.dumps(
            {
                "frames": EXPLODEVID_END,
                "cap_lift_mm": CAP_EXPLODE_LIFT_MM,
                "switch_reveal_z_mm": SWITCH_REVEAL_Z_MM,
                "switch_explode_z_mm": SWITCH_EXPLODE_Z_MM,
                "caps": len(caps),
                "switch_parts": len(switches),
                "hardware": len(hardware),
            }
        ),
    )


def build(args):
    source = Path(args.source)
    scene = reset_scene()
    still = bool(args.still) and not args.anim
    samples = args.samples or (192 if still else 80)
    enable_cycles(scene, samples=samples, still=still)
    set_resolution(scene, args.aspect, args.res)

    mats = {
        "graphite": principled("GraphitePrint", GRAPHITE, 0.88, specular=0.07),
        "cream": principled("CreamPrint", CREAM, 0.84, specular=0.08),
        "cap": principled("CapPrint", CAP, 0.84, specular=0.06),
        "sw_yellow": principled("SwitchYellow", SWITCH_YELLOW, 0.48),
        "sw_amber_clear": principled("SwitchClear", SWITCH_CLEAR, 0.32),
        "sw_stem": principled("SwitchStem", SWITCH_STEM, 0.42),
        "sw_metal": principled("SwitchMetal", METAL, 0.38, metallic=1.0, layers=False),
        "sw_copper": principled("SwitchCopper", COPPER, 0.40, metallic=1.0, layers=False),
        "metal": principled("NativeMetal", METAL, 0.36, metallic=1.0, layers=False),
        "gold": principled("NativeGold", GOLD, 0.34, metallic=1.0, layers=False),
        "pcb": principled("NativePcb", PCB, 0.52),
        "battery": principled("BatteryFoil", BATTERY, 0.46, metallic=0.35, layers=False),
        "tape": principled("BatteryTape", TAPE, 0.62, layers=False),
    }

    hashes = {}
    parts = []
    for rel, name, mat_key, expected in CASE_PARTS:
        obj, digest = checked_import(source, rel, name, expected)
        hashes[rel] = digest
        obj.data.materials.append(mats[mat_key])
        parts.append(obj)

    placements = load_layout(source)
    exploded = args.shot in {"exploded", "explode"}
    explodevid = args.shot == "explodevid"
    caps = place_caps(source, mats, placements, exploded=exploded)
    switches = []
    hardware = []
    if exploded:
        explode_case(parts)
        switches = place_switches(source, mats, placements)
        hardware = place_hardware(source, mats, exploded=True)
    elif explodevid:
        switches = place_switches(
            source, mats, placements, z_mm=SWITCH_REVEAL_Z_MM, hidden=True
        )
        hardware = place_hardware(source, mats, exploded=False)
    else:
        hardware = place_hardware(source, mats, exploded=False)

    report_bounds(parts)
    setup_studio(explodevid=explodevid)
    cam = setup_camera(scene, args.shot, args.aspect)

    if args.shot == "end":
        animate_reassembly(scene, parts, caps)
    if explodevid:
        animate_explodevid(scene, cam, args.aspect, parts, caps, switches, hardware)
    if args.frame_end:
        scene.frame_end = args.frame_end

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    print(f"saved {out}")
    print("HASHES", json.dumps(hashes))
    print("CAPS", len(caps), "SWITCH_PARTS", len(switches), "HARDWARE", len(hardware))

    if args.still:
        still_path = Path(args.still)
        still_path.parent.mkdir(parents=True, exist_ok=True)
        if args.frame:
            scene.frame_set(args.frame)
        scene.render.filepath = str(still_path)
        bpy.ops.render.render(write_still=True)
        print(f"still {still_path}")

    if args.anim:
        anim = Path(args.anim)
        anim.parent.mkdir(parents=True, exist_ok=True)
        scene.render.filepath = str(anim)
        bpy.ops.render.render(animation=True)
        print(f"anim {anim}")


if __name__ == "__main__":
    build(parse_args(sys.argv))
