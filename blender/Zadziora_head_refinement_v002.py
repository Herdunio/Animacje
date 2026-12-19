import bpy
import math
from mathutils import Vector
from pathlib import Path

# Zadziora — head refinement v002
# Run after Zadziora_base_v001.py or run this file directly from the repository.
# It rebuilds only the head/hair detail blockout; canonical identity remains controlled by references.

try:
    _SCRIPT_PATH = Path(__file__).resolve()
except NameError:
    _SCRIPT_PATH = Path(bpy.data.filepath).resolve() if bpy.data.filepath else Path.cwd() / 'blender' / 'Zadziora_head_refinement_v002.py'
ROOT = _SCRIPT_PATH.parents[1]
BASE = ROOT / 'blender' / 'Zadziora_base_v001.py'
if not bpy.data.objects.get('RIG_Zadziora'):
    exec(compile(BASE.read_text(encoding='utf-8'), str(BASE), 'exec'), globals(), globals())


def get_coll(name):
    return bpy.data.collections.get(name)

def mat(name, color, roughness=0.5):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*color, 1.0)
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (*color, 1.0)
        bsdf.inputs['Roughness'].default_value = roughness
    return m

def remove_prefixes(prefixes):
    for obj in list(bpy.data.objects):
        if any(obj.name.startswith(p) for p in prefixes):
            bpy.data.objects.remove(obj, do_unlink=True)

def move_to(obj, coll):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    coll.objects.link(obj)

def sphere(name, loc, scale, material, coll, segments=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=12, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    move_to(o, coll)
    return o

def curve_strand(name, points, bevel, material, coll):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = bevel
    cu.bevel_resolution = 3
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(points)-1)
    for bp, co in zip(sp.bezier_points, points):
        bp.co = co
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu)
    coll.objects.link(o)
    o.data.materials.append(material)
    return o

head_coll = get_coll('CHAR_Zadziora_HEAD')
hair_coll = get_coll('CHAR_Zadziora_HAIR')
body_coll = get_coll('CHAR_Zadziora_BODY')

skin = mat('MAT_Zadziora_Skin', (0.63, 0.29, 0.18), 0.58)
hair = mat('MAT_Zadziora_CopperHair', (0.30, 0.055, 0.018), 0.34)
eye = mat('MAT_Zadziora_GreenEyes', (0.08, 0.28, 0.16), 0.22)
white = mat('MAT_Zadziora_EyeWhite', (0.82, 0.74, 0.63), 0.3)
freckle = mat('MAT_Zadziora_Freckles', (0.22, 0.055, 0.018), 0.78)
lip = mat('MAT_Zadziora_Lips', (0.34, 0.08, 0.055), 0.42)
brow = mat('MAT_Zadziora_Brows', (0.12, 0.025, 0.01), 0.75)

remove_prefixes(('MESH_head', 'MESH_eye', 'MESH_ear', 'MESH_hair', 'MESH_brow', 'MESH_nose', 'MESH_lip', 'MESH_freckle'))

# Head and face: front is negative Y, world height remains canonical.
sphere('MESH_head_v002', (0, 0, 1.59), (0.165, 0.145, 0.185), skin, head_coll, 32)
for side, label in ((-1, 'L'), (1, 'R')):
    x = 0.064 * side
    sphere(f'MESH_eye_white_{label}', (x, -0.136, 1.635), (0.035, 0.012, 0.024), white, head_coll)
    sphere(f'MESH_eye_iris_{label}', (x, -0.149, 1.635), (0.016, 0.008, 0.016), eye, head_coll)
    sphere(f'MESH_ear_{label}', (0.16*side, 0, 1.59), (0.025, 0.018, 0.046), skin, head_coll)
    curve_strand(f'MESH_brow_{label}', [(x-0.045*side, -0.145, 1.69), (x, -0.152, 1.704), (x+0.045*side, -0.145, 1.69)], 0.009, brow, head_coll)
# Nose bridge, soft tip and two nostril accents.
sphere('MESH_nose_bridge', (0, -0.145, 1.605), (0.026, 0.026, 0.075), skin, head_coll)
sphere('MESH_nose_tip', (0, -0.171, 1.565), (0.040, 0.030, 0.030), skin, head_coll)
# Lips: two soft volumes, kept subtle and neutral.
sphere('MESH_lip_upper', (0, -0.151, 1.515), (0.060, 0.014, 0.012), lip, head_coll)
sphere('MESH_lip_lower', (0, -0.154, 1.498), (0.052, 0.015, 0.014), lip, head_coll)
# Freckles concentrated on nose and cheeks, intentionally stable and named.
freckles = [
    (-0.072,-0.147,1.610),(-0.052,-0.153,1.603),(-0.030,-0.161,1.595),
    (0.030,-0.161,1.595),(0.052,-0.153,1.603),(0.072,-0.147,1.610),
    (-0.105,-0.137,1.615),(-0.118,-0.128,1.600),(-0.092,-0.145,1.585),
    (0.105,-0.137,1.615),(0.118,-0.128,1.600),(0.092,-0.145,1.585),
    (-0.062,-0.150,1.575),(0.062,-0.150,1.575),(-0.083,-0.140,1.595),(0.083,-0.140,1.595),
]
for i, p in enumerate(freckles, 1):
    sphere(f'MESH_freckle_{i:02d}', p, (0.006,0.003,0.006), freckle, head_coll, 12)

# Hair cap and grouped loose strands. The bun stays high and slightly untidy.
sphere('MESH_hair_cap_v002', (0, 0.02, 1.735), (0.19, 0.165, 0.18), hair, hair_coll, 32)
sphere('MESH_hair_bun_v002', (0, 0.07, 1.795), (0.125, 0.105, 0.105), hair, hair_coll, 24)
strand_specs = [
    [(-0.14,-0.02,1.77),(-0.20,-0.06,1.66),(-0.16,-0.07,1.52)],
    [(-0.10,-0.10,1.78),(-0.15,-0.13,1.67),(-0.10,-0.14,1.54)],
    [(0.10,-0.10,1.78),(0.15,-0.13,1.67),(0.10,-0.14,1.54)],
    [(0.14,-0.02,1.77),(0.20,-0.06,1.66),(0.16,-0.07,1.52)],
    [(-0.05,-0.12,1.80),(-0.07,-0.16,1.72),(-0.04,-0.17,1.64)],
    [(0.05,-0.12,1.80),(0.07,-0.16,1.72),(0.04,-0.17,1.64)],
]
for i, pts in enumerate(strand_specs, 1):
    curve_strand(f'MESH_hair_strand_v002_{i:02d}', pts, 0.014, hair, hair_coll)

# Landmark empties document the next sculpt pass without changing geometry.
landmark_coll = bpy.data.collections.get('GUIDES_Zadziora_FACE') or bpy.data.collections.new('GUIDES_Zadziora_FACE')
if landmark_coll.name not in [c.name for c in bpy.context.scene.collection.children]:
    bpy.context.scene.collection.children.link(landmark_coll)
for obj in list(landmark_coll.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
landmarks = {
    'LM_brow_L': (-0.064,-0.155,1.70), 'LM_brow_R': (0.064,-0.155,1.70),
    'LM_eye_L': (-0.064,-0.155,1.635), 'LM_eye_R': (0.064,-0.155,1.635),
    'LM_nose_tip': (0,-0.175,1.565), 'LM_upper_lip': (0,-0.16,1.515),
    'LM_chin': (0,-0.13,1.455), 'LM_freckle_center': (0,-0.17,1.595),
}
for name, loc in landmarks.items():
    o = bpy.data.objects.new(name, None)
    o.empty_display_type = 'SPHERE'
    o.empty_display_size = 0.012
    o.color = (1.0, 0.25, 0.05, 0.75)
    o.location = loc
    landmark_coll.objects.link(o)

scene = bpy.context.scene
scene['version'] = 'v002'
scene['stage'] = 'head refinement blockout'
scene['face_reference_assets'] = 'Zadziora_face_identity_reference.png; Zadziora_face_body_sheet.png'
scene['next_review'] = 'front / 3-4 / profile likeness before sculpt approval'
print('Zadziora v002 head refinement created. Save as blender/Zadziora_head_refinement_v002.blend')
