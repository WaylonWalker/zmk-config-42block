#!/usr/bin/env python3
"""Build a geometry-locked Porta John 42 product scene from CAD STLs.

Run:
  blender -b -P build_scene.py -- --source DIR --out FILE.blend --shot proof
  blender -b -P build_scene.py -- --source DIR --out FILE.blend --shot proof --still PATH.png
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Vector


PARTS = (
    ("left-full-lower.stl", "PJ_Left", "graphite", "b0782180980647e1283a7d7a146317f252948ee2b8950becca00b66a4f969fdb"),
    ("right-full-lower.stl", "PJ_Right", "graphite", "0908211411652cc4477e3dc229ba1360641eac87cc4be0dd54feb6ff73c58aad"),
    ("center-full-lower.stl", "PJ_Center", "cream", "e3c888a8cf599c4e5f18890fdc84eea06ca07129fe547712bc099ecc72bf0bf8"),
)

GRAPHITE = (0.048, 0.049, 0.051, 1.0)
CREAM = (0.72, 0.67, 0.58, 1.0)
TABLE = (0.16, 0.146, 0.130, 1.0)
BACKDROP = (0.028, 0.026, 0.024, 1.0)
YELLOW = (0.82, 0.64, 0.10, 1.0)
WORLD = (0.006, 0.006, 0.007, 1.0)

# Assembled CAD bounds in metres after mm→m import.
BOARD_CENTER = Vector((0.0, -0.0155, 0.0115))


def parse_args(argv):
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--source", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--shot", default="hero", choices=("proof", "hero", "arc", "explode", "underside", "end"))
    p.add_argument("--aspect", default="16:9", choices=("16:9", "9:16"))
    p.add_argument("--res", type=int, default=1280)
    p.add_argument("--samples", type=int, default=0)
    p.add_argument("--still", default="")
    p.add_argument("--anim", default="")
    p.add_argument("--frame", type=int, default=0)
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


def enable_cycles(scene, samples):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.015
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 4
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.use_light_tree = True
    scene.cycles.use_animated_seed = True
    scene.render.use_motion_blur = True
    scene.render.motion_blur_shutter = 0.40
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    scene.display_settings.display_device = "sRGB"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for device in prefs.devices:
        device.use = device.type in {"OPTIX", "CUDA"}


def principled(name, color, roughness, coat=0.03, bump_strength=0.028):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["IOR"].default_value = 1.46
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.42
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.42
    # Visualization-only print-layer breakup. Not a measured scan.
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 380.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.52
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.00012
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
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
    bpy.ops.object.shade_smooth()
    try:
        bpy.ops.object.shade_auto_smooth(angle=math.radians(32.0))
    except Exception:
        pass
    obj.select_set(False)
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


def add_plane(name, loc, rot, scale, color, roughness=0.85, hide_camera=False):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    mat = bpy.data.materials.new(name + "_mat")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    obj.data.materials.append(mat)
    if hide_camera:
        obj.visible_camera = False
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


def ease_fcurves(obj):
    ad = obj.animation_data
    if not ad:
        return
    actions = []
    if ad.action:
        actions.append(ad.action)
    for track in getattr(ad, "nla_tracks", []):
        for strip in track.strips:
            if strip.action:
                actions.append(strip.action)
    seen = set()
    for action in actions:
        if action in seen:
            continue
        seen.add(action)
        for fc in iter_fcurves(action):
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.easing = "EASE_IN_OUT"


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


def setup_studio(shot):
    add_plane("Table", (0.0, 0.0, -0.0003), (0.0, 0.0, 0.0), (3.2, 2.8, 1.0), TABLE, 0.72)
    add_plane(
        "Backdrop",
        (0.0, 0.42, 0.55),
        (math.radians(90), 0.0, 0.0),
        (3.4, 1.8, 1.0),
        BACKDROP,
        0.94,
    )
    add_plane(
        "Bounce",
        (0.18, -0.30, 0.05),
        (math.radians(62), 0.0, math.radians(18)),
        (0.48, 0.32, 1.0),
        (0.82, 0.80, 0.76, 1.0),
        0.92,
        hide_camera=True,
    )
    add_plane(
        "NegFill",
        (-0.34, 0.02, 0.09),
        (math.radians(90), 0.0, math.radians(-18)),
        (0.55, 0.32, 1.0),
        (0.015, 0.015, 0.016, 1.0),
        1.0,
        hide_camera=True,
    )

    target = BOARD_CENTER
    if shot == "proof":
        add_area("Key", (-0.22, -0.10, 0.18), (-0.15, -0.09, 0.016), 0.34, 0.22, 0.26, (1.0, 0.97, 0.93), 80)
        add_area("Fill", (0.06, -0.20, 0.09), (-0.14, -0.09, 0.014), 0.34, 0.22, 0.10, (0.95, 0.96, 1.0), 110)
        add_area("Rim", (-0.06, 0.08, 0.09), (-0.15, -0.08, 0.016), 0.20, 0.05, 0.12, (1.0, 0.98, 0.95), 35)
        add_area("Graze", (-0.28, -0.11, 0.030), (-0.15, -0.09, 0.020), 0.18, 0.025, 0.20, (1.0, 0.96, 0.90), 18)
    else:
        add_area("Key", (-0.22, -0.12, 0.52), target, 0.86, 0.56, 2.15, (1.0, 0.97, 0.93), 90)
        add_area("Fill", (0.36, -0.34, 0.22), target, 0.70, 0.46, 0.62, (0.95, 0.96, 1.0), 120)
        add_area("Rim", (0.02, 0.38, 0.26), target, 0.52, 0.10, 0.95, (1.0, 0.98, 0.94), 40)
        add_area("Graze", (-0.46, -0.10, 0.034), (-0.10, -0.04, 0.018), 0.32, 0.04, 0.55, (1.0, 0.96, 0.90), 24)

    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = WORLD
    bg.inputs["Strength"].default_value = 0.04


def setup_camera(scene, shot, aspect):
    portrait = aspect == "9:16"
    target = BOARD_CENTER

    if shot == "proof":
        # Front-left palm-rest edge. Close enough to read the radius, far enough to keep the wall and top.
        start_loc = Vector((-0.258, -0.228, 0.088) if not portrait else (-0.246, -0.246, 0.104))
        start_tgt = Vector((-0.154, -0.096, 0.014))
        end_loc = Vector((-0.232, -0.200, 0.076) if not portrait else (-0.224, -0.218, 0.092))
        end_tgt = Vector((-0.148, -0.092, 0.015))
        cam = make_camera("Camera", start_loc, start_tgt, 85.0, 7.1)
        scene.camera = cam
        scene.frame_start = 1
        scene.frame_end = 72
        keyframe_loc_rot(cam, 1, start_loc, start_tgt)
        keyframe_loc_rot(cam, 72, end_loc, end_tgt)
        ease_fcurves(cam)
        return cam

    if shot == "arc":
        scene.frame_start = 1
        scene.frame_end = 96
        radius = 1.08 if not portrait else 1.02
        height = 0.36 if not portrait else 0.38
        start_az = math.radians(-38)
        end_az = math.radians(-8)
        cam = make_camera("Camera", (0, 0, 0), target, 80.0 if not portrait else 78.0, 8.0)
        scene.camera = cam
        for frame, t in ((1, 0.0), (48, 0.5), (96, 1.0)):
            az = start_az + (end_az - start_az) * t
            loc = Vector((math.sin(az) * radius, -math.cos(az) * radius, height))
            keyframe_loc_rot(cam, frame, loc, target)
        ease_fcurves(cam)
        return cam

    if shot == "explode":
        scene.frame_start = 1
        scene.frame_end = 96
        cam_loc = Vector((0.04, -1.12, 0.52) if not portrait else (0.00, -1.08, 0.50))
        cam = make_camera("Camera", cam_loc, (0.0, -0.01, 0.028), 70.0 if not portrait else 72.0, 9.0)
        scene.camera = cam
        keyframe_loc_rot(cam, 1, cam_loc, (0.0, -0.01, 0.022))
        end_loc = cam_loc + Vector((0.04, 0.08, -0.04))
        keyframe_loc_rot(cam, 96, end_loc, (0.0, -0.01, 0.030))
        ease_fcurves(cam)
        return cam

    if shot == "underside":
        scene.frame_start = 1
        scene.frame_end = 96
        cam_loc = Vector((0.08, -0.92, 0.46) if not portrait else (0.0, -1.05, 0.52))
        cam = make_camera("Camera", cam_loc, (0.0, -0.01, 0.012), 75.0 if not portrait else 72.0, 8.0)
        scene.camera = cam
        keyframe_loc_rot(cam, 1, cam_loc, (0.0, -0.01, 0.012))
        end_loc = cam_loc + Vector((0.05, 0.08, -0.05))
        keyframe_loc_rot(cam, 96, end_loc, (0.01, 0.0, 0.012))
        ease_fcurves(cam)
        return cam

    # hero / end
    cam_loc = Vector((-0.18, -1.10, 0.40) if not portrait else (-0.05, -0.98, 0.38))
    lens = 80.0 if not portrait else 80.0
    cam = make_camera("Camera", cam_loc, target, lens, 8.0)
    scene.camera = cam
    scene.frame_start = 1
    scene.frame_end = 96
    return cam


def animate_explode(parts):
    left = bpy.data.objects["PJ_Left"]
    right = bpy.data.objects["PJ_Right"]
    center = bpy.data.objects["PJ_Center"]
    for obj in (left, right, center):
        obj.keyframe_insert("location", frame=1)
    left.location.x = -0.048
    right.location.x = 0.048
    center.location.z = 0.026
    for obj in (left, right, center):
        obj.keyframe_insert("location", frame=72)
        obj.keyframe_insert("location", frame=96)
        ease_fcurves(obj)


def flip_underside(parts):
    # 180° about X puts the underside up; 180° about Z keeps the front toward camera.
    for obj in parts:
        obj.rotation_euler = Euler((math.radians(180), 0.0, math.radians(180)))
        obj.location.z = 0.023


def build(args):
    source = Path(args.source)
    scene = reset_scene()
    samples = args.samples or (32 if args.still else 48)
    enable_cycles(scene, samples=samples)
    set_resolution(scene, args.aspect, args.res)

    mats = {
        "graphite": principled("GraphitePrint", GRAPHITE, 0.62, coat=0.02, bump_strength=0.045),
        "cream": principled("CreamPrint", CREAM, 0.54, coat=0.03, bump_strength=0.040),
    }

    parts = []
    hashes = {}
    for filename, name, mat_key, expected in PARTS:
        path = source / filename
        digest = sha256_file(path)
        hashes[filename] = digest
        if digest != expected:
            raise RuntimeError(f"Hash mismatch for {filename}: {digest}")
        obj = import_stl(path, name)
        obj.data.materials.append(mats[mat_key])
        parts.append(obj)

    report_bounds(parts)
    setup_studio(args.shot)

    if args.shot == "explode":
        animate_explode(parts)
    elif args.shot == "underside":
        flip_underside(parts)

    setup_camera(scene, args.shot, args.aspect)

    if args.shot in {"hero", "end", "arc"}:
        add_plane(
            "AccentCard",
            (0.22, 0.16, 0.0006),
            (0.0, 0.0, math.radians(8)),
            (0.028, 0.006, 1.0),
            YELLOW,
            0.48,
        )

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    print(f"saved {out}")
    print("HASHES", json.dumps(hashes))

    if args.still:
        still = Path(args.still)
        still.parent.mkdir(parents=True, exist_ok=True)
        if args.frame:
            scene.frame_set(args.frame)
        scene.render.filepath = str(still)
        bpy.ops.render.render(write_still=True)
        print(f"still {still}")

    if args.anim:
        anim = Path(args.anim)
        anim.parent.mkdir(parents=True, exist_ok=True)
        scene.render.filepath = str(anim)
        bpy.ops.render.render(animation=True)
        print(f"anim {anim}")


if __name__ == "__main__":
    build(parse_args(sys.argv))
