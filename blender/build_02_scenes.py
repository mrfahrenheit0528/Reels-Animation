# Reel 02 "Last Christmas" (v2): scenes, characters, camera and HUD.
# Exec'd by build_02.py after the shared helpers, materials and sets (village, living room, studio, record desk).

# ----------------------------------------------------------- shot boundaries (cut in the pause between phrases)
def mid(i): return f((SEGMENTS[i][1] + SEGMENTS[i + 1][0]) / 2)
CUTS = [1] + [mid(i) for i in (1, 3, 5, 6, 9, 14, 15, 16, 17, 22, 23, 25)] + [END + 1]
SHOT = {n: (CUTS[k], CUTS[k + 1] - 1) for k, n in enumerate(
    ("rec_in", "house", "living", "comesdown", "synth", "bandaid", "chart2", "donate", "memorial", "chart2021", "tribute", "chart2023", "rec_out"))}
def A(n): return SHOT[n][0]
def Bf(n): return SHOT[n][1]
t_up = mid(4)            # living room: Andrew watching TV, then George on the stairs

# ----------------------------------------------------------- extra helpers
def world_text(name, body, size, mat, loc, c, rot=(math.radians(90), 0, 0), font_path=FONT_CAPTION, edge=0.012, align='CENTER', parent=None):
    """Flat text standing in the scene, with an optional black outline copy behind it."""
    out = []
    layers = [(name, mat, 0.0, 0.0)] + ([(name + "_Ol", flat("M_UI_Black", (0, 0, 0)), edge, 0.004)] if edge > 0 else [])
    for nm, m, off, dy in layers:
        cu = bpy.data.curves.new(nm, 'FONT'); cu.body = body; cu.size = size; cu.font = font(font_path)
        cu.align_x = align; cu.align_y = 'CENTER'; cu.offset = off; cu.extrude = 0.002
        o = bpy.data.objects.new(nm, cu); c.objects.link(o); o.data.materials.append(m); o.visible_shadow = False
        o.rotation_euler = rot; o.location = (loc[0], loc[1] + dy, loc[2])
        if parent: o.parent = parent
        out.append(o)
    if len(out) > 1 and parent is None:
        out[1].parent = out[0]; out[1].location = (0, 0, -0.004); out[1].rotation_euler = (0, 0, 0)
    return out[0]

def group(name, c, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); c.objects.link(e); e.location = loc; return e

def kid(o, par, loc, rot=None):
    o.parent = par; o.location = loc
    if rot is not None: o.rotation_euler = rot
    return o

def walk(root, f0, f1, period=8, amp=28):
    for side, sgn in (("L", 1), ("R", -1)):
        piv = bpy.data.objects[f"{root.name}_Leg_{side}"]
        fr, i = f0, 0
        while fr <= f1:
            piv.rotation_euler = (math.radians(amp * sgn * (1 if i % 2 == 0 else -1)), 0, 0); piv.keyframe_insert("rotation_euler", frame=fr)
            fr += period; i += 1
        piv.rotation_euler = (0, 0, 0); piv.keyframe_insert("rotation_euler", frame=f1 + 1)

def park(root, f_in, f_out, far=(0, 0, -200)):
    """Keep a character in place only for [f_in, f_out); parked far below the floor otherwise
    (face parts have their own visibility drivers, so hiding is done by moving)."""
    home = root.location.copy()
    for fr, loc in ((1, far), (f_in - 1, far), (f_in, home), (f_out, far)):
        if fr < 1: continue
        root.location = loc; root.keyframe_insert("location", frame=fr)
    set_interp(root, "location", 'CONSTANT'); root.location = home

def key_loc(o, pairs, interp='LINEAR'):
    for fr, loc in pairs:
        o.location = loc; o.keyframe_insert("location", frame=fr)
    set_interp(o, "location", interp)

def key_scale(o, pairs, interp='BEZIER'):
    for fr, s_ in pairs:
        o.scale = (s_, s_, s_); o.keyframe_insert("scale", frame=fr)
    set_interp(o, "scale", interp)

def key_rotz(o, pairs, interp='CONSTANT'):
    for fr, deg in pairs:
        o.rotation_euler[2] = math.radians(deg); o.keyframe_insert("rotation_euler", index=2, frame=fr)
    set_interp(o, "rotation_euler", interp)

def vis_keys(objs, f_in, f_out):
    for o in objs:
        for fr, hide in ((1, True), (f_in - 1, True), (f_in, False), (f_out, True)):
            if fr < 1: continue
            o.hide_render = hide; o.keyframe_insert("hide_render", frame=fr)
        set_interp(o, "hide_render")

def grid_mat(name, base, line, scale=9.0, width=0.9):
    """Toon fabric: base colour crossed by thin lines both ways (Andrew's jacket)."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); Lk = nt.links
    tc = nt.nodes.new("ShaderNodeTexCoord")
    gn = nt.nodes.new("ShaderNodeGroup"); gn.node_tree = toon_group(); gn.inputs["Shadow"].default_value = 0.72
    out = nt.nodes.new("ShaderNodeOutputMaterial"); Lk.new(gn.outputs[0], out.inputs[0])
    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = 'MAXIMUM'
    for i, d in enumerate(("X", "Z")):
        w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = 'BANDS'; w.bands_direction = d
        w.inputs["Scale"].default_value = scale; w.inputs["Distortion"].default_value = 0
        Lk.new(tc.outputs["Object"], w.inputs["Vector"])
        g_ = nt.nodes.new("ShaderNodeMath"); g_.operation = 'GREATER_THAN'; g_.inputs[1].default_value = width
        Lk.new(w.outputs["Fac"], g_.inputs[0]); Lk.new(g_.outputs[0], mx.inputs[i])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (*base, 1); mix.inputs["B"].default_value = (*line, 1)
    Lk.new(mx.outputs[0], mix.inputs["Factor"]); Lk.new(mix.outputs["Result"], gn.inputs["Color"])
    m.diffuse_color = (*base, 1)
    return m

def set_shirt(root_name, mat):
    old = bpy.data.materials.get(f"M_{root_name}_Shirt")
    for o in bpy.data.objects:
        if o.type == 'MESH':
            for sl_ in o.material_slots:
                if sl_.material == old: sl_.material = mat

GEORGE_SKIN = (0.95, 0.74, 0.58)
JACKET_NAVY = (0.11, 0.15, 0.36)
CH = C("CHARACTERS"); PR = C("PROPS")
WHITE_F = flat("M_UI_White", (1, 1, 1)); YEL_F = flat("M_UI_Yellow", (1.0, 0.78, 0.1)); RED_F = flat("M_LC_RedFlat", (0.95, 0.2, 0.2))
INK_F = flat("M_UI_Black", (0, 0, 0))
HEART_FONT = r"C:\Windows\Fonts\seguisym.ttf"
ZIP = toon("M_Zip", (0.75, 0.75, 0.8), 0.7)
ANDREW_JACKET = grid_mat("M_AndrewJacket", (0.96, 0.96, 0.95), (0.3, 0.45, 0.85), scale=7.5, width=0.9)

def jacket_bits(name, collar_mat, zip_mat=None, tee=(0.97, 0.97, 0.95)):
    torso = bpy.data.objects[f"{name}_Torso"]
    for sx in (1, -1):
        c_ = box(f"{name}_Collar{sx}", (0.1, 0.03, 0.06), (0, 0, 0), collar_mat, CH, 0.006)
        kid(c_, torso, (0.065 * sx, -0.14, 0.25), (0, math.radians(30 * sx), 0))
    if zip_mat:
        z_ = box(f"{name}_Zip", (0.012, 0.012, 0.42), (0, 0, 0), zip_mat, CH, 0); kid(z_, torso, (0, -0.153, -0.04))

GEORGE_HAIR = (0.42, 0.27, 0.13); GEORGE_HILITE = (0.86, 0.66, 0.34)
def make_george(name, loc):
    """George, 1984: big feathered mullet with golden highlights, hoop earring, dark jacket."""
    g = make_character(name, loc=loc, skin=GEORGE_SKIN, hair="short", hair_color=GEORGE_HAIR, shirt=JACKET_NAVY,
                       pants=(0.18, 0.2, 0.32), shoes=(0.12, 0.1, 0.1), height=1.0)
    hd = bpy.data.objects[f"{name}_Head"]; hm = bpy.data.materials[f"M_{name}_Hair"]
    hl = toon(f"M_{name}_HairHi", GEORGE_HILITE)
    def blob(part, mat, loc_, sc_, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1); o = bpy.context.object
        o.name = f"{name}_{part}"; o.scale = sc_; ink(o, mat, 0.02); o.parent = hd; o.location = loc_
        o.rotation_euler = tuple(math.radians(v) for v in rot); move_to(o, CH); return o
    blob("HairTop", hm, (0, 0.02, 0.2), (0.29, 0.27, 0.2))                       # big blow-dried volume on top
    blob("HairTopHi", hl, (-0.05, -0.04, 0.3), (0.21, 0.19, 0.1), (0, -12, 0))     # golden highlights
    blob("HairQuiff", hl, (0.06, -0.12, 0.28), (0.18, 0.13, 0.09), (0, -15, 0))   # lifted front
    blob("HairFringe", hl, (0.09, -0.19, 0.185), (0.17, 0.07, 0.06), (0, -25, 0))  # fringe swept to one side
    for sx in (1, -1):
        blob(f"HairWing{sx}", hm, (0.2 * sx, 0.1, 0.09), (0.09, 0.17, 0.13))                # feathered sides, behind the ears
        blob(f"HairWingHi{sx}", hl, (0.23 * sx, 0.06, 0.16), (0.05, 0.12, 0.07), (0, -20 * sx, 0))
        blob(f"HairFlick{sx}", hm, (0.15 * sx, 0.17, -0.14), (0.09, 0.08, 0.07), (0, 30 * sx, 0))  # short flicks at the nape
    blob("HairBack", hm, (0, 0.14, -0.02), (0.23, 0.13, 0.17))                    # short mullet, stops at the neck
    # thick dark brows
    BROW = flat(f"M_{name}_Brow", (0.22, 0.13, 0.07))
    for sx in (1, -1):
        x, z = 0.085 * sx, 0.07
        y = -math.sqrt(max(0.24 ** 2 - x ** 2 - z ** 2, 0)) - 0.006
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1); br = bpy.context.object
        br.name = f"{name}_Brow{sx}"; br.scale = (0.055, 0.012, 0.016); br.data.materials.append(BROW); br.visible_shadow = False
        br.parent = hd; br.location = (x, y, z); br.rotation_euler = (0, math.radians(5 * sx), math.atan2(x, -y) * 0 + math.radians(18 * sx)); move_to(br, CH)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.03, minor_radius=0.007, major_segments=20, minor_segments=6); er = bpy.context.object
    er.name = f"{name}_Earring"; er.data.materials.append(GOLD); er.parent = hd; er.location = (0.24, -0.04, -0.12)
    er.rotation_euler = (0, math.radians(90), 0); move_to(er, CH)
    jacket_bits(name, bpy.data.materials[f"M_{name}_Shirt"], ZIP)
    return g

def make_andrew(name, loc):
    a_ = make_character(name, loc=loc, skin=(0.97, 0.78, 0.63), hair="short", hair_color=(0.12, 0.08, 0.06),
                        shirt=(0.96, 0.96, 0.95), pants=(0.12, 0.14, 0.3), shoes=(0.95, 0.95, 0.95), height=1.02)
    set_shirt(name, ANDREW_JACKET)
    hd = bpy.data.objects[f"{name}_Head"]; hm = bpy.data.materials[f"M_{name}_Hair"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1); q = bpy.context.object
    q.name = f"{name}_Quiff"; q.scale = (0.2, 0.14, 0.1); ink(q, hm, 0.02); q.parent = hd; q.location = (0.02, -0.08, 0.2); move_to(q, CH)
    jacket_bits(name, ANDREW_JACKET, None, tee=(0.25, 0.35, 0.7))
    return a_

# ----------------------------------------------------------- reusable props
def plant(name, loc, c, s=1.0):
    cyl(name + "_Pot", 0.18 * s, 0.3 * s, (loc[0], loc[1], loc[2] + 0.15 * s), toon("M_Pot", (0.75, 0.4, 0.25)), c, outline_t=0.01)
    for k in range(5):
        a_ = k * 1.26
        ball(name + "_Leaf", 0.16 * s, (loc[0] + 0.12 * s * math.cos(a_), loc[1] + 0.12 * s * math.sin(a_), loc[2] + (0.42 + 0.1 * (k % 2)) * s),
             PINE, c, 0.01, scale=(1, 1, 1.4))

def poster(name, loc, size, col1, col2, c, rot_z=0.0, plane_rot=(math.radians(90), 0, 0)):
    p_ = box(name, (size[0], 0.02, size[1]), loc, toon(f"M_{name}", col1, 0.85), c, 0.008, rot=(0, 0, rot_z), shadow=False)
    s_ = box(name + "_Art", (size[0] * 0.6, 0.022, size[1] * 0.35), loc, flat(f"M_{name}_Art", col2), c, 0, rot=(0, 0, rot_z), shadow=False)
    return p_

def drum_kit(name, loc, c):
    x, y, z = loc
    SHELL = toon(f"M_{name}_Shell", (0.8, 0.15, 0.2), 0.6); HEAD = toon("M_DrumHead", (0.95, 0.93, 0.88), 0.8); CYM = toon("M_Cymbal", (0.95, 0.78, 0.3), 0.6)
    cyl(name + "_Bass", 0.32, 0.32, (x, y, z + 0.33), SHELL, c, rot=(math.radians(90), 0, 0), outline_t=0.012)
    cyl(name + "_BassHead", 0.3, 0.02, (x, y - 0.17, z + 0.33), HEAD, c, rot=(math.radians(90), 0, 0), outline_t=0.006)
    for k, (dx, dy, dz, r_) in enumerate(((-0.4, -0.15, 0.62, 0.16), (0.18, 0.05, 0.78, 0.13), (-0.12, 0.05, 0.8, 0.13), (0.45, -0.1, 0.55, 0.18))):
        cyl(f"{name}_Tom{k}", r_, 0.14, (x + dx, y + dy, z + dz), SHELL, c, outline_t=0.008)
        cyl(f"{name}_TomHead{k}", r_ * 0.95, 0.01, (x + dx, y + dy, z + dz + 0.075), HEAD, c, outline_t=0)
    for k, (dx, dy, h) in enumerate(((-0.65, 0.1, 1.05), (0.6, 0.25, 1.25), (-0.3, 0.35, 1.3))):
        cyl(f"{name}_CymStand{k}", 0.012, h, (x + dx, y + dy, z + h / 2), CHROME, c, verts=8, outline_t=0.004)
        cyl(f"{name}_Cym{k}", 0.2, 0.012, (x + dx, y + dy, z + h + 0.01), CYM, c, outline_t=0.005, rot=(math.radians(8), 0, 0))

def guitar(name, loc, c, rot_z=0.0, body=(0.9, 0.45, 0.1)):
    gp = group(name, c, loc); gp.rotation_euler = (math.radians(-12), 0, rot_z)
    BODY = toon(f"M_{name}_Body", body, 0.62)
    kid(ball(name + "_Low", 0.2, (0, 0, 0), BODY, c, 0.01, scale=(1, 0.35, 1)), gp, (0, 0, 0.45))
    kid(ball(name + "_Up", 0.15, (0, 0, 0), BODY, c, 0.01, scale=(1, 0.35, 1)), gp, (0, 0, 0.68))
    kid(cyl(name + "_Hole", 0.05, 0.02, (0, 0, 0), COAL, c, outline_t=0, rot=(math.radians(90), 0, 0)), gp, (0, -0.07, 0.6))
    kid(box(name + "_Neck", (0.05, 0.03, 0.55), (0, 0, 0), WOOD, c, 0.005), gp, (0, -0.02, 1.0))
    kid(box(name + "_Headstock", (0.08, 0.03, 0.12), (0, 0, 0), DARK, c, 0.005), gp, (0, -0.02, 1.32))
    for sx in (-1, 1):
        kid(box(name + "_StandLeg", (0.025, 0.025, 0.5), (0, 0, 0), DARK, c, 0.004, rot=(0, math.radians(25 * sx), 0)), gp, (0.12 * sx, 0.05, 0.22))
    return gp

def amp(name, loc, c, s=1.0):
    box(name, (0.6 * s, 0.35 * s, 0.55 * s), (loc[0], loc[1], loc[2] + 0.275 * s), toon("M_Amp", (0.12, 0.12, 0.14), 0.7), c, 0.012, bevel=0.02)
    box(name + "_Grille", (0.5 * s, 0.02 * s, 0.35 * s), (loc[0], loc[1] - 0.18 * s, loc[2] + 0.24 * s),
        toon_tex("M_AmpGrille", "stripes", (0.35, 0.32, 0.28), (0.25, 0.22, 0.2), scale=40, plane="XZ", width=0.6), c, 0)
    box(name + "_Panel", (0.5 * s, 0.02 * s, 0.07 * s), (loc[0], loc[1] - 0.18 * s, loc[2] + 0.47 * s), GOLD, c, 0)

def foam_wall(name, loc, size, c, col=(0.2, 0.22, 0.32)):
    box(name, (size[0], 0.12, size[1]), loc, toon_tex(f"M_{name}", "brick", col, tuple(v * 0.7 for v in col), scale=3.2, shadow=0.7), c, 0.02, shadow=False)

# ===================================================================== EXTERIOR: George visits his parents (village set)
mum = make_character("Mum", loc=(-0.15, 7.55, 0), hair="bun", shirt=(0.55, 0.3, 0.6), pants=(0.3, 0.25, 0.35),
                     shoes=(0.3, 0.1, 0.15), hair_color=(0.4, 0.3, 0.2), height=0.95)
mum.rotation_euler[2] = math.radians(-25)
g_ext = make_george("George_Ext", (0.9, 6.4, 0))
gift = box("George_Ext_Gift", (0.26, 0.2, 0.2), (0, 0, 0), toon("M_Gift", (0.2, 0.6, 0.35)), CH, 0.008)
kid(gift, bpy.data.objects["George_Ext_Hand_L"], (0, -0.06, 0.08))
kid(box("George_Ext_GiftRibbon", (0.27, 0.05, 0.21), (0, 0, 0), RED_F, CH, 0), gift, (0, 0, 0))
arm_pose(g_ext, "L", A("house"), 20, fwd_deg=-50)
key_rotz(g_ext, ((A("house"), 160), (A("house") + 40, 160), (A("house") + 41, 20)))
key_loc(g_ext, ((A("house"), (0.9, 4.6, 0)), (A("house") + 40, (0.75, 6.4, 0))))
walk(g_ext, A("house"), A("house") + 40)
for fr, up in ((A("house") + 42, 10), (A("house") + 48, 150), (A("house") + 56, 120), (A("house") + 64, 150), (A("house") + 72, 125)):
    arm_pose(g_ext, "R", fr, up)
set_expression(g_ext, "happy", A("house")); set_expression(mum, "happy", A("house"))
# 80s hatchback in the driveway + a wreath on the neighbour's door
HB = toon("M_Hatchback", (0.85, 0.2, 0.15))
box("Hatch_Body", (1.6, 3.2, 0.6), (-3.6, 4.3, 0.55), HB, V, 0.02, bevel=0.08)
box("Hatch_Cabin", (1.45, 1.9, 0.5), (-3.6, 4.6, 1.05), HB, V, 0.02, bevel=0.06)
box("Hatch_Window", (1.47, 1.7, 0.36), (-3.6, 4.6, 1.07), WIN_NIGHT, V, 0)
box("Hatch_RoofSnow", (1.3, 1.6, 0.08), (-3.6, 4.6, 1.33), SNOW_PLAIN, V, 0.01, bevel=0.03)
for wx in (-0.75, 0.75):
    for wy in (-1.0, 1.0):
        cyl("Hatch_Wheel", 0.28, 0.2, (-3.6 + wx, 4.3 + wy, 0.28), DARK, V, rot=(0, math.radians(90), 0), outline_t=0.01)

# ===================================================================== LIVING ROOM: Andrew + TV, stairs to an upstairs landing
O = Vector((500, 0, 0))
SOFA = toon("M_Sofa", (0.45, 0.25, 0.55), 0.65)
SX, SY = -0.6, -0.9
sofa = group("Sofa", L, P(SX, SY, 0)); sofa.rotation_euler[2] = math.radians(50)
for nm, size, off in (("Sofa_Seat", (1.6, 0.8, 0.35), (0, 0, 0.3)), ("Sofa_Back", (1.6, 0.25, 0.55), (0, 0.32, 0.65)),
                      ("Sofa_ArmL", (0.2, 0.8, 0.35), (0.8, 0, 0.55)), ("Sofa_ArmR", (0.2, 0.8, 0.35), (-0.8, 0, 0.55))):
    kid(box(nm, size, (0, 0, 0), SOFA, L, 0.015, bevel=0.06), sofa, off)
kid(box("Sofa_Cushion", (0.35, 0.15, 0.3), (0, 0, 0), toon("M_Cushion", (0.95, 0.75, 0.3)), L, 0.01, bevel=0.06), sofa, (0.55, 0.18, 0.62))
cyl("Room_RugSofa", 1.5, 0.02, P(0.4, -1.7, 0.012), toon_tex("M_Rug2", "stripes", (0.25, 0.45, 0.6), (0.85, 0.8, 0.6), scale=6, plane="XY", width=0.8), L, verts=40, outline_t=0, shadow=False)
TVX, TVY = 1.6, -2.4
tv = group("TV", L, P(TVX, TVY, 0)); tv.rotation_euler[2] = math.radians(50 + 180)
for nm, size, off, mat in (("TV_Stand", (0.9, 0.5, 0.5), (0, 0, 0.25), WOOD), ("TV_Body", (0.75, 0.55, 0.6), (0, 0, 0.8), toon("M_TVBody", (0.3, 0.28, 0.27)))):
    kid(box(nm, size, (0, 0, 0), mat, L, 0.015, bevel=0.04), tv, off)
kid(box("TV_Screen", (0.55, 0.02, 0.42), (0, 0, 0), flat("M_TVGlow", (0.55, 0.85, 1.0)), L, 0), tv, (0, -0.28, 0.82))
for k in range(4):
    kid(box("TV_Tape", (0.12, 0.03, 0.2), (0, 0, 0), toon(f"M_Tape{k}", [(0.9, 0.3, 0.3), (0.2, 0.2, 0.25), (0.3, 0.5, 0.9), (0.95, 0.8, 0.3)][k]), L, 0.004), tv, (-0.3 + k * 0.05, 0.05, 0.6))
bpy.ops.object.light_add(type='POINT', location=P(TVX - 0.5, TVY + 0.6, 0.9)); tvl = bpy.context.object
tvl.name = "TV_Light"; tvl.data.energy = 40; tvl.data.color = (0.6, 0.8, 1.0); move_to(tvl, L)
# coffee table, floor lamp, plant, bookshelf, 80s posters
box("CoffeeTable", (0.9, 0.5, 0.06), P(0.5, -1.6, 0.42), WOOD, L, 0.012)
for sx in (-0.38, 0.38):
    for sy in (-0.18, 0.18):
        box("CoffeeTable_Leg", (0.05, 0.05, 0.4), P(0.5 + sx, -1.6 + sy, 0.2), WOOD, L, 0.006)
cyl("CoffeeTable_Mug", 0.05, 0.1, P(0.35, -1.55, 0.5), RED_F, L, outline_t=0.005)
box("CoffeeTable_Mag", (0.25, 0.32, 0.015), P(0.65, -1.62, 0.46), toon("M_Mag", (0.3, 0.7, 0.85)), L, 0.004, rot=(0, 0, 0.3))
cyl("FloorLamp_Pole", 0.02, 1.6, P(-1.6, 0.1, 0.8), GOLD, L, verts=8, outline_t=0.005)
cyl("FloorLamp_Shade", 0.25, 0.3, P(-1.6, 0.1, 1.65), toon("M_LampShade2", (1, 0.9, 0.7), 0.9), L, verts=20, r2=0.15, outline_t=0.01)
bpy.ops.object.light_add(type='POINT', location=P(-1.6, 0.0, 1.5)); fll = bpy.context.object
fll.name = "FloorLamp_Light"; fll.data.energy = 60; fll.data.color = (1, 0.8, 0.5); move_to(fll, L)
plant("Room_Plant", P(1.2, 3.2, 0), L, 1.3)
box("WallClock", (0.4, 0.05, 0.4), P(4.4, 3.88, 2.75), toon("M_ClockFace", (0.97, 0.95, 0.88), 0.85), L, 0.012, shadow=False)
box("WallClock_Hand", (0.02, 0.02, 0.14), P(4.4, 3.84, 2.8), INK_F, L, 0, shadow=False)
plant("Room_Plant2", P(4.9, 0.8, 0), L, 1.4)
poster("Room_Poster1", P(-2.9, 3.88, 2.45), (0.6, 0.85), (0.15, 0.15, 0.25), (1.0, 0.35, 0.6), L)
poster("Room_Poster2", P(5.38, -1.0, 2.0), (0.7, 0.9), (0.95, 0.9, 0.3), (0.2, 0.6, 0.9), L, rot_z=math.radians(90))
# upstairs landing (second floor) with railing and George's bedroom door
LAND = toon_tex("M_Landing", "planks", (0.58, 0.35, 0.19), (0.32, 0.18, 0.09), scale=1.6, plane="XY")
box("Landing_Floor", (1.5, 2.6, 0.2), P(-4.25, 0.95, 1.88), LAND, L, 0.015, shadow=False)
box("Landing_Fascia", (0.06, 2.6, 0.2), P(-3.49, 0.95, 1.88), TRIM, L, 0.008, shadow=False)
for py in (0.0, 2.2):
    box("Landing_Post", (0.12, 0.12, 1.78), P(-3.56, py, 0.89), WOOD, L, 0.01, shadow=False)
for k in range(9):
    box("Landing_Baluster", (0.04, 0.04, 0.9), P(-3.55, -0.25 + k * 0.3, 2.43), TRIM, L, 0.006, shadow=False)
box("Landing_Rail", (0.08, 2.6, 0.08), P(-3.55, 0.95, 2.9), TRIM, L, 0.01, shadow=False)
box("Landing_EndRail", (1.5, 0.08, 0.08), P(-4.25, 2.22, 2.9), TRIM, L, 0.01, shadow=False)
for k in range(5):
    box("Landing_EndBaluster", (0.04, 0.04, 0.9), P(-4.85 + k * 0.3, 2.22, 2.43), TRIM, L, 0.006, shadow=False)
box("Landing_UpperWall", (0.2, 10, 1.2), P(-5, 0, 4.6), WALL_SIDE, L, 0, shadow=False)
box("Bedroom_DoorFrame", (0.08, 1.05, 2.05), P(-4.9, 1.3, 2.98 - 0.02), TRIM, L, 0.012, shadow=False)
box("Bedroom_Dark", (0.02, 0.9, 1.9), P(-4.86, 1.3, 2.93), flat("M_DoorwayDark", (0.06, 0.05, 0.08)), L, 0, shadow=False)
hinge = group("Bedroom_Hinge", L, P(-4.83, 0.85, 1.98))
kid(box("Bedroom_Door", (0.08, 0.9, 1.9), (0, 0, 0), DOOR, L, 0.012, shadow=False), hinge, (0, 0.45, 0.95))
kid(ball("Bedroom_Knob", 0.035, (0, 0, 0), GOLD, L, 0.004), hinge, (0.06, 0.75, 0.92))
for nm, sz, col in (("Bedroom_Sign", (0.03, 0.35, 0.18), toon("M_BedroomSign", (0.95, 0.95, 0.9), 0.85)), ("Bedroom_SignArt", (0.035, 0.21, 0.06), RED_F)):
    kid(box(nm, sz, (0, 0, 0), col, L, 0.006 if nm == "Bedroom_Sign" else 0, shadow=False), hinge, (0.04, 0.45, 1.42))
poster("Landing_Poster", P(-4.88, 0.2, 2.9), (0.5, 0.7), (0.1, 0.1, 0.15), (0.3, 0.9, 0.9), L, rot_z=math.radians(90))
# Andrew sitting on the sofa, watching TV
andrew = make_andrew("Andrew_Home", P(SX, SY - 0.05, -0.24))
andrew.rotation_euler[2] = math.radians(50 + 360)
for side in ("L", "R"):
    bpy.data.objects[f"Andrew_Home_Leg_{side}"].rotation_euler = (math.radians(-82), 0, 0)
arm_pose(andrew, "L", 1, 0, fwd_deg=-35); arm_pose(andrew, "R", 1, 0, fwd_deg=-35)
set_expression(andrew, "neutral", 1)
# George climbs the stairs, walks along the landing and into his bedroom
g_home = make_george("George_Home", P(-4.2, -4.0, 0))
g_up0 = t_up + 1; g_top = g_up0 + 30; g_door = g_top + 18
key_rotz(g_home, ((1, 180), (g_top, 180), (g_top + 1, 165), (g_door - 6, 165), (g_door - 5, 90 + 180), (Bf("living"), 270), (A("comesdown"), -12)))
DOOR_P = P(-4.82, 1.3, 1.98)
key_loc(g_home, ((1, P(-4.2, -4.0, 0)), (g_up0, P(-4.2, -3.6, 0)), (g_top, P(-4.2, -0.3, 1.98)),
                 (g_door - 6, P(-4.3, 1.15, 1.98)), (g_door, DOOR_P), (g_door + 1, P(-4.7, 1.3, -60)),
                 (A("comesdown"), P(-3.1, -3.6, 0))))
for fc in all_fcurves(g_home):
    if fc.data_path == "location":
        for kp in fc.keyframe_points:
            if int(kp.co.x) in (g_door, g_door + 1): kp.interpolation = 'CONSTANT'
walk(g_home, g_up0, g_door, period=6)
key_rotz(hinge, ((1, 0), (g_door - 12, 0), (g_door - 4, 100), (g_door + 6, 100), (g_door + 14, 0)), 'BEZIER')   # opens, he goes in, it closes
arm_pose(g_home, "L", g_door - 14, 0); arm_pose(g_home, "L", g_door - 10, 70, fwd_deg=-30); arm_pose(g_home, "L", g_door - 2, 0)
# "...and comes back down with Last Christmas": cassette held up, Andrew turns
cas = group("Cassette", CH)
kid(box("Cassette_Body", (0.2, 0.03, 0.13), (0, 0, 0), toon("M_Cassette", (0.95, 0.95, 0.92)), CH, 0.006), cas, (0, 0, 0))
kid(box("Cassette_Label", (0.16, 0.032, 0.06), (0, 0, 0), RED_F, CH, 0), cas, (0, 0, 0.02))
cas.parent = bpy.data.objects["George_Home_Hand_R"]; cas.location = (0, -0.08, 0.06)
arm_pose(g_home, "R", Bf("living"), 0); arm_pose(g_home, "R", A("comesdown"), 150, fwd_deg=-20)
show_range(cas, A("comesdown"), Bf("comesdown") + 1)
set_expression(g_home, "happy", A("comesdown"))
key_rotz(andrew, ((1, 50 + 360), (A("comesdown") + 8, 50 + 360), (A("comesdown") + 9, -40 + 360)))
set_expression(andrew, "shocked", A("comesdown") + 9); set_expression(andrew, "happy", A("comesdown") + 30)
for k in range(4):
    n = ball("LR_Note", 0.06, P(-3.0, -3.7, 1.9), YEL_F, L, 0.008, shadow=False)
    st_ = box("LR_NoteStem", (0.014, 0.014, 0.14), (0, 0, 0), YEL_F, L, 0, shadow=False); kid(st_, n, (0.05, 0, 0.07))
    f0 = A("comesdown") + 12 + k * 10
    key_loc(n, ((f0, P(-2.7 + k * 0.15, -3.75, 1.6)), (f0 + 35, P(-2.3 + k * 0.3, -3.7, 2.4))))
    show_range(n, f0, Bf("comesdown") + 1)

# ===================================================================== STUDIO (x=600): recording room, Band Aid, donation, tribute
O = Vector((600, 0, 0))
# --- recording corner for George (right side)
KX, KY = 5.2, 0.1
foam_wall("Rec_FoamWall", P(KX, 1.55, 1.7), (3.6, 3.4), S)
box("Rec_CtrlWindowFrame", (1.3, 0.08, 0.8), P(KX - 0.7, 1.46, 2.15), WOOD, S, 0.015, shadow=False)
box("Rec_CtrlWindow", (1.15, 0.06, 0.65), P(KX - 0.7, 1.43, 2.15), flat("M_CtrlGlass", (0.25, 0.4, 0.6)), S, 0, shadow=False)
for k in range(5):
    box("Rec_CtrlLight", (0.05, 0.02, 0.05), P(KX - 1.1 + k * 0.2, 1.4, 1.9), [RED_F, YEL_F, flat("M_GreenLED", (0.3, 1, 0.4))][k % 3], S, 0, shadow=False)
syn = group("Synth", S, P(KX, KY, 0))
for nm, size, off, mat in (("Synth_Body", (1.25, 0.42, 0.1), (0, 0, 0.95), toon("M_SynthBody", (0.2, 0.2, 0.24))),
                           ("Synth_Keys", (1.1, 0.2, 0.03), (0, -0.09, 1.01), toon_tex("M_SynthKeys", "stripes", (0.97, 0.97, 0.95), (0.08, 0.08, 0.1), scale=55, plane="XY", width=0.86)),
                           ("Synth_Panel", (1.1, 0.14, 0.02), (0, 0.12, 1.01), toon("M_SynthPanel", (0.35, 0.35, 0.4)))):
    kid(box(nm, size, (0, 0, 0), mat, S, 0.008), syn, off)
for sx in (-1, 1):
    for a_ in (20, -20):
        kid(box("Synth_Leg", (0.04, 0.04, 1.0), (0, 0, 0), CHROME, S, 0.005), syn, (0.4 * sx, 0, 0.47), (0, math.radians(a_), 0))
for k in range(5):
    cyl("Synth_Knob", 0.02, 0.02, P(KX - 0.4 + k * 0.12, KY + 0.12, 1.03), RED_F if k == 2 else CHROME, S, outline_t=0.003)
for sx in (-1, 1):   # studio monitors on stands
    cyl("Monitor_Stand", 0.02, 1.2, P(KX + 0.95 * sx, KY + 0.3, 0.6), DARK, S, verts=8, outline_t=0.004)
    box("Monitor", (0.24, 0.24, 0.36), P(KX + 0.95 * sx, KY + 0.3, 1.38), toon("M_Monitor", (0.15, 0.15, 0.17)), S, 0.01, bevel=0.02)
    cyl("Monitor_Cone", 0.08, 0.02, P(KX + 0.95 * sx, KY + 0.17, 1.33), toon("M_Cone2", (0.85, 0.85, 0.88)), S, outline_t=0.004, rot=(math.radians(90), 0, 0))
drum_kit("Rec_Drums", P(KX - 1.9, 0.9, 0), S)
guitar("Rec_Guitar", P(KX + 1.7, 0.6, 0), S, rot_z=math.radians(-15))
amp("Rec_Amp", P(KX + 1.6, 1.15, 0), S)
mic_stand("Rec_Mic", KX - 0.55, KY - 0.25, 1.4)
g_syn = make_george("George_Synth", P(KX, KY + 0.62, 0))
for fr in range(A("synth"), Bf("synth") + 1, 5):
    up = 4 if (fr // 5) % 2 else 0
    arm_pose(g_syn, "L", fr, up, fwd_deg=-62); arm_pose(g_syn, "R", fr, 4 - up, fwd_deg=-62)
set_expression(g_syn, "happy", A("synth")); park(g_syn, A("synth"), Bf("synth") + 1)
# headphones on George at the synth
hdS = bpy.data.objects["George_Synth_Head"]
bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.02, major_segments=32, minor_segments=8)
hpb = bpy.context.object; hpb.name = "George_Synth_HPBand"; hpb.data.materials.append(DARK); move_to(hpb, CH)
hpb.parent = hdS; hpb.location = (0, 0.02, 0.0); hpb.rotation_euler = (math.radians(90), 0, 0)
import bmesh
bm = bmesh.new(); bm.from_mesh(hpb.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.02], context='VERTS'); bm.to_mesh(hpb.data); bm.free()
outline(hpb, 0.008)
for sx in (-1, 1):
    kid(cyl(f"George_Synth_HPCup{sx}", 0.08, 0.06, (0, 0, 0), RED_F, CH, outline_t=0.008), hdS, (0.26 * sx, 0.02, 0.0), (0, math.radians(90), 0))
bpy.ops.object.light_add(type='SPOT', location=P(KX, -1.6, 3.9)); ks = bpy.context.object
ks.name = "Spot_Synth"; ks.data.energy = 900; ks.data.spot_size = math.radians(40); ks.data.color = (1, 0.92, 0.8)
ks.rotation_euler = look_at_rot(ks.location, P(KX, KY + 0.4, 1.0)); move_to(ks, S)

# --- Band Aid group on the riser; George front row centre; studio gear behind them
foam_wall("BA_FoamWall", P(0, 2.4, 1.9), (6.4, 3.6), S, col=(0.24, 0.2, 0.3))
for k, x in enumerate((-2.4, -0.8, 0.8, 2.4)):
    box("BA_Panel", (1.2, 0.08, 1.6), P(x, 2.3, 2.1), toon(f"M_BAPanel{k}", [(0.85, 0.3, 0.35), (0.3, 0.55, 0.85), (0.95, 0.75, 0.3), (0.35, 0.7, 0.5)][k], 0.75), S, 0.015, shadow=False)
drum_kit("BA_Drums", P(-2.6, 1.5, 0.25), S)
amp("BA_Amp", P(2.5, 1.6, 0.25), S, 1.2)
guitar("BA_Guitar", P(2.0, 1.4, 0.25), S, rot_z=math.radians(10), body=(0.2, 0.35, 0.8))
for k, x in enumerate((-2.2, 2.2)):
    cyl("BA_MusicStand", 0.015, 1.1, P(x, 0.1, 0.8), DARK, S, verts=8, outline_t=0.004)
    box("BA_MusicSheet", (0.4, 0.02, 0.3), P(x, 0.08, 1.4), toon("M_Sheet", (0.98, 0.97, 0.92), 0.85), S, 0.005, rot=(math.radians(-20), 0, 0))
BA = []
BA_LOOKS = [("short", (0.15, 0.1, 0.08), (0.2, 0.2, 0.25)), ("bun", (0.85, 0.7, 0.4), (0.9, 0.3, 0.5)), ("afro", (0.1, 0.07, 0.05), (0.95, 0.7, 0.15)),
            ("side_part", (0.6, 0.35, 0.15), (0.3, 0.6, 0.85)), ("short", (0.9, 0.85, 0.6), (0.15, 0.15, 0.15)), ("bun", (0.2, 0.12, 0.08), (0.4, 0.75, 0.5)),
            ("side_part", (0.3, 0.2, 0.1), (0.9, 0.5, 0.2))]
BA_POS = [(-1.6, 0.75), (-0.8, 0.8), (0.0, 0.85), (0.8, 0.8), (1.6, 0.75), (-0.75, -0.05), (0.75, -0.05)]
for i, ((hair, hc, shirt), (x, y)) in enumerate(zip(BA_LOOKS, BA_POS)):
    ch_ = make_character(f"BA_{i}", loc=P(x, y, 0.25), hair=hair, hair_color=hc, shirt=shirt, pants=(0.2, 0.2, 0.28),
                         shoes=(0.1, 0.1, 0.1), skin=random.choice([(0.98, 0.76, 0.6), (0.6, 0.4, 0.28), (0.9, 0.68, 0.5)]),
                         height=random.uniform(0.95, 1.04))
    BA.append(ch_)
g_ba = make_george("George_BA", P(0.0, -0.1, 0.25)); BA.append(g_ba)
ba_mics = []
for i, x in enumerate((-0.75, 0.0, 0.75)):
    mic_stand(f"BAMic_{i}", x, -0.6, 1.3, z0=0.25)
    ba_mics += [o for o in bpy.data.objects if o.name.startswith(f"BAMic_{i}_")]
for ch_ in BA:
    park(ch_, A("bandaid"), Bf("bandaid") + 1)
    talk(ch_, A("bandaid") + random.randint(0, 6), Bf("bandaid"), "happy", "shocked", 7)
vis_keys(ba_mics, A("bandaid"), Bf("bandaid") + 1)
t_george = f(SEGMENTS[14][0])
bpy.ops.object.light_add(type='SPOT', location=P(0, -1.8, 3.95)); gs = bpy.context.object
gs.name = "Spot_GeorgeBA"; gs.data.spot_size = math.radians(22); gs.data.spot_blend = 0.25; gs.data.color = (1, 0.92, 0.75)
gs.rotation_euler = look_at_rot(gs.location, P(0, -0.1, 1.2)); move_to(gs, S)
key_light(gs, ((1, 0), (t_george - 1, 0), (t_george, 2500), (Bf("bandaid"), 2500), (Bf("bandaid") + 1, 0)))
bpy.ops.object.light_add(type='AREA', location=P(0, -2.5, 3.6)); wash = bpy.context.object
wash.name = "Wash_BandAid"; wash.data.size = 5; wash.data.color = (1, 0.85, 0.7); wash.rotation_euler = look_at_rot(wash.location, P(0, 0.4, 1.0)); move_to(wash, S)
key_light(wash, ((1, 0), (A("bandaid") - 1, 0), (A("bandaid"), 900), (t_george - 1, 900), (t_george, 250), (Bf("bandaid"), 250), (Bf("bandaid") + 1, 0)))
set_expression(g_ba, "happy", t_george)
# the Band Aid set dressing is only seen in that shot (the tribute later uses the same stage)
ba_dress = [o for o in S.objects if o.name.startswith(("BA_", "BAMic_")) and not o.name.startswith(tuple(f"BA_{i}" for i in range(10)))]

# --- donation corner (left side)
DX, DY = -5.5, 0.0
foam_wall("Don_Wall", P(DX, 1.3, 1.7), (3.4, 3.4), S, col=(0.3, 0.25, 0.22))
box("Donate_Table", (1.1, 0.6, 0.06), P(DX, DY - 0.3, 0.8), WOOD, S, 0.012)
for sx in (-0.45, 0.45):
    box("Donate_TableLeg", (0.06, 0.06, 0.8), P(DX + sx, DY - 0.3, 0.4), WOOD, S, 0.008)
box("Donate_Box", (0.6, 0.4, 0.45), P(DX, DY - 0.3, 1.06), toon("M_DonateBox", (0.95, 0.85, 0.3)), S, 0.012)
box("Donate_Slot", (0.3, 0.08, 0.01), P(DX, DY - 0.3, 1.29), COAL, S, 0)
world_text("Donate_Label", "FAMINE RELIEF", 0.07, toon("M_DonateText", (0.6, 0.1, 0.1), 0.8), P(DX, DY - 0.505, 1.1), S, edge=0.0)
world_text("Donate_Heart", "\u2665", 0.16, RED_F, P(DX, DY - 0.505, 1.2), S, font_path=HEART_FONT, edge=0.006)
for k in range(3):   # stacks of record boxes + a framed gold disc + a plant
    box("Don_RecordBox", (0.5, 0.4, 0.3), P(DX - 1.2, 0.6 + 0.02 * k, 0.15 + 0.3 * k), toon("M_RecBox", (0.7, 0.55, 0.35)), S, 0.01, rot=(0, 0, 0.1 * k))
box("Don_GoldFrame", (0.6, 0.05, 0.75), P(DX + 0.9, 1.2, 2.1), WOOD, S, 0.01, shadow=False)
cyl("Don_GoldDisc", 0.2, 0.02, P(DX + 0.9, 1.16, 2.15), GOLD, S, rot=(math.radians(90), 0, 0), outline_t=0.005)
plant("Don_Plant", P(DX + 1.2, 0.5, 0), S, 1.2)
g_don = make_george("George_Donate", P(DX + 0.05, DY + 0.35, 0))
arm_pose(g_don, "R", A("donate"), 0)
t_gives = T("gives")
arm_pose(g_don, "R", t_gives, 60, fwd_deg=-55); arm_pose(g_don, "R", t_gives + 25, 60, fwd_deg=-55); arm_pose(g_don, "R", t_gives + 35, 10)
set_expression(g_don, "happy", A("donate")); park(g_don, A("donate"), Bf("donate") + 1)
dh = world_text("Donate_Drop", "\u2665", 0.14, RED_F, P(DX - 0.2, DY - 0.32, 1.6), S, font_path=HEART_FONT, edge=0.006)
dh_ol = bpy.data.objects["Donate_Drop_Ol"]; dh_ol.parent = dh; dh_ol.location = (0, 0, -0.004); dh_ol.rotation_euler = (0, 0, 0)
key_loc(dh, ((t_gives + 6, P(DX - 0.25, DY - 0.32, 1.55)), (t_gives + 22, P(DX, DY - 0.32, 1.32))), 'BEZIER')
show_range(dh, t_gives + 6, t_gives + 23)
for k in range(6):
    sp_ = ball("Donate_Spark", 0.03, P(DX, DY - 0.3, 1.3), GOLD, S, 0, shadow=False)
    a_ = k * math.pi / 3
    key_loc(sp_, ((t_gives + 23, P(DX, DY - 0.3, 1.32)), (t_gives + 40, P(DX + 0.35 * math.cos(a_), DY - 0.45, 1.5 + 0.25 * math.sin(a_)))))
    show_range(sp_, t_gives + 23, t_gives + 44)

# --- tribute: Andrew beside George's empty mic on the stage, gentle snow
mic_stand("MemMic", 0.0, -0.1, 1.3, vintage=True, z0=0.25)
vis_keys([o for o in bpy.data.objects if o.name.startswith("MemMic_")], A("tribute"), Bf("tribute") + 1)
bpy.ops.object.light_add(type='SPOT', location=P(0, -0.6, 3.95)); ms = bpy.context.object
ms.name = "Spot_Memorial"; ms.data.spot_size = math.radians(30); ms.data.spot_blend = 0.5; ms.data.color = (1, 0.88, 0.65)
ms.rotation_euler = look_at_rot(ms.location, P(0, -0.1, 0.5)); move_to(ms, S)
key_light(ms, ((1, 0), (A("tribute") - 1, 0), (A("tribute"), 1500), (Bf("tribute"), 1500), (Bf("tribute") + 1, 0)))
mem_snow = snow_emitter("Tribute_Snow", P(0, -0.4, 3.9), (4.5, 3.5), 1600, S)
show_range(mem_snow, A("tribute"), Bf("tribute") + 1)
andrew_t = make_andrew("Andrew_Tribute", P(-0.75, 0.05, 0.25))
andrew_t.rotation_euler[2] = math.radians(40)
park(andrew_t, A("tribute"), Bf("tribute") + 1)
set_expression(andrew_t, "sad", A("tribute")); set_expression(andrew_t, "happy", A("tribute") + 45)
vis_keys(ba_dress, A("bandaid"), Bf("bandaid") + 1)

# ===================================================================== GRAVE IN THE SNOW (x=900), "George passed away on Christmas Day, 2016"
O = Vector((900, 0, 0)); GR = C("SET_Grave")
box("Grave_Ground", (60, 60, 0.2), P(0, 10, -0.1), SNOW, GR, 0)
for k, (x, y, s) in enumerate(((-8, 14, 5), (7, 16, 6), (0, 24, 9), (-16, 26, 10), (15, 28, 9))):
    ball(f"Grave_Hill{k}", 1, P(x, y, -s * 0.55), SNOW_PLAIN, GR, outline_t=0.06, scale=(s * 1.6, s * 0.7, s))
STONE_G = toon("M_Headstone", (0.62, 0.63, 0.68), 0.62)
box("Grave_Base", (1.2, 0.5, 0.2), P(0, 0.3, 0.1), STONE_G, GR, 0.015)
box("Grave_Stone", (0.9, 0.18, 0.9), P(0, 0.3, 0.65), STONE_G, GR, 0.015, bevel=0.02)
cyl("Grave_StoneTop", 0.45, 0.18, P(0, 0.3, 1.1), STONE_G, GR, verts=40, rot=(math.radians(90), 0, 0), outline_t=0.015)
box("Grave_SnowCap", (0.95, 0.24, 0.07), P(0, 0.3, 1.5), SNOW_PLAIN, GR, 0.01, bevel=0.03)
ball("Grave_SnowCapTop", 0.25, P(0, 0.3, 1.52), SNOW_PLAIN, GR, 0.01, scale=(1.6, 0.5, 0.3))
ENGRAVE = flat("M_Engrave", (0.32, 0.33, 0.38))
world_text("Grave_Heart", "\u2665", 0.22, ENGRAVE, P(0, 0.205, 1.12), GR, font_path=HEART_FONT, edge=0.0)
world_text("Grave_Years", "1963 \u2013 2016", 0.11, ENGRAVE, P(0, 0.205, 0.8), GR, edge=0.0)
box("Grave_Line", (0.5, 0.01, 0.015), P(0, 0.205, 0.66), ENGRAVE, GR, 0)
for k in range(7):   # red roses at the base
    x = -0.35 + k * 0.11
    cyl("Grave_Stem", 0.008, 0.22, P(x, 0.0, 0.25), PINE, GR, verts=6, outline_t=0, rot=(math.radians(-15), 0, 0))
    ball("Grave_Rose", 0.045, P(x, -0.03, 0.37 + 0.02 * (k % 2)), toon("M_Rose", (0.85, 0.08, 0.12), 0.6), GR, 0.006)
cyl("Grave_LanternBase", 0.08, 0.03, P(0.6, -0.05, 0.02), DARK, GR, outline_t=0.004)
box("Grave_Lantern", (0.12, 0.12, 0.2), P(0.6, -0.05, 0.14), flat("M_LanternGlow", (1, 0.75, 0.35)), GR, 0.008)
cyl("Grave_LanternTop", 0.09, 0.06, P(0.6, -0.05, 0.28), DARK, GR, r2=0.02, outline_t=0.004)
bpy.ops.object.light_add(type='POINT', location=P(0.6, -0.2, 0.3)); gl_ = bpy.context.object
gl_.name = "Grave_LanternLight"; gl_.data.energy = 25; gl_.data.color = (1, 0.7, 0.35); move_to(gl_, GR)
for k in range(9):   # little fence behind
    box("Grave_FencePost", (0.06, 0.06, 0.6), P(-2.0 + k * 0.5, 1.6, 0.3), DARK, GR, 0.006)
box("Grave_FenceRail", (4.2, 0.04, 0.04), P(0, 1.6, 0.5), DARK, GR, 0.005)
for (x, y, s) in ((-2.4, 3.5, 1.3), (2.6, 4.2, 1.6), (-4.5, 7, 1.8), (4.8, 8, 2.0), (0.8, 9, 1.5)):
    cyl("Grave_PineTrunk", 0.12 * s, 0.8 * s, P(x, y, 0.4 * s), TRUNK, GR, verts=8, outline_t=0.02)
    for k in range(3):
        cyl("Grave_PineTier", (0.9 - k * 0.22) * s, 1.3 * s, P(x, y, (1.2 + k * 0.7) * s), PINE, GR, verts=14, r2=0, outline_t=0.03)
        cyl("Grave_PineSnow", (0.45 - k * 0.1) * s, 0.65 * s, P(x, y, (1.55 + k * 0.7) * s), SNOW_PLAIN, GR, verts=14, r2=0, outline_t=0.02)
ball("Grave_Moon", 1.2, P(-6, 30, 12), flat("M_Moon", (1, 0.97, 0.85)), GR, 0)
snow_emitter("Grave_Snow", P(0, 2, 5), (12, 12), 4000, GR)
bpy.ops.object.light_add(type='AREA', location=P(0, -3, 3)); gm = bpy.context.object
gm.name = "Grave_Fill"; gm.data.size = 4; gm.data.energy = 250; gm.data.color = (0.7, 0.8, 1.0); gm.rotation_euler = look_at_rot(gm.location, P(0, 0.3, 0.8)); move_to(gm, GR)

# ===================================================================== CHART (x=800): TV-chart-show look with moving rows
O = Vector((800, 0, 0)); CHT = C("SET_Chart")
box("Chart_Wall", (9, 0.2, 7), P(0, 1.3, 3), toon_tex("M_ChartWall", "stripes", (0.16, 0.1, 0.3), (0.13, 0.08, 0.25), scale=7, plane="XZ", width=0.6), CHT, 0, shadow=False)
box("Chart_Floor", (9, 6, 0.1), P(0, 0, -0.05), toon_tex("M_ChartFloor", "planks", (0.2, 0.15, 0.3), (0.1, 0.07, 0.15), scale=1.5, plane="XY"), CHT, 0, shadow=False)
NEON = [flat("M_NeonPink", (1, 0.3, 0.7)), flat("M_NeonCyan", (0.3, 0.9, 1)), flat("M_NeonYellow", (1, 0.85, 0.3))]
for k, x in enumerate((-2.6, -1.9, 1.9, 2.6)):
    box("Chart_Neon", (0.08, 0.05, 4.4), P(x, 1.15, 2.4), NEON[k % 3], CHT, 0, shadow=False)
for k in range(18):
    ball("Chart_StarDot", 0.03, P(random.uniform(-3, 3), 1.18, random.uniform(0.4, 4.4)), WHITE_F, CHT, 0, shadow=False)
box("Chart_Frame", (2.5, 0.12, 3.3), P(0, 0.95, 1.85), GOLD, CHT, 0.02, shadow=False)
box("Chart_Board", (2.3, 0.1, 3.1), P(0, 0.9, 1.85), toon("M_ChartBoard", (0.1, 0.12, 0.3), 0.85), CHT, 0, shadow=False)
box("Chart_Header", (2.3, 0.06, 0.55), P(0, 0.86, 3.08), flat("M_ChartHeader", (0.85, 0.12, 0.2)), CHT, 0, shadow=False)
for k in range(10):
    ball("Chart_Bulb", 0.04, P(-1.15 + k * 0.255, 0.86, 3.5), BULBS[k % 4], CHT, 0.005, shadow=False)
bpy.ops.object.light_add(type='AREA', location=P(0, -2.5, 3.0)); cl_ = bpy.context.object
cl_.name = "Chart_Light"; cl_.data.size = 4; cl_.data.energy = 600; cl_.rotation_euler = look_at_rot(cl_.location, P(0, 0.9, 1.7)); move_to(cl_, CHT)
ZF = 0.82
SLOT_Z = [2.4, 1.72, 1.04]          # rows 1, 2, 3
BADGE = [toon("M_BadgeGold", (1.0, 0.78, 0.15), 0.7), toon("M_BadgeSilver", (0.8, 0.82, 0.88), 0.7), toon("M_BadgeBronze", (0.85, 0.5, 0.25), 0.7)]
NAVY_F = flat("M_ChartInk", (0.08, 0.1, 0.25))
for i, z in enumerate(SLOT_Z):     # rank badges stay put; the song rows move
    cyl(f"Chart_Badge{i+1}", 0.24, 0.05, P(-0.82, ZF + 0.02, z), BADGE[i], CHT, verts=32, rot=(math.radians(90), 0, 0), outline_t=0.012)
    world_text(f"Chart_BadgeNum{i+1}", str(i + 1), 0.3, NAVY_F, P(-0.82, ZF - 0.02, z - 0.01), CHT, edge=0.0)

def chart_row(name, title, artist, hot=False, blank=False):
    g_ = group(name, CHT, P(0.25, ZF, SLOT_Z[0]))
    col = (1.0, 0.86, 0.35) if hot else (0.86, 0.87, 0.95)
    kid(box(name + "_Panel", (1.55, 0.05, 0.52), (0, 0, 0), toon(f"M_{name}_Panel", col, 0.85), CHT, 0.012, bevel=0.04), g_, (0, 0.03, 0))
    if blank:     # other entries are left anonymous (grey bars), only our songs are named
        kid(box(name + "_Bar1", (1.0, 0.02, 0.09), (0, 0, 0), toon("M_ChartBar", (0.62, 0.64, 0.72), 0.9), CHT, 0), g_, (-0.12, -0.01, 0.08))
        kid(box(name + "_Bar2", (0.6, 0.02, 0.07), (0, 0, 0), toon("M_ChartBar2", (0.72, 0.74, 0.8), 0.9), CHT, 0), g_, (-0.32, -0.01, -0.1))
    else:
        t1 = world_text(name + "_Title", title, 0.17 if "\n" not in title else 0.12, NAVY_F, (0, 0, 0), CHT, edge=0.0); kid(t1, g_, (0, -0.02, 0.08 if "\n" not in title else 0.06), (math.radians(90), 0, 0))
        t2 = world_text(name + "_Artist", artist, 0.12, flat("M_ChartArtist", (0.75, 0.15, 0.2)), (0, 0, 0), CHT, edge=0.0); kid(t2, g_, (0, -0.02, -0.16), (math.radians(90), 0, 0))
    if hot:
        kid(box(name + "_Glow", (1.65, 0.04, 0.62), (0, 0, 0), flat("M_RowGlow", (1, 0.95, 0.6)), CHT, 0), g_, (0, 0.06, 0))
    return g_

def slot(i): return P(0.25, ZF, SLOT_Z[i])

def header(name, title, sub, f_in, f_out):
    g_ = group(name, CHT)
    world_text(name + "_T", title, 0.2, WHITE_F, P(0, ZF - 0.01, 3.12), CHT, parent=g_, edge=0.01)
    world_text(name + "_S", sub, 0.12, YEL_F, P(0, ZF - 0.01, 2.86), CHT, parent=g_, edge=0.008)
    show_range(g_, f_in, f_out)

def arrow_up(name, loc, f_in, f_out):
    a_ = world_text(name, "\u25b2", 0.25, flat("M_ArrowGreen", (0.3, 0.95, 0.4)), loc, CHT, font_path=HEART_FONT, edge=0.01)
    key_scale(a_, ((f_in, 0.01), (f_in + 6, 1.3), (f_in + 10, 1.0)))
    show_range(a_, f_in, f_out)

# 1984: Band Aid #1, Last Christmas tries to climb but is stuck at #2
a84, b84 = A("chart2"), Bf("chart2") + 1
header("H84", "UK SINGLES CHART", "CHRISTMAS 1984", a84, b84)
r_ba = chart_row("Row84_BandAid", "DO THEY KNOW IT'S\nCHRISTMAS?", "BAND AID"); key_loc(r_ba, ((1, slot(0)),))
r_lc84 = chart_row("Row84_LC", "LAST CHRISTMAS", "WHAM!", hot=True)
r_x84 = chart_row("Row84_X", "", "", blank=True); key_loc(r_x84, ((1, slot(2)),))
t_stuck = T("stuck")
key_loc(r_lc84, ((1, slot(1)), (t_stuck - 8, slot(1)), (t_stuck + 4, P(0.25, ZF, SLOT_Z[1] + 0.42)), (t_stuck + 9, P(0.25, ZF, SLOT_Z[1] + 0.38)),
                 (t_stuck + 16, slot(1)), (t_stuck + 19, P(0.25, ZF, SLOT_Z[1] + 0.05)), (t_stuck + 22, slot(1))), 'BEZIER')
for g_ in (r_ba, r_lc84, r_x84): show_range(g_, a84, b84)

# 2021: rises 3 -> 1 on "finally hit number one"
a21, b21 = A("chart2021"), Bf("chart2021") + 1
t_n1 = T("number", 4)
t_climb = T("finally") - 6
header("H21", "UK SINGLES CHART", "1 JANUARY 2021", a21, b21)
r_x1 = chart_row("Row21_X1", "", "", blank=True); r_x2 = chart_row("Row21_X2", "", "", blank=True)
r_lc21 = chart_row("Row21_LC", "LAST CHRISTMAS", "WHAM!", hot=True)
key_loc(r_x1, ((1, slot(0)), (t_climb, slot(0)), (t_n1, slot(1))), 'BEZIER')
key_loc(r_x2, ((1, slot(1)), (t_climb, slot(1)), (t_n1, slot(2))), 'BEZIER')
key_loc(r_lc21, ((1, slot(2)), (t_climb, slot(2)), (t_climb + 6, P(0.25, ZF - 0.25, SLOT_Z[2] + 0.05)),
                 (t_n1 - 2, P(0.25, ZF - 0.25, SLOT_Z[0] + 0.08)), (t_n1 + 4, slot(0))), 'BEZIER')
key_scale(r_lc21, ((t_n1 - 2, 1.0), (t_n1 + 3, 1.15), (t_n1 + 9, 1.0)))
for g_ in (r_x1, r_x2, r_lc21): show_range(g_, a21, b21)
arrow_up("Arrow21", P(0.98, ZF - 0.3, SLOT_Z[0] + 0.22), t_n1 + 2, b21)

# 2023: Christmas number one
a23, b23 = A("chart2023"), Bf("chart2023") + 1
header("H23", "CHRISTMAS NUMBER 1", "2023 \u2022 39 YEARS LATER", a23, b23)
r_lc23 = chart_row("Row23_LC", "LAST CHRISTMAS", "WHAM!", hot=True)
r_y1 = chart_row("Row23_X1", "", "", blank=True); r_y2 = chart_row("Row23_X2", "", "", blank=True)
key_loc(r_y1, ((1, slot(1)),)); key_loc(r_y2, ((1, slot(2)),)); key_loc(r_lc23, ((1, slot(0)),))
key_scale(r_lc23, ((a23 + 4, 0.01), (a23 + 12, 1.2), (a23 + 18, 1.0)))
for g_ in (r_lc23, r_y1, r_y2): show_range(g_, a23, b23)
for k in range(8):     # star burst behind the #1 row
    st_ = world_text(f"Burst23_{k}", "\u2605", 0.16, YEL_F, P(0.25 + 1.0 * math.cos(k * math.pi / 4), ZF + 0.05, SLOT_Z[0] + 0.45 * math.sin(k * math.pi / 4)), CHT, font_path=HEART_FONT, edge=0.006)
    key_scale(st_, ((a23 + 10 + k, 0.01), (a23 + 18 + k, 1.2), (a23 + 24 + k, 1.0)))
    show_range(st_, a23 + 10 + k, b23)

def confetti(name, f0, f1, count=650):
    cc = bpy.data.collections.get("Confetti_Pieces")
    if cc is None:
        cc = bpy.data.collections.new("Confetti_Pieces")
        cols = ((1, 0.3, 0.3), (0.3, 0.8, 1), (1, 0.85, 0.2), (0.4, 1, 0.5), (1, 0.5, 0.85), (1, 1, 1))
        for k, col in enumerate(cols):
            bpy.ops.mesh.primitive_plane_add(size=1, location=P(0, 0, -20)); pc = bpy.context.object
            pc.name = f"Confetti_Strip{k}"; pc.scale = (0.06, 0.025, 1); apply_scale(pc)
            pc.data.materials.append(flat(f"M_Confetti_{k}", col)); pc.visible_shadow = False; move_to(pc, CHT); cc.objects.link(pc)
            bpy.ops.mesh.primitive_circle_add(vertices=10, radius=0.022, fill_type='NGON', location=P(0, 0, -20)); pd = bpy.context.object
            pd.name = f"Confetti_Dot{k}"; pd.data.materials.append(flat(f"M_Confetti_{k}", col)); pd.visible_shadow = False; move_to(pd, CHT); cc.objects.link(pd)
    bpy.ops.mesh.primitive_plane_add(size=1, location=P(0, -0.6, 4.4)); e = bpy.context.object
    e.name = name; e.scale = (3.4, 2.0, 1); apply_scale(e); move_to(e, CHT)
    ps = e.modifiers.new("Confetti", 'PARTICLE_SYSTEM').particle_system; st = ps.settings
    st.count = count; st.frame_start, st.frame_end = f0, f0 + 75          # a steady shower, not one burst
    st.lifetime = 220; st.lifetime_random = 0.3; st.normal_factor = 0.0; st.factor_random = 0.25
    st.effector_weights.gravity = 0.05; st.brownian_factor = 0.7; st.drag_factor = 0.2
    st.use_rotations = True; st.rotation_mode = 'GLOB_X'; st.rotation_factor_random = 1.0; st.phase_factor_random = 2.0
    st.angular_velocity_mode = 'RAND'; st.angular_velocity_factor = 6
    st.render_type = 'COLLECTION'; st.instance_collection = cc; st.use_collection_pick_random = True
    st.particle_size = 1.0; st.size_random = 0.5
    e.show_instancer_for_render = False; e.show_instancer_for_viewport = False
    show_range(e, f0, f1)
confetti("Confetti21", t_n1, b21)
confetti("Confetti23", a23 + 4, b23)


# ===================================================================== CHRISTMAS-NIGHT MOOD for the living room
# scene["room_mood"] = 1 in the living-room shots: sun and sky dim, toon materials let the real lamp light through
sc["room_mood"] = 0.0
for fr, v in ((1, 0.0), (A("living") - 1, 0.0), (A("living"), 1.0), (Bf("comesdown"), 1.0), (Bf("comesdown") + 1, 0.0)):
    sc["room_mood"] = v; sc.keyframe_insert('["room_mood"]', frame=fr)
set_interp(sc, '["room_mood"]', 'CONSTANT')
def mood_driver(owner, path, expr, index=-1):
    fc = owner.driver_add(path, index) if index >= 0 else owner.driver_add(path)
    d = fc.driver; d.type = 'SCRIPTED'
    v = d.variables.new(); v.name = "m"; v.type = 'SINGLE_PROP'
    v.targets[0].id_type = 'SCENE'; v.targets[0].id = sc; v.targets[0].data_path = '["room_mood"]'
    d.expression = expr
sun = bpy.data.objects["Light"]
mood_driver(sun.data, "energy", f"{sun.data.energy:.3f} * (1 - 0.85 * m)")
bg = [n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'][0]
mood_driver(bg.inputs["Strength"], "default_value", f"{bg.inputs['Strength'].default_value:.3f} * (1 - 0.7 * m)")
# toon group: final colour *= mix(1, ambient + gain * light, mood)
tg = toon_group(); n_, l_ = tg.nodes, tg.links
s2r = [x for x in n_ if x.type == 'SHADERTORGB'][0]; em = [x for x in n_ if x.type == 'EMISSION'][0]
src = em.inputs[0].links[0].from_socket
mr = n_.new("ShaderNodeMapRange"); mr.data_type = 'FLOAT_VECTOR'; mr.clamp = True
mr.inputs[7].default_value = (0, 0, 0); mr.inputs[8].default_value = (4.5, 4.5, 4.5)     # from range
mr.inputs[9].default_value = (0.3, 0.27, 0.36); mr.inputs[10].default_value = (1.12, 1.1, 1.05)  # to range: night ambient -> lamp-lit
l_.new(s2r.outputs[0], mr.inputs[6])
mv = n_.new("ShaderNodeValue"); mv.name = "RoomMood"; mood_driver(mv.outputs[0], "default_value", "m")
mx_ = n_.new("ShaderNodeMix"); mx_.data_type = 'RGBA'; mx_.inputs[6].default_value = (1, 1, 1, 1)
l_.new(mv.outputs[0], mx_.inputs[0]); l_.new(mr.outputs[1], mx_.inputs[7])
mul2 = n_.new("ShaderNodeMix"); mul2.data_type = 'RGBA'; mul2.blend_type = 'MULTIPLY'; mul2.inputs[0].default_value = 1.0
l_.new(src, mul2.inputs[6]); l_.new(mx_.outputs[2], mul2.inputs[7]); l_.new(mul2.outputs[2], em.inputs[0])
# light sources in the room: fireplace, lamp, TV, tree lights, moonlight; plus soft fills so faces stay readable
O = Vector((500, 0, 0))
bpy.data.objects["Fireplace_Light"].data.energy = 220
bpy.data.objects["FloorLamp_Light"].data.energy = 160
bpy.data.objects["TV_Light"].data.energy = 90
def plight(name, loc, energy, col, kind='POINT', size=0.3, target=None):
    bpy.ops.object.light_add(type=kind, location=loc); o = bpy.context.object; o.name = name
    o.data.energy = energy; o.data.color = col; move_to(o, L)
    if kind == 'AREA': o.data.size = size
    else: o.data.shadow_soft_size = size
    if target: o.rotation_euler = look_at_rot(o.location, target)
    return o
for k, (dx, dy, dz, col) in enumerate(((-0.5, -0.6, 1.2, (1, 0.35, 0.3)), (0.5, -0.7, 1.8, (0.4, 1, 0.5)), (0.0, -0.8, 2.3, (1, 0.85, 0.3)), (-0.3, -0.5, 0.7, (0.4, 0.6, 1)))):
    plight(f"Tree_Glow{k}", P(TX + dx, TY + dy, dz), 45, col, size=0.2)
plight("Moon_Window", P(0.6, 4.6, 2.0), 260, (0.55, 0.65, 1.0), 'AREA', 1.6, P(0.2, 0, 0.6))
plight("Stair_Sconce", P(-4.8, -1.5, 2.6), 90, (1, 0.78, 0.5), size=0.15)
plight("Landing_Light", P(-4.3, 1.0, 3.6), 120, (1, 0.8, 0.55), size=0.3)
plight("Fill_Warm", P(1.5, -4.5, 2.6), 160, (1, 0.85, 0.7), 'AREA', 3.0, P(-1, 0, 1.2))
plight("Fill_Stairs", P(-1.0, -5.0, 2.8), 160, (1, 0.85, 0.7), 'AREA', 3.0, P(-4, -1.5, 1.6))
# visible glowing bits: sconce + lampshade glow
cyl("Stair_SconceBase", 0.07, 0.04, P(-4.88, -1.5, 2.55), GOLD, L, rot=(0, math.radians(90), 0), outline_t=0.005)
ball("Stair_SconceBulb", 0.08, P(-4.8, -1.5, 2.62), flat("M_BulbWarm", (1, 0.85, 0.55)), L, 0.006, shadow=False)
cyl("FloorLamp_Glow", 0.2, 0.02, P(-1.6, 0.1, 1.5), flat("M_BulbWarm", (1, 0.85, 0.55)), L, outline_t=0, shadow=False)
for k in range(24):     # string lights along the crown moulding
    ball("Room_StringBulb", 0.035, P(-4.6 + k * 0.42, 3.82, 3.18 - 0.06 * abs(math.sin(k * 1.3))), BULBS[k % 4], L, 0.004, shadow=False)

# ===================================================================== CAMERA (one camera, hard cuts)
cam.animation_data_clear()
cam_shot(cam, A("rec_in"), Bf("rec_in"), tuple(REC_P0), REC_TGT, tuple(REC_P0 + REC_D * REC_STEP * (Bf("rec_in") - 1)), REC_TGT)
cam_shot(cam, A("rec_out"), END, tuple(REC_P0 - REC_D * REC_STEP * (END - A("rec_out") + 1)), REC_TGT, tuple(REC_P0 - REC_D * REC_STEP), REC_TGT)
cam_shot(cam, A("house"), Bf("house"), (-1.5, 1.6, 1.9), (0.75, 7.2, 1.35), (-1.0, 3.2, 1.75), (0.8, 7.2, 1.35))
cam_shot(cam, A("living"), t_up - 1, (502.5, -3.15, 1.7), (499.4, -0.95, 0.75), (502.3, -3.0, 1.65), (499.4, -0.95, 0.75))
cam_shot(cam, t_up, Bf("living"), (498.4, -5.0, 1.8), (495.8, -2.6, 1.3), (497.9, -3.6, 2.9), (495.4, 0.8, 2.75))
cam_shot(cam, A("comesdown"), Bf("comesdown"), (495.8, -6.3, 1.55), (498.3, -1.8, 1.1), (495.9, -6.0, 1.55), (498.3, -1.8, 1.1))
cam_shot(cam, A("synth"), Bf("synth"), (604.6, -4.3, 1.85), (604.9, 0.6, 1.3), (604.8, -3.8, 1.8), (604.95, 0.6, 1.3))
t_g = t_george
cam_shot(cam, A("bandaid"), t_g - 1, (600.0, -4.7, 1.9), (600.0, 0.6, 1.35), (600.0, -4.1, 1.8), (600.0, 0.6, 1.35))
cam_shot(cam, t_g, Bf("bandaid"), (600.0, -2.1, 1.55), (600.0, -0.1, 1.55), (600.0, -1.9, 1.55), (600.0, -0.1, 1.55))
cam_shot(cam, A("chart2"), Bf("chart2"), (800.0, -4.5, 1.85), (800.0, 0.9, 1.85), (800.0, -4.2, 1.85), (800.0, 0.9, 1.85))
cam_shot(cam, A("donate"), Bf("donate"), (595.5, -3.6, 2.15), (594.5, 0.0, 1.15), (595.4, -3.3, 2.1), (594.5, 0.0, 1.15))
cam_shot(cam, A("memorial"), Bf("memorial"), (900.0, -3.4, 1.15), (900.0, 0.3, 0.95), (900.0, -2.7, 1.1), (900.0, 0.3, 0.9))
cam_shot(cam, A("chart2021"), Bf("chart2021"), (800.0, -4.6, 1.85), (800.0, 0.9, 1.85), (800.0, -4.2, 1.85), (800.0, 0.9, 1.85))
cam_shot(cam, A("tribute"), Bf("tribute"), (600.5, -3.6, 1.2), (599.7, -0.1, 1.45), (600.4, -3.2, 1.25), (599.7, -0.1, 1.5))
cam_shot(cam, A("chart2023"), Bf("chart2023"), (800.0, -4.6, 1.85), (800.0, 0.9, 1.85), (800.0, -4.2, 1.85), (800.0, 0.9, 1.85))

# ===================================================================== SKY moods per shot
for fr, preset in ((1, "cozy"), (A("house"), "sunset"), (A("living"), "cozy"), (A("synth"), "night"), (A("memorial"), "night"),
                   (A("chart2021"), "night"), (A("rec_out"), "cozy")):
    set_sky(preset, fr)
set_interp(sc.world.node_tree, "nodes")

# ===================================================================== HUD: year counter, labels (kept off faces), captions, watermark, follow card
year = bpy.data.objects["HUD_Year"]
year.animation_data_clear()
for fr, v in ((1, 2026), (REC_REWIND[0], 2026), (REC_REWIND[1], 1984), (A("memorial") - 1, 1984), (A("memorial") + 30, 2016),
              (A("chart2021") - 1, 2016), (A("chart2021") + 25, 2021), (A("chart2023") - 1, 2021), (A("chart2023") + 18, 2023),
              (A("rec_out") - 1, 2023), (A("rec_out") + 40, 2026), (END, 2026)):
    key_counter(year, v, fr)
set_interp(year, '["counter_value"]', 'BEZIER')
register_counter_handler()

LY, LS = 1150, 1232          # label rows sit just above the captions, below the faces
label("LBL_George", "GEORGE MICHAEL", T("george"), Bf("house") + 1, y=LY, size=96, hl=("MICHAEL",))
label("LBL_Andrew", "ANDREW RIDGELEY", T("andrew"), t_up, y=LY, size=92, hl=("RIDGELEY",))
label("LBL_LC", "LAST CHRISTMAS", T("last"), Bf("comesdown") + 1, y=LY, size=104, hl=("CHRISTMAS",), title=True)
label("LBL_Goal", "GOAL: CHRISTMAS #1", T("goes", 2), Bf("synth") + 1, y=LY, size=88, hl=("#1",))
label("LBL_BandAid", "BAND AID 1984", T("band"), t_george, y=LY, size=104, hl=("1984",))
label("LBL_BandAidSub", "\"DO THEY KNOW IT'S CHRISTMAS?\"", T("releases") + 6, t_george, y=LS, size=42)
label("LBL_GeorgeBA", "GEORGE!", t_george, Bf("bandaid") + 1, y=LY, size=120, hl=("GEORGE!",))
label("LBL_Donate", "ROYALTIES DONATED", T("royalties"), Bf("donate") + 1, y=LY, size=86, hl=("DONATED",))
label("LBL_36", "36 YEARS LATER", T("thirty-six"), t_climb, y=LY, size=100, hl=("36",))
label("LBL_Tribute", "\"A FITTING TRIBUTE\"", T("fitting") - 4, Bf("tribute") + 1, y=LY, size=84, hl=("TRIBUTE\"",), title=True)
label("LBL_TributeSub", "ANDREW RIDGELEY", T("fitting") + 4, Bf("tribute") + 1, y=LS, size=52)
label("LBL_End", "BEST CHRISTMAS SONG?", T("bad"), END - 75, y=560, size=86, hl=("SONG?",), title=True)

# album cover card pops up when the song reaches #1 (2021), over the anonymous rows
bpy.ops.mesh.primitive_plane_add(size=1)
card = bpy.context.object; card.name = "AlbumCover_Card"; card.data.materials.append(COVER); move_to(card, C("HUD_CAPTIONS"))
ui_place(card, 760, 1080); cam_, Dd, W, H = _cam_frame(); s_ = 300 / 1920 * H; card.scale = (s_, s_, 1)
card.rotation_euler = (0, 0, math.radians(-6))
bpy.ops.mesh.primitive_plane_add(size=1)
cb = bpy.context.object; cb.name = "AlbumCover_CardBorder"; cb.data.materials.append(flat("M_UI_White", (1, 1, 1)))
move_to(cb, C("HUD_CAPTIONS")); cb.parent = card; cb.location = (0, 0, -0.001); cb.scale = (1.06, 1.06, 1); cb.visible_shadow = False
_show_between(card, t_n1 + 10, b21)

for n, (a, b, txt, hl, si) in enumerate(caption_chunks()):
    size = min(92, int(980 / (0.78 * max(len(txt), 4))))
    t = make_text(f"CAP_{n:03d}", txt.upper(), 540, 1330, size, [h.strip('"').upper() for h in hl])
    _show_between(t, a, b, pop=(si != 17))          # the 2016 line appears quietly

# watermark: round channel avatar + "MUSIC IN LIFE", top-right, whole reel
AVATAR = r"F:\Working Folder\Nanay\renders\profile\profile_picture_1080.png"
def image_card(name, path, x_px, y_px, size_px):
    img = bpy.data.images.load(path, check_existing=True)
    m = bpy.data.materials.new(f"M_{name}"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = img
    em = nt.nodes.new("ShaderNodeEmission"); tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    uv = nt.nodes.new("ShaderNodeTexCoord"); sub = nt.nodes.new("ShaderNodeVectorMath"); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0.5, 0.5, 0)
    ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = 'LENGTH'; lt = nt.nodes.new("ShaderNodeMath"); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.5
    nt.links.new(uv.outputs["UV"], sub.inputs[0]); nt.links.new(sub.outputs[0], ln.inputs[0]); nt.links.new(ln.outputs["Value"], lt.inputs[0])
    nt.links.new(tx.outputs["Color"], em.inputs[0]); nt.links.new(lt.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    if hasattr(m, "surface_render_method"): m.surface_render_method = 'BLENDED'
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.name = name; o.data.materials.append(m)
    move_to(o, C("HUD_CAPTIONS")); ui_place(o, x_px, y_px); cam_, Dd, W, H = _cam_frame(); s_ = size_px / 1920 * H; o.scale = (s_, s_, 1)
    o.visible_shadow = False
    return o
wm_icon = image_card("WM_Avatar", AVATAR, 1000, 178, 110)
bpy.ops.mesh.primitive_circle_add(vertices=48, radius=0.5, fill_type='NGON'); ring = bpy.context.object
ring.name = "WM_AvatarRing"; ring.data.materials.append(flat("M_UI_White", (1, 1, 1))); move_to(ring, C("HUD_CAPTIONS"))
ring.parent = wm_icon; ring.location = (0, 0, -0.0005); ring.scale = (1.1, 1.1, 1)
wm_text = make_text("WM_Text", "MUSIC IN LIFE", 760, 180, 54, ("LIFE",))

# "FOLLOW FOR MORE" card over the last seconds (the loop restarts right after)
f_follow = END - 72
bpy.ops.mesh.primitive_plane_add(size=1); pill = bpy.context.object
pill.name = "Follow_Pill"; pill.data.materials.append(flat("M_FollowRed", (0.92, 0.15, 0.25))); move_to(pill, C("HUD_CAPTIONS"))
ui_place(pill, 540, 900, -0.0008); cam_, Dd, W, H = _cam_frame(); pill.scale = (680 / 1080 * W, 150 / 1920 * H, 1)
apply_scale(pill)
bv = pill.modifiers.new("Round", 'BEVEL'); bv.affect = 'VERTICES'; bv.width = 0.49 * 150 / 1920 * H; bv.segments = 10
follow = make_text("Follow_Text", "FOLLOW FOR MORE", 540, 900, 78, ("MORE",))
wm2 = image_card("Follow_Avatar", AVATAR, 540, 720, 200)
for o in (pill, follow, wm2): _show_between(o, f_follow, END + 1)

# ===================================================================== AUDIO in the timeline
se = sc.sequence_editor_create()
strips = se.strips if hasattr(se, "strips") else se.sequences
strips.new_sound("Voiceover", r"F:\Working Folder\Nanay\audio\02_voiceover.mp3", 1, 1)
sc.render.ffmpeg.audio_codec = 'AAC'
sc.frame_set(1)
