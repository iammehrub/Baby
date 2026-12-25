"""Create a short original 2.5D animated corridor smoke-test in Blender.
Run: blender --background --factory-startup --python studio/smoke_scene.py -- --frames-dir output/frames
"""
import bpy
import math
import os
import sys
from mathutils import Vector

def args_after_separator():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out = "output/frames"
    for i, arg in enumerate(args):
        if arg == "--frames-dir" and i + 1 < len(args):
            out = args[i + 1]
    return os.path.abspath(out)

def mat(name, color, emission=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    if emission:
        m.use_nodes = True
        bs = m.node_tree.nodes.get("Principled BSDF")
        bs.inputs["Base Color"].default_value = (*color, 1)
        bs.inputs["Emission Color"].default_value = (*color, 1)
        bs.inputs["Emission Strength"].default_value = emission
    return m

def cube(name, loc, scale, material, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    if bevel:
        mod = o.modifiers.new("Soft edge", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    return o

def sphere(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return o

def key(obj, frame, loc=None, rot=None):
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert(data_path="location", frame=frame)
    if rot is not None:
        obj.rotation_euler[2] = rot
        obj.keyframe_insert(data_path="rotation_euler", frame=frame)

def build_character(root, skin, clothes, accent):
    parts = []
    head = sphere("Walker | head", (0, 0, 0), (0.34, 0.42, 0.22), skin)
    body = sphere("Walker | coat", (0, -0.62, 0), (0.43, 0.62, 0.25), clothes)
    hair = sphere("Walker | hair", (0, 0.17, 0.04), (0.36, 0.27, 0.23), accent)
    eye1 = sphere("Walker | eye L", (-0.12, 0.01, 0.22), (0.035, 0.045, 0.025), accent)
    eye2 = sphere("Walker | eye R", (0.12, 0.01, 0.22), (0.035, 0.045, 0.025), accent)
    arm_l = sphere("Walker | arm L", (-0.48, -0.57, 0), (0.13, 0.46, 0.14), clothes)
    arm_r = sphere("Walker | arm R", (0.48, -0.57, 0), (0.13, 0.46, 0.14), clothes)
    leg_l = sphere("Walker | leg L", (-0.19, -1.25, 0), (0.16, 0.49, 0.16), accent)
    leg_r = sphere("Walker | leg R", (0.19, -1.25, 0), (0.16, 0.49, 0.16), accent)
    parts = [head, body, hair, eye1, eye2, arm_l, arm_r, leg_l, leg_r]
    for p in parts:
        p.parent = root
        p.matrix_parent_inverse = root.matrix_world.inverted()
    for frame, x in [(1, -2.6), (36, -1.3), (72, -0.2)]:
        root.location = (x, -0.05, 0.4)
        root.keyframe_insert(data_path="location", frame=frame)
    for frame, swing in [(1, -0.22), (12, 0.22), (24, -0.22), (36, 0.22), (48, -0.22), (60, 0.22), (72, -0.22)]:
        arm_l.rotation_euler[2] = swing
        arm_l.keyframe_insert(data_path="rotation_euler", frame=frame)
        arm_r.rotation_euler[2] = -swing
        arm_r.keyframe_insert(data_path="rotation_euler", frame=frame)
        leg_l.rotation_euler[2] = -swing * 0.7
        leg_l.keyframe_insert(data_path="rotation_euler", frame=frame)
        leg_r.rotation_euler[2] = swing * 0.7
        leg_r.keyframe_insert(data_path="rotation_euler", frame=frame)
    return parts

def main():
    frames_dir = args_after_separator()
    os.makedirs(frames_dir, exist_ok=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 640
    scene.render.resolution_y = 360
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 72
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.world.color = (0.008, 0.012, 0.025)
    scene.view_settings.view_transform = "Standard"

    wall = mat("Midnight blue", (0.018, 0.035, 0.075))
    floor = mat("Wet slate", (0.035, 0.055, 0.08))
    trim = mat("Old plaster", (0.13, 0.16, 0.2))
    warm = mat("Warm lamp", (1.0, 0.42, 0.12), 2.0)
    pale = mat("Pale face", (0.62, 0.68, 0.72))
    coat = mat("Deep coat", (0.012, 0.02, 0.035))
    dark = mat("Hair and shoes", (0.003, 0.005, 0.01))
    # Layered corridor architecture and floor guide lines.
    cube("Floor", (0, -2.25, -0.8), (13, 0.35, 1.2), floor)
    cube("Back wall", (0, 1.0, -1.0), (13, 6.5, 0.5), wall)
    cube("Left wall", (-5.8, -0.4, -0.4), (0.35, 6.5, 1.0), trim)
    cube("Right wall", (5.8, -0.4, -0.4), (0.35, 6.5, 1.0), trim)
    for x in [-4.2, -2.1, 0, 2.1, 4.2]:
        cube("Floor seam", (x, -2.05, -0.15), (0.025, 0.04, 0.03), trim)
    # Door frames recede down the hall.
    for x in [-4.6, -2.8, 2.8, 4.6]:
        cube("Door frame", (x, 0.15, -0.35), (0.08, 2.2, 0.35), trim)
        cube("Door lintel", (x, 1.2, -0.35), (1.1, 0.08, 0.35), trim)
    for x in [-3.7, 0, 3.7]:
        lamp = sphere("Ceiling practical", (x, 2.35, 0.3), (0.14, 0.07, 0.06), warm)
        lamp.location.z = 0.45
    # A moving character, separated body parts, and a foreground frame for depth.
    root = bpy.data.objects.new("Walker root", None)
    scene.collection.objects.link(root)
    build_character(root, pale, coat, dark)
    cube("Foreground frame", (-6.1, 0.0, 1.0), (0.12, 5.0, 0.1), trim)
    # Camera and slow push-in.
    bpy.ops.object.camera_add(location=(0, 0.2, 12))
    cam = bpy.context.object
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 12.5
    cam.rotation_euler = (0, 0, 0)
    scene.camera = cam
    for frame, x, scale in [(1, 0.0, 12.5), (72, -0.5, 10.8)]:
        cam.location.x = x
        cam.data.ortho_scale = scale
        cam.keyframe_insert(data_path="location", frame=frame)
        cam.data.keyframe_insert(data_path="ortho_scale", frame=frame)
    # Soft key light and subtle flicker.
    bpy.ops.object.light_add(type="AREA", location=(0, 1.8, 4))
    light = bpy.context.object
    light.data.energy = 450
    light.data.shape = "DISK"
    light.data.size = 7
    light.rotation_euler = (0, 0, 0)
    for frame, energy in [(1, 450), (18, 360), (21, 470), (44, 390), (47, 450), (72, 410)]:
        light.data.energy = energy
        light.data.keyframe_insert(data_path="energy", frame=frame)
    # Smooth interpolation and render frames.
    for obj in scene.objects:
        if obj.animation_data and obj.animation_data.action:
            for fc in obj.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "BEZIER"
    scene.render.filepath = os.path.join(frames_dir, "frame_")
    bpy.ops.render.render(animation=True)
    print("SMOKE_SCENE_RENDERED", frames_dir)

if __name__ == "__main__":
    main()
