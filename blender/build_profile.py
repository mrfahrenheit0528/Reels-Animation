"""
Page profile picture: the two friends from the balcony photo, in the reel style.
Run in a fresh copy of reel_template.blend. Output: square 1080x1080.
"""
import bpy, math
from mathutils import Vector, Quaternion
exec(open(r"F:\Working Folder\Nanay\blender\reel_tools.py", encoding="utf-8").read())
sc = bpy.context.scene

# ---------------------------------------------------------------- clean template
keep = ("Camera", "Light")
for o in list(bpy.data.objects):
    if o.name not in keep: bpy.data.objects.remove(o, do_unlink=True)
r = sc.render; r.resolution_x = r.resolution_y = 1080; r.resolution_percentage = 100
sc.frame_start = sc.frame_end = 1; sc.frame_set(1)
CH = coll("CHARACTERS"); ENV = coll("ENVIRONMENT")

def box(name, size, loc, mat, c, outline_t=0.012, rot=(0, 0, 0), par=None, shadow=True):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name; o.scale = size; apply_scale(o)
    o.data.materials.append(mat)
    if outline_t: outline(o, outline_t)
    o.parent = par; o.location = loc; o.rotation_euler = rot; o.visible_shadow = shadow; move_to(o, c); return o

def cyl(name, rad, depth, loc, mat, c, outline_t=0.008, rot=(0, 0, 0), par=None, verts=24, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=rad, depth=depth)
    else: bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=rad, radius2=r2, depth=depth)
    o = bpy.context.object; o.name = name; o.data.materials.append(mat); smooth(o)
    if outline_t: outline(o, outline_t)
    o.parent = par; o.location = loc; o.rotation_euler = rot; move_to(o, c); return o

def sph(name, rad, loc, mat, c, scale=(1, 1, 1), outline_t=0.008, par=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=rad); o = bpy.context.object
    o.name = name; o.scale = scale; apply_scale(o); o.data.materials.append(mat); smooth(o)
    if outline_t: outline(o, outline_t)
    o.parent = par; o.location = loc; o.rotation_euler = rot; move_to(o, c); return o

def torus(name, R, r_, loc, mat, c, par=None, rot=(math.radians(90), 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r_, major_segments=32, minor_segments=8)
    o = bpy.context.object; o.name = name; o.scale = scale; apply_scale(o); o.data.materials.append(mat); smooth(o)
    o.parent = par; o.location = loc; o.rotation_euler = rot; move_to(o, c); return o

def aim_arm(piv, target_local):
    """Point an arm pivot (arm hangs along -Z) at a point given in the character's local space."""
    d = (Vector(target_local) - piv.location).normalized()
    piv.rotation_euler = Vector((0, 0, -1)).rotation_difference(d).to_euler()

HR = 0.24
def on_face(x, z, extra=0.0):
    return (x, -math.sqrt(max(HR**2 - x**2 - z**2, 0)) - 0.004 - extra, z)

def plaid(name):
    """Red / navy / white plaid toon material (two crossing band textures)."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links
    tc = nt.nodes.new("ShaderNodeTexCoord")
    gn = nt.nodes.new("ShaderNodeGroup"); gn.node_tree = toon_group(); gn.inputs["Shadow"].default_value = 0.68
    out = nt.nodes.new("ShaderNodeOutputMaterial"); L.new(gn.outputs[0], out.inputs[0])
    base = nt.nodes.new("ShaderNodeRGB"); base.outputs[0].default_value = (0.96, 0.93, 0.92, 1)
    prev = base.outputs[0]
    for direction, col, sc_, pos in (("X", (0.82, 0.12, 0.14, 1), 18, 0.55), ("Z", (0.82, 0.12, 0.14, 1), 18, 0.55),
                                     ("X", (0.16, 0.2, 0.45, 1), 9, 0.82), ("Z", (0.16, 0.2, 0.45, 1), 9, 0.82)):
        w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = 'BANDS'; w.bands_direction = direction
        w.inputs["Scale"].default_value = sc_; w.inputs["Distortion"].default_value = 0
        L.new(tc.outputs["Object"], w.inputs["Vector"])
        rp = nt.nodes.new("ShaderNodeMath"); rp.operation = 'GREATER_THAN'; rp.inputs[1].default_value = pos
        L.new(w.outputs["Fac"], rp.inputs[0])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY' if col[2] > 0.3 else 'MIX'
        mix.inputs["B"].default_value = col
        fac = nt.nodes.new("ShaderNodeMath"); fac.operation = 'MULTIPLY'; fac.inputs[1].default_value = 0.85
        L.new(rp.outputs[0], fac.inputs[0]); L.new(fac.outputs[0], mix.inputs["Factor"])
        L.new(prev, mix.inputs["A"]); prev = mix.outputs["Result"]
    L.new(prev, gn.inputs["Color"])
    m.diffuse_color = (0.8, 0.3, 0.3, 1)
    return m

INK = flat("M_PP_Ink", (0.04, 0.04, 0.05))
WHITE = toon("M_PP_White", (0.97, 0.97, 0.95), 0.8)
KHAKI = (0.74, 0.62, 0.45)
SKIN_A = (0.86, 0.62, 0.46); SKIN_B = (0.78, 0.54, 0.38)
HAIR = (0.05, 0.04, 0.04)

# ================================================================ FRIEND A (left): sunglasses, doodle shirt, thumbs up, soda
A = make_character("FriendA", loc=(-0.31, 0, 0), skin=SKIN_A, shirt=(0.97, 0.97, 0.95), pants=KHAKI,
                   shoes=(0.2, 0.2, 0.2), hair="short", hair_color=HAIR, height=1.0)
A.rotation_euler[2] = math.radians(12)
headA = bpy.data.objects["FriendA_Head"]
hm = toon("M_FriendA_Hair", HAIR)
sph("FriendA_Fringe", 1, (0.02, -0.14, 0.13), hm, CH, scale=(0.22, 0.1, 0.1), par=headA, rot=(math.radians(-20), math.radians(8), 0))
sph("FriendA_HairTop", 1, (0, 0.0, 0.17), hm, CH, scale=(0.25, 0.24, 0.1), par=headA)
for sx in (1, -1):
    sph(f"FriendA_Sideburn{sx}", 1, (0.22 * sx, -0.02, 0.0), hm, CH, scale=(0.04, 0.09, 0.12), par=headA)
# round sunglasses (dark lenses, silver rims, bridge, temples)
LENS = flat("M_PP_Lens", (0.08, 0.09, 0.12)); RIM = toon("M_PP_Silver", (0.8, 0.82, 0.86), 0.6)
for sx, x in (("L", 0.085), ("R", -0.085)):
    p = on_face(x, 0.03, 0.045)
    ln = _disc(f"FriendA_Lens_{sx}", 0.062, 0.006, LENS, p, headA); ln.rotation_euler = (math.radians(90), 0, -math.atan2(x, HR)); move_to(ln, CH)
    hl = _disc(f"FriendA_LensShine_{sx}", 0.016, 0.004, flat("M_PP_Shine", (0.75, 0.8, 0.9)), (0.022, 0.022, 0.004), ln, rot=(0, 0, 0)); move_to(hl, CH)
    rim = torus(f"FriendA_Rim_{sx}", 0.064, 0.006, p, RIM, CH, par=headA, rot=(math.radians(90), 0, -math.atan2(x, HR)))
    tm = box(f"FriendA_Temple_{sx}", (0.008, 0.26, 0.008), (0.215 if x > 0 else -0.215, -0.13, 0.04), RIM, CH, 0, par=headA)
box("FriendA_Bridge", (0.05, 0.008, 0.008), (0, on_face(0, 0.05, 0.05)[1], 0.05), RIM, CH, 0, par=headA)
# collar + undershirt + doodles on the shirt
torsoA = bpy.data.objects["FriendA_Torso"]
for sx in (1, -1):
    box(f"FriendA_Collar{sx}", (0.1, 0.02, 0.05), (0.07 * sx, -0.14, 0.255), WHITE, CH, 0.005, par=torsoA, rot=(0, math.radians(35 * sx), 0))
DOOD = [flat("M_PP_DRed", (0.9, 0.15, 0.15)), flat("M_PP_DYel", (1, 0.8, 0.15)), INK, flat("M_PP_DGrn", (0.3, 0.7, 0.45))]
def decal_text(name, body, loc, size, mat, rot_y=0.0):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.font = font(FONT_CAPTION); cu.extrude = 0.001
    o = bpy.data.objects.new(name, cu); CH.objects.link(o); o.data.materials.append(mat)
    o.parent = torsoA; o.location = loc; o.rotation_euler = (math.radians(90), rot_y, 0); o.visible_shadow = False
    return o
decal_text("FriendA_D9", "9", (-0.1, -0.157, -0.13), 0.13, INK, 0.2)
decal_text("FriendA_DBang", "!", (0.06, -0.157, 0.12), 0.08, DOOD[0], -0.15)
decal_text("FriendA_DGuo", "Guo", (0.11, -0.157, -0.04), 0.045, DOOD[0], 0.3)
decal_text("FriendA_DBolt", "Z", (-0.1, -0.157, 0.05), 0.08, DOOD[1], 0.5)
for k, (x, z, s, mt) in enumerate(((0.03, -0.1, 0.03, DOOD[2]), (-0.03, 0.14, 0.02, DOOD[3]), (-0.13, 0.15, 0.02, DOOD[2]), (-0.14, -0.04, 0.025, DOOD[1]))):
    t = torus(f"FriendA_DRing{k}", s, 0.003, (x, -0.153, z), mt, CH, par=torsoA)
for k, (x, z) in enumerate(((0.0, 0.02), (0.05, -0.17), (-0.06, -0.19), (0.12, -0.15))):
    decal_text(f"FriendA_DStar{k}", "*", (x, -0.157, z), 0.06, INK)
# white belt end hanging down
box("FriendA_Belt", (0.04, 0.01, 0.24), (-0.1, -0.16, 0.7), WHITE, CH, 0.004, par=A)
# right arm (screen-left): thumbs up held forward
armR = bpy.data.objects["FriendA_Arm_R"]; aim_arm(armR, (-0.34, -0.06, 0.7))
handR = bpy.data.objects["FriendA_Hand_R"]
SKA = bpy.data.materials["M_FriendA_Skin"]
sph("FriendA_Thumb", 1, (0, 0, 0), SKA, CH, scale=(0.032, 0.032, 0.07), par=handR, outline_t=0.012)
bpy.data.objects["FriendA_Thumb"].location = (0, 0, 0)
# left arm (screen-right): soda bottle at the belly
armL = bpy.data.objects["FriendA_Arm_L"]; aim_arm(armL, (0.12, -0.38, 0.88))
handL = bpy.data.objects["FriendA_Hand_L"]
BOT = bpy.data.objects.new("FriendA_Bottle", None); CH.objects.link(BOT); BOT.parent = A
GLASS = toon("M_PP_Bottle", (0.85, 0.9, 0.92), 0.75); RED = toon("M_PP_SodaRed", (0.86, 0.1, 0.12), 0.65)
cyl("Bottle_Body", 0.045, 0.2, (0, 0, 0), GLASS, CH, par=BOT)
cyl("Bottle_Label", 0.056, 0.085, (0, 0, -0.02), RED, CH, 0.004, par=BOT)
cyl("Bottle_Neck", 0.045, 0.07, (0, 0, 0.13), GLASS, CH, par=BOT, r2=0.018)
cyl("Bottle_Cap", 0.02, 0.025, (0, 0, 0.175), RED, CH, 0.004, par=BOT)

# ================================================================ FRIEND B (right): glasses, plaid shirt, sipping, watch
B = make_character("FriendB", loc=(0.34, 0.06, 0), skin=SKIN_B, shirt=(0.8, 0.3, 0.3), pants=KHAKI,
                   shoes=(0.2, 0.2, 0.2), hair="short", hair_color=HAIR, height=1.02)
B.rotation_euler[2] = math.radians(-32)
for o in [B] + list(B.children_recursive):
    if o.type == 'MESH' and o.active_material and o.active_material.name == "M_FriendB_Shirt":
        o.material_slots[0].material = plaid("M_FriendB_Plaid")
headB = bpy.data.objects["FriendB_Head"]; hmB = toon("M_FriendB_Hair", HAIR)
sph("FriendB_Fringe", 1, (0.03, -0.15, 0.12), hmB, CH, scale=(0.2, 0.08, 0.08), par=headB, rot=(math.radians(-25), math.radians(-6), 0))
sph("FriendB_HairTop", 1, (0, 0.0, 0.16), hmB, CH, scale=(0.25, 0.24, 0.1), par=headB)
FR = toon("M_PP_FrameBlack", (0.08, 0.08, 0.1), 0.8)
for sx, x in (("L", 0.085), ("R", -0.085)):
    p = on_face(x, 0.035, 0.055)
    torus(f"FriendB_Frame_{sx}", 0.062, 0.011, p, FR, CH, par=headB, rot=(math.radians(90), 0, -math.atan2(x, HR)), scale=(1.2, 0.85, 1))
box("FriendB_Bridge", (0.05, 0.009, 0.009), (0, on_face(0, 0.06, 0.06)[1], 0.06), FR, CH, 0, par=headB)
sph("FriendB_Mustache", 1, on_face(0, -0.045, 0.002), flat("M_PP_Stache", (0.25, 0.17, 0.12)), CH, scale=(0.045, 0.008, 0.009), par=headB, outline_t=0)
torsoB = bpy.data.objects["FriendB_Torso"]
for sx in (1, -1):
    box(f"FriendB_Collar{sx}", (0.1, 0.02, 0.05), (0.07 * sx, -0.14, 0.255), plaid("M_FriendB_Plaid"), CH, 0.005, par=torsoB, rot=(0, math.radians(35 * sx), 0))
for k in range(4):
    cyl(f"FriendB_Button{k}", 0.012, 0.006, (0, -0.152, 0.17 - k * 0.11), WHITE, CH, 0, par=torsoB, rot=(math.radians(90), 0, 0))
# right arm (screen-left): paper cup to the mouth; watch on the wrist
armBR = bpy.data.objects["FriendB_Arm_R"]; aim_arm(armBR, (-0.32, -0.1, 0.72))
handBR = bpy.data.objects["FriendB_Hand_R"]
CUP = bpy.data.objects.new("FriendB_Cup", None); CH.objects.link(CUP); CUP.parent = B
CUPW = toon("M_PP_Cup", (0.96, 0.92, 0.82), 0.78)
cyl("Cup_Body", 0.062, 0.13, (0, 0, 0), CUPW, CH, par=CUP, r2=0.048)
cyl("Cup_Band", 0.058, 0.04, (0, 0, -0.01), toon("M_PP_CupBand", (0.55, 0.38, 0.25)), CH, 0.003, par=CUP)
cyl("Cup_Tea", 0.042, 0.004, (0, 0, -0.05), toon("M_PP_Tea", (0.6, 0.38, 0.18)), CH, 0, par=CUP)
STEEL = toon("M_PP_Steel", (0.78, 0.8, 0.84), 0.6)
cyl("FriendB_WatchBand", 0.068, 0.045, (0, 0, -0.44), STEEL, CH, 0.005, par=armBR)
wf = cyl("FriendB_WatchFace", 0.035, 0.02, (0, -0.066, -0.44), STEEL, CH, 0.004, par=armBR, rot=(math.radians(90), 0, 0))
cyl("FriendB_WatchScreen", 0.025, 0.004, (0, -0.077, -0.44), flat("M_PP_LCD", (0.6, 0.68, 0.6)), CH, 0, par=armBR, rot=(math.radians(90), 0, 0))
# left arm (screen-right): phone + wallet in hand, low
armBL = bpy.data.objects["FriendB_Arm_L"]; aim_arm(armBL, (0.24, -0.35, 0.82))
handBL = bpy.data.objects["FriendB_Hand_L"]
PH = bpy.data.objects.new("FriendB_Phone", None); CH.objects.link(PH); PH.parent = handBL; PH.location = (0, -0.03, 0.0)
box("Phone_Body", (0.15, 0.08, 0.012), (0, 0, 0), toon("M_PP_Phone", (0.2, 0.22, 0.26)), CH, 0.004, par=PH)
box("Wallet", (0.13, 0.08, 0.02), (0.01, 0.0, -0.018), toon("M_PP_Wallet", (0.2, 0.4, 0.75)), CH, 0.004, par=PH)

bpy.context.view_layer.update()
# place handheld props at the hands (world -> character local)
def put(prop, hand, offset, rot):
    wm = hand.matrix_world.translation + Vector(offset)
    prop.location = prop.parent.matrix_world.inverted() @ wm; prop.rotation_euler = rot
put(BOT, handL, (0, 0, 0.06), (math.radians(8), math.radians(-10), 0))
put(CUP, handBR, (0.0, -0.03, 0.05), (0, 0, 0))
bpy.data.objects["FriendA_Thumb"].location = (0, 0, 0)
th = bpy.data.objects["FriendA_Thumb"]; th.hide_render = True; th.hide_viewport = True; th.parent = A; th.location = A.matrix_world.inverted() @ (handR.matrix_world.translation + Vector((0, 0, 0.065)))
set_expression(A, "smug"); set_expression(B, "neutral")
for n in ("FriendA_Arm_L", "FriendA_Arm_R", "FriendB_Arm_R", "FriendB_Arm_L"):
    for o in [bpy.data.objects[n]] + list(bpy.data.objects[n].children_recursive): o.visible_shadow = False
for o in bpy.data.objects:
    if any(k in o.name for k in ("Lens", "Rim_", "Temple", "Bridge", "Frame_")): o.visible_shadow = False

# ================================================================ BALCONY + VIEW
GREEN = toon("M_PP_Rail", (0.45, 0.68, 0.45), 0.7)
for k in range(13):
    box("Rail_Bar", (0.03, 0.03, 1.2), (-1.8 + k * 0.3, 0.75, 0.6), GREEN, ENV, 0.008)
box("Rail_Top", (4.2, 0.07, 0.06), (0, 0.75, 1.2), GREEN, ENV, 0.01)
box("Rail_Mid", (4.2, 0.05, 0.04), (0, 0.75, 0.55), GREEN, ENV, 0.008)
box("Balcony_Floor", (6, 3, 0.1), (0, 0, -0.05), toon_tex("M_PP_Tile", "brick", (0.9, 0.86, 0.78), (0.75, 0.7, 0.62), scale=3, plane="XY"), ENV, 0)
FIELD = toon("M_PP_Field", (0.55, 0.75, 0.45), 0.85)
box("Field", (200, 120, 0.1), (0, 64, -3), FIELD, ENV, 0, shadow=False)
POND = toon("M_PP_Pond", (0.7, 0.84, 0.9), 0.9)
box("Pond", (14, 3, 0.11), (-3, 14, -2.99), POND, ENV, 0, shadow=False)
TREE = toon("M_PP_Tree", (0.25, 0.55, 0.35), 0.7)
BLUEB = toon("M_PP_Bldg", (0.55, 0.75, 0.92), 0.8); ROOF = toon("M_PP_Roof", (0.95, 0.88, 0.7), 0.8)
for k, (x, w, h) in enumerate(((-9, 5, 2.5), (-3, 3, 2), (4, 6, 3), (10, 4, 2.2))):
    box(f"Bldg{k}", (w, 2, h), (x, 34, -3 + h / 2), BLUEB, ENV, 0.05, shadow=False)
    box(f"BldgRoof{k}", (w + 0.3, 2.2, 0.3), (x, 34, -3 + h + 0.15), ROOF, ENV, 0.05, shadow=False)
for k, (x, y, s) in enumerate(((-12, 30, 2.2), (-6, 28, 1.8), (0.5, 31, 2.5), (7, 29, 2), (13, 30, 2.4), (-1, 22, 1.4), (6, 20, 1.6))):
    sph(f"Tree{k}", 1, (x, y, -3 + s * 0.9), TREE, ENV, scale=(s, s, s * 0.9), outline_t=0.06)
set_sky("day")

cam = bpy.data.objects["Camera"]; cam.animation_data_clear()
cam.data.lens = 70; cam.data.sensor_fit = 'AUTO'; cam.data.clip_start = 0.05; cam.data.clip_end = 300
cam.location = (0.0, -3.45, 1.62); cam.rotation_euler = look_at_rot(cam.location, (0.0, 0, 1.42))
sun = bpy.data.objects.get("Light")
if sun: sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
