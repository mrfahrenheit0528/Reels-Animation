"""
Page cover photo (1640x624, Facebook page cover): the two friends on the balcony + music props + "MUSIC IN LIFE".
Builds on build_profile.py. Keep text and characters inside the centre ~68% (phones crop the sides).
"""
import bpy, math, random
from mathutils import Vector
exec(open(r"F:\Working Folder\Nanay\blender\build_profile.py", encoding="utf-8").read())
random.seed(7)
sc = bpy.context.scene; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 1640, 624, 100
PROPS = coll("PROPS")
set_expression(B, "happy")

# ---- wider balcony railing
for n in ("Rail_Top", "Rail_Mid"):
    o = bpy.data.objects[n]; o.scale.x = 2.6
for k in range(-14, 12):
    x = k * 0.3 + 0.0
    if -1.8 <= x <= 1.81: continue
    box("Rail_Bar", (0.03, 0.03, 1.2), (x, 0.75, 0.6), GREEN, ENV, 0.008)

# ---- boombox on the railing (left of Friend A)
BB = bpy.data.objects.new("Boombox", None); PROPS.objects.link(BB); BB.location = (1.02, 0.72, 1.23); BB.scale = (0.78, 0.78, 0.78); BB.rotation_euler[2] = math.radians(-12)
BODY = toon("M_PP_Boombox", (0.92, 0.35, 0.3), 0.65); GREY = toon("M_PP_Grille", (0.2, 0.2, 0.24), 0.7)
box("BB_Body", (0.62, 0.2, 0.32), (0, 0, 0.16), BODY, PROPS, 0.012, par=BB)
for sx in (-1, 1):
    cyl(f"BB_Speaker{sx}", 0.1, 0.03, (0.18 * sx, -0.1, 0.15), GREY, PROPS, 0.008, par=BB, rot=(math.radians(90), 0, 0))
    cyl(f"BB_Cone{sx}", 0.04, 0.035, (0.18 * sx, -0.11, 0.15), toon("M_PP_Cone", (0.85, 0.85, 0.88)), PROPS, 0.005, par=BB, rot=(math.radians(90), 0, 0))
box("BB_Tape", (0.14, 0.02, 0.09), (0, -0.1, 0.18), toon("M_PP_Tape", (0.95, 0.85, 0.55)), PROPS, 0.005, par=BB)
for k in range(4):
    box(f"BB_Btn{k}", (0.03, 0.03, 0.02), (-0.06 + k * 0.04, -0.03, 0.33), GREY, PROPS, 0.003, par=BB)
box("BB_HandleTop", (0.4, 0.03, 0.03), (0, 0, 0.42), GREY, PROPS, 0.006, par=BB)
for sx in (-1, 1):
    box(f"BB_HandleLeg{sx}", (0.03, 0.03, 0.1), (0.19 * sx, 0, 0.36), GREY, PROPS, 0.006, par=BB)

# ---- headphones around Friend A's neck
headA_ = bpy.data.objects["FriendA_Head"]
HP = toon("M_PP_Headphones", (0.15, 0.15, 0.18), 0.7); HPC = toon("M_PP_HPCushion", (0.25, 0.75, 0.95), 0.7)
hb = torus("FriendA_HPBand", 0.275, 0.022, (0, 0.02, 0.0), HP, CH, par=headA_, rot=(math.radians(90), 0, 0))
import bmesh
bm = bmesh.new(); bm.from_mesh(hb.data)   # keep only the arch over the head (torus local +Y = up after the 90deg X turn)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.02], context='VERTS'); bm.to_mesh(hb.data); bm.free()
outline(hb, 0.008)
for sx in (-1, 1):
    cyl(f"FriendA_HPCup{sx}", 0.085, 0.07, (0.27 * sx, 0.02, 0.0), HPC, CH, 0.008, par=headA_, rot=(0, math.radians(90), 0))

# ---- floating music notes
NOTE_COLS = [flat("M_PP_NoteY", (1, 0.8, 0.15)), flat("M_PP_NoteP", (1, 0.45, 0.65)), flat("M_PP_NoteB", (0.35, 0.65, 1)), flat("M_PP_NoteW", (1, 1, 1))]
def note(loc, s, mat, double=False, tilt=0.0):
    root = bpy.data.objects.new("Note", None); PROPS.objects.link(root); root.location = loc
    root.rotation_euler = (0, math.radians(tilt), 0); root.scale = (s, s, s)
    heads = [(0, 0)] + ([(0.32, 0.08)] if double else [])
    for hx, hz in heads:
        sph("Note_Head", 1, (hx, 0, hz), mat, PROPS, scale=(0.11, 0.05, 0.08), outline_t=0.02, par=root, rot=(0, math.radians(-25), 0))
        box("Note_Stem", (0.03, 0.03, 0.42), (hx + 0.09, 0, hz + 0.21), mat, PROPS, 0.02, par=root)
    if double:
        b = box("Note_Beam", (0.36, 0.03, 0.07), (0.25, 0, 0.42 + 0.04), mat, PROPS, 0.02, par=root); b.rotation_euler = (0, math.radians(-12), 0)
    else:
        f_ = box("Note_Flag", (0.14, 0.03, 0.05), (0.16, 0, 0.36), mat, PROPS, 0.02, par=root); f_.rotation_euler = (0, math.radians(40), 0)
    return root
for (x, z, s, double, tilt) in ((-2.2, 1.95, 0.45, True, 8), (-0.72, 2.05, 0.4, False, -10), (-2.35, 1.3, 0.3, False, 12),
                                (0.75, 1.95, 0.45, True, -8), (1.45, 1.5, 0.34, False, 10), (-0.05, 2.15, 0.3, False, 6),
                                (-2.75, 2.1, 0.32, False, -12), (1.5, 2.15, 0.3, False, -5)):
    note((x, -0.2, z), s, random.choice(NOTE_COLS), double, tilt)

# ---- title text "MUSIC IN LIFE" (flat colour, black outline + drop shadow, caption style)
def title_word(name, body, size, mat, loc, rot_y=0.0, fit_w=None):
    """Flat-colour text with a fat black outline and a soft drop shadow (same idea as the reel captions)."""
    def mk(nm, m, offset, extrude):
        cu = bpy.data.curves.new(nm, 'FONT'); cu.body = body; cu.size = size; cu.font = font(FONT_CAPTION)
        cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.offset = offset; cu.extrude = extrude
        o = bpy.data.objects.new(nm, cu); PROPS.objects.link(o); o.data.materials.append(m); o.visible_shadow = False
        return o
    o = mk(name, mat, 0.0, 0.004)
    bpy.context.view_layer.update()
    k = fit_w / o.dimensions.x if fit_w else 1.0
    edge = 0.022 / k
    ol = mk(name + "_Outline", flat("M_UI_Black", (0, 0, 0)), edge, 0.004)
    sh = mk(name + "_Shadow", flat("M_PP_TitleShadow", (0.08, 0.06, 0.18)), edge, 0.004)
    rot = (math.radians(90), rot_y, 0)
    for ob, dy, dxz in ((o, 0.0, (0, 0)), (ol, 0.01, (0, 0)), (sh, 0.02, (0.03, -0.035))):
        ob.scale = (k, k, k); ob.rotation_euler = rot
        ob.location = (loc[0] + dxz[0], loc[1] + dy, loc[2] + dxz[1])
    return o
YEL = flat("M_PP_TitleYellow", (1.0, 0.8, 0.12)); WHT = flat("M_PP_TitleWhite", (1, 1, 1))
TX = -1.42
title_word("Title_MUSIC", "MUSIC", 0.4, YEL, (TX, -0.45, 1.7), math.radians(-4), fit_w=1.15)
title_word("Title_INLIFE", "IN LIFE", 0.3, WHT, (TX, -0.45, 1.27), math.radians(-4), fit_w=0.95)

# ---- camera: characters right of centre, title left of centre
cam.data.lens = 50
cam.location = (-0.6, -6.6, 1.55); cam.rotation_euler = look_at_rot(cam.location, (-0.6, 0, 1.45))
