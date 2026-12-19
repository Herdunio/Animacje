import bpy
import math
from mathutils import Vector
from pathlib import Path

# Zadziora — Blender base blockout v001
# Source of truth: ZADZIORA.md, HANDOFF_BLENDER.md, KANON_PRODUKCJI.md
# This script creates a neutral, fully clothed proxy scene; it does not alter the canonical face.

try:
    _SCRIPT_PATH = Path(__file__).resolve()
except NameError:
    _SCRIPT_PATH = Path(bpy.data.filepath).resolve() if bpy.data.filepath else Path.cwd() / 'blender' / 'Zadziora_base_v001.py'
ROOT = _SCRIPT_PATH.parents[1]
REFS = {
    "front": ROOT / "ZADZIORA_clean_reference_v1.png",
    "face_sheet": ROOT / "references" / "Zadziora" / "Zadziora_face_identity_reference.png",
    "body_sheet": ROOT / "references" / "Zadziora" / "Zadziora_face_body_sheet.png",
}

# ---------- helpers ----------
def mat(name, color, roughness=0.5, metallic=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return m

def collection(name):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in bpy.context.scene.collection.children:
        try:
            bpy.context.scene.collection.children.link(c)
        except RuntimeError:
            pass
    return c

def move_to(obj, target):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    target.objects.link(obj)

def sphere(name, loc, scale, material, coll):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    move_to(o, coll)
    return o

def cylinder(name, a, b, radius, material, coll, vertices=24):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=d.length, location=(a+b)/2)
    o = bpy.context.object
    o.name = name
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    o.data.materials.append(material)
    move_to(o, coll)
    return o

def empty_image(name, image_path, loc, rotation=(math.radians(90), 0, 0), size=1.8):
    if not image_path.exists():
        return None
    img = bpy.data.images.load(str(image_path), check_existing=True)
    o = bpy.data.objects.new(name, None)
    o.empty_display_type = 'IMAGE'
    o.data = img
    o.empty_display_size = size
    o.empty_image_depth = 'BACK'
    o.color[3] = 0.65
    o.location = loc
    o.rotation_euler = rotation
    collection('REF_Zadziora').objects.link(o)
    return o

# ---------- reset / scene ----------
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
for c in list(bpy.data.collections):
    if c.name != 'Collection':
        bpy.data.collections.remove(c)

scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 720
scene.render.resolution_y = 960
scene.render.resolution_percentage = 70
scene.world.color = (0.035, 0.035, 0.035)

ref_coll = collection('REF_Zadziora')
char_coll = collection('CHAR_Zadziora')
body_coll = collection('CHAR_Zadziora_BODY')
head_coll = collection('CHAR_Zadziora_HEAD')
hair_coll = collection('CHAR_Zadziora_HAIR')
clothes_coll = collection('CHAR_Zadziora_CLOTHES')
rig_coll = collection('RIG_Zadziora')

skin = mat('MAT_Zadziora_Skin', (0.63, 0.29, 0.18), 0.58)
hair = mat('MAT_Zadziora_CopperHair', (0.30, 0.055, 0.018), 0.34)
eye = mat('MAT_Zadziora_GreenEyes', (0.08, 0.28, 0.16), 0.22)
jacket = mat('MAT_Zadziora_WorkJacket_DarkGreen', (0.035, 0.12, 0.055), 0.82)
shirt = mat('MAT_Zadziora_Shirt_Cream', (0.78, 0.70, 0.52), 0.88)
pants = mat('MAT_Zadziora_Pants_Dark', (0.035, 0.045, 0.055), 0.86)
boots = mat('MAT_Zadziora_Boots_Brown', (0.12, 0.045, 0.018), 0.6)

# ---------- references ----------
# Front base plus visual sheets for face/body review. They remain external reference objects.
empty_image('REF_front_clean_reference', REFS['front'], (-1.15, 0.0, 0.84), (math.radians(90), 0, math.radians(90)), 1.68)
empty_image('REF_face_sheet', REFS['face_sheet'], (1.15, 0.0, 1.38), (math.radians(90), 0, math.radians(90)), 1.2)
empty_image('REF_body_sheet', REFS['body_sheet'], (2.45, 0.0, 0.9), (math.radians(90), 0, math.radians(90)), 1.1)

# ---------- neutral 1.68m proxy ----------
# Coordinates: Z is vertical, centered on world origin.
# Head top approximately 1.68 m; feet on Z=0.
# Body is intentionally simple: proportion and scale blockout before likeness sculpt.
body = sphere('MESH_body', (0, 0, 0.98), (0.22, 0.13, 0.42), skin, body_coll)
chest = sphere('MESH_torso_blockout', (0, 0, 1.17), (0.27, 0.16, 0.31), shirt, clothes_coll)
neck = cylinder('MESH_neck', (0, 0, 1.40), (0, 0, 1.51), 0.075, skin, body_coll)
head = sphere('MESH_head', (0, 0, 1.59), (0.16, 0.14, 0.18), skin, head_coll)
# face planes / eye placeholders
for side in (-1, 1):
    sphere(f'MESH_eye_{"L" if side < 0 else "R"}', (0.065*side, -0.132, 1.63), (0.028, 0.012, 0.022), eye, head_coll)
    sphere(f'MESH_ear_{"L" if side < 0 else "R"}', (0.16*side, 0, 1.59), (0.025, 0.018, 0.045), skin, head_coll)
# hair mass and loose strand placeholders
sphere('MESH_hair', (0, 0.015, 1.73), (0.19, 0.16, 0.17), hair, hair_coll)
sphere('MESH_hair_bun', (0, 0.07, 1.78), (0.12, 0.10, 0.10), hair, hair_coll)
for i, x in enumerate((-0.13, -0.08, 0.08, 0.13)):
    cylinder(f'MESH_hair_strand_{i+1:02d}', (x, -0.03, 1.75), (x*0.85, -0.04, 1.49), 0.012, hair, hair_coll, 12)
# jacket front shell and cream shirt panel
sphere('MESH_jacket', (0, 0.015, 1.22), (0.29, 0.18, 0.27), jacket, clothes_coll)
sphere('MESH_shirt_panel', (0, -0.17, 1.25), (0.13, 0.018, 0.21), shirt, clothes_coll)
# arms
for side, label in ((-1, 'L'), (1, 'R')):
    shoulder = (0.28*side, 0, 1.34)
    elbow = (0.37*side, 0, 1.09)
    wrist = (0.39*side, -0.01, 0.86)
    cylinder(f'MESH_upperarm_{label}', shoulder, elbow, 0.065, jacket, clothes_coll)
    cylinder(f'MESH_forearm_{label}', elbow, wrist, 0.052, jacket, clothes_coll)
    sphere(f'MESH_hand_{label}', wrist, (0.055, 0.045, 0.08), skin, body_coll)
# legs and boots
for side, label in ((-1, 'L'), (1, 'R')):
    hip = (0.11*side, 0, 0.93)
    knee = (0.12*side, 0, 0.49)
    ankle = (0.12*side, 0, 0.10)
    cylinder(f'MESH_thigh_{label}', hip, knee, 0.085, pants, clothes_coll)
    cylinder(f'MESH_shin_{label}', knee, ankle, 0.065, pants, clothes_coll)
    sphere(f'MESH_boot_{label}', (0.12*side, -0.075, 0.055), (0.085, 0.16, 0.055), boots, clothes_coll)

# ---------- armature ----------
bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
rig = bpy.context.object
rig.name = 'RIG_Zadziora'
rig.data.name = 'RIG_Zadziora_DATA'
move_to(rig, rig_coll)
arm = rig.data
arm.display_type = 'BBONE'
arm.show_in_front = True
bones = {
    'root': ((0,0,0), (0,0,0.12), None),
    'pelvis': ((0,0,0.78), (0,0,0.95), 'root'),
    'spine': ((0,0,0.95), (0,0,1.30), 'pelvis'),
    'chest': ((0,0,1.30), (0,0,1.43), 'spine'),
    'neck': ((0,0,1.43), (0,0,1.52), 'chest'),
    'head': ((0,0,1.52), (0,0,1.72), 'neck'),
}
for side, label in ((-1, 'L'), (1, 'R')):
    bones[f'upper_arm.{label}'] = ((0.20*side,0,1.38),(0.35*side,0,1.10),'chest')
    bones[f'forearm.{label}'] = ((0.35*side,0,1.10),(0.39*side,0,0.86),f'upper_arm.{label}')
    bones[f'hand.{label}'] = ((0.39*side,0,0.86),(0.39*side,0,0.76),f'forearm.{label}')
    bones[f'thigh.{label}'] = ((0.10*side,0,0.90),(0.12*side,0,0.49),'pelvis')
    bones[f'shin.{label}'] = ((0.12*side,0,0.49),(0.12*side,0,0.10),f'thigh.{label}')
    bones[f'foot.{label}'] = ((0.12*side,0,0.10),(0.12*side,-0.13,0.04),f'shin.{label}')
for name, (head_pos, tail_pos, parent) in bones.items():
    b = arm.edit_bones.new(name)
    b.head, b.tail = head_pos, tail_pos
    if parent:
        b.parent = arm.edit_bones.get(parent)
        b.use_connect = False
bpy.ops.object.mode_set(mode='OBJECT')

# ---------- camera / lighting ----------
bpy.ops.object.camera_add(location=(2.9, -4.5, 1.45))
cam = bpy.context.object
cam.name = 'CAM_Zadziora_front_test'
cam.data.lens = 58
cam.rotation_euler = (math.radians(82), 0, math.radians(33))
scene.camera = cam
move_to(cam, char_coll)
bpy.ops.object.light_add(type='AREA', location=(1.8, -2.6, 3.0))
key = bpy.context.object
key.name = 'LIGHT_key_softbox'
key.data.energy = 650
key.data.shape = 'DISK'
key.data.size = 2.5
key.rotation_euler = (math.radians(25), 0, math.radians(35))
move_to(key, char_coll)
bpy.ops.object.light_add(type='AREA', location=(-2.0, -1.0, 1.8))
fill = bpy.context.object
fill.name = 'LIGHT_fill_softbox'
fill.data.energy = 250
fill.data.size = 2.0
fill.rotation_euler = (math.radians(75), 0, math.radians(-55))
move_to(fill, char_coll)

# Ground for scale / lighting test
bpy.ops.mesh.primitive_plane_add(size=6, location=(0,0,0))
ground = bpy.context.object
ground.name = 'ENV_ground_test'
ground.data.materials.append(mat('MAT_ground_neutral', (0.08,0.08,0.08), 0.92))
move_to(ground, char_coll)

# scene metadata
scene['character'] = 'Zadziora'
scene['canonical_height_m'] = 1.68
scene['version'] = 'v001'
scene['canonical_sources'] = 'ZADZIORA.md; HANDOFF_BLENDER.md; KANON_PRODUKCJI.md'
scene['status'] = 'blockout — likeness sculpt and production rig not approved'

# Select rig and save
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
print('Zadziora v001 blockout created. Save the scene as blender/Zadziora_base_v001.blend')
