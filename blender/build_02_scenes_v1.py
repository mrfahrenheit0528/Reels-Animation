# Reel 02 "Last Christmas": scenes, characters, camera and HUD.
# Exec'd by build_02.py after the shared helpers, materials and sets (village, living room, studio, record desk).

# ----------------------------------------------------------- shot boundaries (cut in the pause between phrases)
def mid(i): return f((SEGMENTS[i][1] + SEGMENTS[i + 1][0]) / 2)
CUTS = [1] + [mid(i) for i in (1, 3, 5, 6, 9, 14, 15, 16, 17, 22, 23, 25)] + [END + 1]
SHOT = {n: (CUTS[k], CUTS[k + 1] - 1) for k, n in enumerate(
    ("rec_in", "house", "living", "comesdown", "synth", "bandaid", "chart2", "donate", "memorial", "chart2021", "tribute", "chart2023", "rec_out"))}
def A(n): return SHOT[n][0]
def Bf(n): return SHOT[n][1]

# ----------------------------------------------------------- extra helpers
def world_text(name, body, size, mat, loc, c, rot=(math.radians(90), 0, 0), font_path=FONT_CAPTION, edge=0.012, align='CENTER', parent=None):
    """Flat text standing in the scene, with a black outline copy behind it."""
    out = []
    layers = [(name, mat, 0.0, 0.0)] + ([(name + "_Ol", flat("M_UI_Black", (0, 0, 0)), edge, 0.004)] if edge > 0 else [])
    for nm, m, off, dy in layers:
        if True:
            cu = bpy.data.curves.new(nm, 'FONT'); cu.body = body; cu.size = size; cu.font = font(font_path)
            cu.align_x = align; cu.align_y = 'CENTER'; cu.offset = off; cu.extrude = 0.002
            o = bpy.data.objects.new(nm, cu); c.objects.link(o); o.data.materials.append(m); o.visible_shadow = False
            o.rotation_euler = rot; o.location = (loc[0], loc[1] + dy, loc[2])
            if parent: o.parent = parent; o.location = (loc[0], loc[1] + dy, loc[2])
            out.append(o)
    return out[0]

def group(name, c, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); c.objects.link(e); e.location = loc; return e

def walk(root, f0, f1, period=8, amp=28):
    """Simple leg swing between f0 and f1."""
    for side, sgn in (("L", 1), ("R", -1)):
        piv = bpy.data.objects[f"{root.name}_Leg_{side}"]
        fr, i = f0, 0
        while fr <= f1:
            piv.rotation_euler = (math.radians(amp * sgn * (1 if i % 2 == 0 else -1)), 0, 0); piv.keyframe_insert("rotation_euler", frame=fr)
            fr += period; i += 1
        piv.rotation_euler = (0, 0, 0); piv.keyframe_insert("rotation_euler", frame=f1 + 1)

def park(root, f_in, f_out, far=(0, 0, -200)):
    """Keep a character in place only for [f_in, f_out); parked far below the floor otherwise."""
    home = root.location.copy()
    for fr, loc in ((1, far), (f_in - 1, far), (f_in, home), (f_out, far)):
        if fr < 1: continue
        root.location = loc; root.keyframe_insert("location", frame=fr)
    set_interp(root, "location", 'CONSTANT'); root.location = home

def key_loc(o, pairs, interp='LINEAR'):
    for fr, loc in pairs:
        o.location = loc; o.keyframe_insert("location", frame=fr)
    set_interp(o, "location", interp)

def key_rotz(o, pairs, interp='CONSTANT'):
    for fr, deg in pairs:
        o.rotation_euler[2] = math.radians(deg); o.keyframe_insert("rotation_euler", index=2, frame=fr)
    set_interp(o, "rotation_euler", interp)

GEORGE_HAIR = (0.72, 0.52, 0.28); GEORGE_SKIN = (0.95, 0.74, 0.58)
def make_george(name, loc, shirt=(0.95, 0.95, 0.92), pants=(0.25, 0.3, 0.5)):
    g = make_character(name, loc=loc, skin=GEORGE_SKIN, hair="side_part", hair_color=GEORGE_HAIR, shirt=shirt, pants=pants,
                       shoes=(0.12, 0.1, 0.1), height=1.0)
    hd = bpy.data.objects[f"{name}_Head"]; hm = bpy.data.materials[f"M_{name}_Hair"]
    v = bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1); vol = bpy.context.object
    vol.name = f"{name}_HairVolume"; vol.scale = (0.27, 0.22, 0.12); ink(vol, hm, 0.02); vol.parent = hd; vol.location = (0, 0.02, 0.16); move_to(vol, CH)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.018); er = bpy.context.object
    er.name = f"{name}_Earring"; er.data.materials.append(GOLD); er.parent = hd; er.location = (0.235, 0.0, -0.06); move_to(er, CH)
    return g

def make_andrew(name, loc):
    a_ = make_character(name, loc=loc, skin=(0.97, 0.78, 0.63), hair="short", hair_color=(0.12, 0.08, 0.06),
                        shirt=(0.32, 0.47, 0.72), pants=(0.15, 0.15, 0.2), shoes=(0.9, 0.9, 0.9), height=1.02)
    hd = bpy.data.objects[f"{name}_Head"]; hm = bpy.data.materials[f"M_{name}_Hair"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1); q = bpy.context.object
    q.name = f"{name}_Quiff"; q.scale = (0.2, 0.14, 0.1); ink(q, hm, 0.02); q.parent = hd; q.location = (0.02, -0.08, 0.2); move_to(q, CH)
    return a_

CH = C("CHARACTERS"); PR = C("PROPS")
RED_SLEEVE = toon("M_LC_Sleeve", (0.82, 0.12, 0.14), 0.7)
NAVY = toon("M_Navy", (0.12, 0.15, 0.32), 0.75)
WHITE_F = flat("M_UI_White", (1, 1, 1)); YEL_F = flat("M_UI_Yellow", (1.0, 0.78, 0.1)); RED_F = flat("M_LC_RedFlat", (0.95, 0.2, 0.2))
HEART_FONT = r"C:\Windows\Fonts\seguisym.ttf"

# RECORD DESK: the sleeve shows the real cover (REC_COVER_PATH, set in build_02.py)

# ===================================================================== EXTERIOR: George visits his parents (village set)
mum = make_character("Mum", loc=(-0.15, 7.55, 0), hair="bun", shirt=(0.55, 0.3, 0.6), pants=(0.3, 0.25, 0.35),
                     shoes=(0.3, 0.1, 0.15), hair_color=(0.4, 0.3, 0.2), height=0.95)
mum.rotation_euler[2] = math.radians(-25)
g_ext = make_george("George_Ext", (0.9, 6.4, 0), shirt=(0.15, 0.15, 0.18))
gift = box("George_Ext_Gift", (0.26, 0.2, 0.2), (0, 0, 0), toon("M_Gift", (0.2, 0.6, 0.35)), CH, 0.008)
gift.parent = bpy.data.objects["George_Ext_Hand_L"]; gift.location = (0, -0.06, 0.08)
box("George_Ext_GiftRibbon", (0.27, 0.05, 0.21), (0, 0, 0), RED_F, CH, 0).parent = gift
arm_pose(g_ext, "L", A("house"), 20, fwd_deg=-50)
key_rotz(g_ext, ((A("house"), 160), (A("house") + 40, 160), (A("house") + 41, 20)))
key_loc(g_ext, ((A("house"), (0.9, 4.6, 0)), (A("house") + 40, (0.75, 6.4, 0))))
walk(g_ext, A("house"), A("house") + 40)
for fr, up in ((A("house") + 42, 10), (A("house") + 48, 150), (A("house") + 56, 120), (A("house") + 64, 150), (A("house") + 72, 125)):
    arm_pose(g_ext, "R", fr, up)        # wave
set_expression(g_ext, "happy", A("house")); set_expression(mum, "happy", A("house"))

# ===================================================================== LIVING ROOM: Andrew + TV, George up the stairs
O = Vector((500, 0, 0))
SOFA = toon("M_Sofa", (0.45, 0.25, 0.55), 0.65)
SX, SY = -0.6, -0.9
sofa = group("Sofa", L, P(SX, SY, 0)); sofa.rotation_euler[2] = math.radians(50)
for nm, size, off in (("Sofa_Seat", (1.6, 0.8, 0.35), (0, 0, 0.3)), ("Sofa_Back", (1.6, 0.25, 0.55), (0, 0.32, 0.65)),
                      ("Sofa_ArmL", (0.2, 0.8, 0.35), (0.8, 0, 0.55)), ("Sofa_ArmR", (0.2, 0.8, 0.35), (-0.8, 0, 0.55))):
    b_ = box(nm, size, (0, 0, 0), SOFA, L, 0.015, bevel=0.06); b_.parent = sofa; b_.location = off
TVX, TVY = 1.6, -2.4
tv = group("TV", L, P(TVX, TVY, 0)); tv.rotation_euler[2] = math.radians(50 + 180)
for nm, size, off, mat in (("TV_Stand", (0.9, 0.5, 0.5), (0, 0, 0.25), WOOD), ("TV_Body", (0.75, 0.55, 0.6), (0, 0, 0.8), toon("M_TVBody", (0.3, 0.28, 0.27)))):
    b_ = box(nm, size, (0, 0, 0), mat, L, 0.015, bevel=0.04); b_.parent = tv; b_.location = off
scr = box("TV_Screen", (0.55, 0.02, 0.42), (0, 0, 0), flat("M_TVGlow", (0.55, 0.85, 1.0)), L, 0); scr.parent = tv; scr.location = (0, -0.28, 0.82)
bpy.ops.object.light_add(type='POINT', location=P(TVX - 0.5, TVY + 0.6, 0.9)); tvl = bpy.context.object
tvl.name = "TV_Light"; tvl.data.energy = 40; tvl.data.color = (0.6, 0.8, 1.0); move_to(tvl, L)
andrew = make_andrew("Andrew_Home", P(SX, SY - 0.1, -0.3))
andrew.rotation_euler[2] = math.radians(50 + 180 + 180)
for side in ("L", "R"):
    bpy.data.objects[f"Andrew_Home_Leg_{side}"].rotation_euler = (math.radians(80), 0, 0)
set_expression(andrew, "neutral", 1)
# George climbs the stairs during "George goes up to his childhood bedroom"
g_home = make_george("George_Home", P(-4.2, -4.0, 0))
g_up0, g_up1 = f(SEGMENTS[5][0]) - 4, f(SEGMENTS[5][1]) + 6
key_rotz(g_home, ((1, 180), (Bf("living"), 180), (A("comesdown"), -12)))
key_loc(g_home, ((1, P(-4.2, -4.0, 0)), (g_up0, P(-4.2, -3.6, 0)), (g_up1, P(-4.2, -0.35, 1.98)),
                 (Bf("living"), P(-4.2, -0.35, 1.98)), (A("comesdown"), P(-3.3, -3.5, 0))))
for fc in all_fcurves(g_home):
    for kp in fc.keyframe_points:
        if int(kp.co.x) == Bf("living"): kp.interpolation = 'CONSTANT'
walk(g_home, g_up0, g_up1, period=6)
# "...and comes back down with Last Christmas": cassette held up, Andrew turns
cas = group("Cassette", CH)
box("Cassette_Body", (0.2, 0.03, 0.13), (0, 0, 0), toon("M_Cassette", (0.95, 0.95, 0.92)), CH, 0.006).parent = cas
box("Cassette_Label", (0.16, 0.032, 0.06), (0, 0, 0.02), RED_F, CH, 0).parent = cas
cas.parent = bpy.data.objects["George_Home_Hand_R"]; cas.location = (0, -0.08, 0.06)
arm_pose(g_home, "R", Bf("living"), 0); arm_pose(g_home, "R", A("comesdown"), 150, fwd_deg=-20)
show_range(cas, A("comesdown"), Bf("comesdown") + 1)
set_expression(g_home, "happy", A("comesdown"))
key_rotz(andrew, ((1, 50 + 360), (A("comesdown") + 8, 50 + 360), (A("comesdown") + 9, -40 + 360)))
set_expression(andrew, "shocked", A("comesdown") + 9); set_expression(andrew, "happy", A("comesdown") + 30)
for k in range(4):   # notes from the cassette
    n = ball("LR_Note", 0.06, P(-3.0, -3.7, 1.9), YEL_F, L, 0.008, shadow=False)
    st_ = box("LR_NoteStem", (0.014, 0.014, 0.14), (0.05, 0, 0.07), YEL_F, L, 0, shadow=False); st_.parent = n; st_.location = (0.05, 0, 0.07)
    f0 = A("comesdown") + 12 + k * 10
    key_loc(n, ((f0, P(-3.1 + k * 0.1, -3.7, 1.8)), (f0 + 35, P(-2.6 + k * 0.25, -3.6, 2.6))))
    show_range(n, f0, Bf("comesdown") + 1)

# ===================================================================== STUDIO: synth, Band Aid, donation, memorial
O = Vector((600, 0, 0))
# synth for George (right side of the studio)
KX, KY = 5.2, 0.1
syn = group("Synth", S, P(KX, KY, 0))
for nm, size, off, mat in (("Synth_Body", (1.25, 0.42, 0.1), (0, 0, 0.95), toon("M_SynthBody", (0.2, 0.2, 0.24))),
                           ("Synth_Keys", (1.1, 0.2, 0.03), (0, -0.09, 1.01), toon_tex("M_SynthKeys", "stripes", (0.97, 0.97, 0.95), (0.08, 0.08, 0.1), scale=55, plane="XY", width=0.86)),
                           ("Synth_Panel", (1.1, 0.14, 0.02), (0, 0.12, 1.01), toon("M_SynthPanel", (0.35, 0.35, 0.4)))):
    b_ = box(nm, size, (0, 0, 0), mat, S, 0.008); b_.parent = syn; b_.location = off
for sx in (-1, 1):
    b_ = box("Synth_Leg", (0.04, 0.04, 1.0), (0, 0, 0), CHROME, S, 0.005); b_.parent = syn; b_.location = (0.4 * sx, 0, 0.47)
    b_.rotation_euler = (0, math.radians(20), 0)
    b2 = box("Synth_Leg", (0.04, 0.04, 1.0), (0, 0, 0), CHROME, S, 0.005); b2.parent = syn; b2.location = (0.4 * sx, 0, 0.47)
    b2.rotation_euler = (0, math.radians(-20), 0)
for k in range(5):
    cyl("Synth_Knob", 0.02, 0.02, P(KX - 0.4 + k * 0.12, KY + 0.12, 1.03), RED_F if k == 2 else CHROME, S, outline_t=0.003)
g_syn = make_george("George_Synth", P(KX, KY + 0.62, 0), shirt=(0.95, 0.95, 0.92))
for fr in range(A("synth"), Bf("synth") + 1, 5):
    up = 4 if (fr // 5) % 2 else 0
    arm_pose(g_syn, "L", fr, up, fwd_deg=-62); arm_pose(g_syn, "R", fr, 4 - up, fwd_deg=-62)
set_expression(g_syn, "happy", A("synth")); park(g_syn, A("synth"), Bf("synth") + 1)
bpy.ops.object.light_add(type='SPOT', location=P(KX, -1.6, 3.9)); ks = bpy.context.object
ks.name = "Spot_Synth"; ks.data.energy = 900; ks.data.spot_size = math.radians(40); ks.data.color = (1, 0.92, 0.8)
ks.rotation_euler = look_at_rot(ks.location, P(KX, KY + 0.4, 1.0)); move_to(ks, S)

# Band Aid group on the riser; George front row centre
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
g_ba = make_george("George_BA", P(0.0, -0.1, 0.25), shirt=(0.15, 0.15, 0.18)); BA.append(g_ba)
ba_mics = []
for i, x in enumerate((-0.75, 0.0, 0.75)):
    mic_stand(f"BAMic_{i}", x, -0.6, 1.3, z0=0.25)
    ba_mics += [o for o in bpy.data.objects if o.name.startswith(f"BAMic_{i}_")]
for ch_ in BA:
    park(ch_, A("bandaid"), Bf("bandaid") + 1)
    talk(ch_, A("bandaid") + random.randint(0, 6), Bf("bandaid"), "happy", "shocked", 7)
for o in ba_mics:
    for fr, hide in ((A("bandaid") - 1, True), (A("bandaid"), False), (Bf("bandaid") + 1, True)):
        o.hide_render = hide; o.keyframe_insert("hide_render", frame=fr)
    set_interp(o, "hide_render")
t_george = f(SEGMENTS[14][0])
bpy.ops.object.light_add(type='SPOT', location=P(0, -1.8, 3.95)); gs = bpy.context.object
gs.name = "Spot_GeorgeBA"; gs.data.spot_size = math.radians(22); gs.data.spot_blend = 0.25; gs.data.color = (1, 0.92, 0.75)
gs.rotation_euler = look_at_rot(gs.location, P(0, -0.1, 1.2)); move_to(gs, S)
key_light(gs, ((1, 0), (t_george - 1, 0), (t_george, 2500), (Bf("bandaid"), 2500), (Bf("bandaid") + 1, 0)))
bpy.ops.object.light_add(type='AREA', location=P(0, -2.5, 3.6)); wash = bpy.context.object
wash.name = "Wash_BandAid"; wash.data.size = 5; wash.data.color = (1, 0.85, 0.7); wash.rotation_euler = look_at_rot(wash.location, P(0, 0.4, 1.0)); move_to(wash, S)
key_light(wash, ((1, 0), (A("bandaid") - 1, 0), (A("bandaid"), 900), (t_george - 1, 900), (t_george, 250), (Bf("bandaid"), 250), (Bf("bandaid") + 1, 0)))
set_expression(g_ba, "happy", t_george)

# donation box (left side of the studio)
DX, DY = -5.5, 0.0
box("Donate_Table", (1.1, 0.6, 0.06), P(DX, DY - 0.3, 0.8), WOOD, S, 0.012)
for sx in (-0.45, 0.45):
    box("Donate_TableLeg", (0.06, 0.06, 0.8), P(DX + sx, DY - 0.3, 0.4), WOOD, S, 0.008)
box("Donate_Box", (0.6, 0.4, 0.45), P(DX, DY - 0.3, 1.06), toon("M_DonateBox", (0.95, 0.85, 0.3)), S, 0.012)
box("Donate_Slot", (0.3, 0.08, 0.01), P(DX, DY - 0.3, 1.29), COAL, S, 0)
world_text("Donate_Label", "FAMINE RELIEF", 0.07, toon("M_DonateText", (0.6, 0.1, 0.1), 0.8), P(DX, DY - 0.505, 1.1), S, edge=0.0)
world_text("Donate_Heart", "\u2665", 0.16, RED_F, P(DX, DY - 0.505, 1.2), S, font_path=HEART_FONT, edge=0.006)
g_don = make_george("George_Donate", P(DX + 0.05, DY + 0.35, 0), shirt=(0.9, 0.9, 0.88))
arm_pose(g_don, "R", A("donate"), 0)
t_gives = T("gives")
arm_pose(g_don, "R", t_gives, 60, fwd_deg=-55); arm_pose(g_don, "R", t_gives + 25, 60, fwd_deg=-55); arm_pose(g_don, "R", t_gives + 35, 10)
set_expression(g_don, "happy", A("donate")); park(g_don, A("donate"), Bf("donate") + 1)
dh = world_text("Donate_Drop", "\u2665", 0.14, RED_F, P(DX - 0.2, DY - 0.32, 1.6), S, rot=(math.radians(90), 0, 0), font_path=HEART_FONT, edge=0.006)
dh_ol = bpy.data.objects["Donate_Drop_Ol"]; dh_ol.parent = dh; dh_ol.location = (0, 0, -0.004); dh_ol.rotation_euler = (0, 0, 0)
key_loc(dh, ((t_gives + 6, P(DX - 0.25, DY - 0.32, 1.55)), (t_gives + 22, P(DX, DY - 0.32, 1.32))), 'BEZIER')
show_range(dh, t_gives + 6, t_gives + 23)
for k in range(6):   # sparkles out of the box
    sp_ = ball("Donate_Spark", 0.03, P(DX, DY - 0.3, 1.3), GOLD, S, 0, shadow=False)
    a_ = k * math.pi / 3
    key_loc(sp_, ((t_gives + 23, P(DX, DY - 0.3, 1.32)), (t_gives + 40, P(DX + 0.35 * math.cos(a_), DY - 0.45, 1.5 + 0.25 * math.sin(a_)))))
    show_range(sp_, t_gives + 23, t_gives + 44)

# memorial: one empty mic stand in a spotlight with gentle snow; later Andrew beside it
mic_stand("MemMic", 0.0, -0.1, 1.3, vintage=True, z0=0.25)
mem = [o for o in bpy.data.objects if o.name.startswith("MemMic_")]
for o in mem:
    for fr, hide in ((A("memorial") - 1, True), (A("memorial"), False), (Bf("tribute") + 1, True)):
        o.hide_render = hide; o.keyframe_insert("hide_render", frame=fr)
    set_interp(o, "hide_render")
bpy.ops.object.light_add(type='SPOT', location=P(0, -0.6, 3.95)); ms = bpy.context.object
ms.name = "Spot_Memorial"; ms.data.spot_size = math.radians(30); ms.data.spot_blend = 0.5; ms.data.color = (1, 0.88, 0.65)
ms.rotation_euler = look_at_rot(ms.location, P(0, -0.1, 0.5)); move_to(ms, S)
key_light(ms, ((1, 0), (A("memorial") - 1, 0), (A("memorial"), 1500), (Bf("tribute"), 1500), (Bf("tribute") + 1, 0)))
mem_snow = snow_emitter("Memorial_Snow", P(0, -0.4, 3.9), (4.5, 3.5), 1600, S)
show_range(mem_snow, A("memorial"), Bf("tribute") + 1)
andrew_t = make_andrew("Andrew_Tribute", P(-0.75, 0.05, 0.25))
andrew_t.rotation_euler[2] = math.radians(40)
park(andrew_t, A("tribute"), Bf("tribute") + 1)
set_expression(andrew_t, "sad", A("tribute")); set_expression(andrew_t, "happy", A("tribute") + 45)

# ===================================================================== CHART BOARD (x=800)
O = Vector((800, 0, 0)); CHT = C("SET_Chart")
box("Chart_Wall", (8, 0.2, 6), P(0, 1.2, 3), toon_tex("M_ChartWall", "stripes", (0.2, 0.16, 0.38), (0.17, 0.13, 0.33), scale=7, plane="XZ", width=0.6), CHT, 0, shadow=False)
box("Chart_Floor", (8, 6, 0.1), P(0, 0, -0.05), STAGE, CHT, 0, shadow=False)
box("Chart_Frame", (2.4, 0.12, 3.0), P(0, 0.95, 1.75), GOLD, CHT, 0.02, shadow=False)
box("Chart_Board", (2.2, 0.1, 2.8), P(0, 0.9, 1.75), NAVY, CHT, 0, shadow=False)
for k in range(9):
    ball("Chart_Bulb", 0.04, P(-1.1 + k * 0.275, 0.86, 3.32), BULBS[k % 4], CHT, 0.005, shadow=False)
bpy.ops.object.light_add(type='AREA', location=P(0, -2.5, 3.0)); cl_ = bpy.context.object
cl_.name = "Chart_Light"; cl_.data.size = 4; cl_.data.energy = 600; cl_.rotation_euler = look_at_rot(cl_.location, P(0, 0.9, 1.7)); move_to(cl_, CHT)
ZF = 0.83   # text plane just in front of the board

def chart_state(name, f_in, f_out, rows, title, sub=None):
    g_ = group(name, CHT)
    world_text(name + "_Title", title, 0.24, YEL_F, P(0, ZF, 2.9), CHT, parent=g_)
    if sub: world_text(name + "_Sub", sub, 0.13, WHITE_F, P(0, ZF, 2.62), CHT, parent=g_, edge=0.01)
    for (z, rank, song, artist, hot) in rows:
        world_text(name + f"_Rank{rank}", rank, 0.55 if hot else 0.4, YEL_F if hot else WHITE_F, P(-0.8, ZF, z), CHT, parent=g_, edge=0.018)
        world_text(name + f"_Song{rank}", song, 0.12 if "\n" in song else 0.16, WHITE_F if not hot else YEL_F, P(0.28, ZF, z + 0.1), CHT, parent=g_, edge=0.012)
        world_text(name + f"_Artist{rank}", artist, 0.13, WHITE_F, P(0.28, ZF, z - 0.2), CHT, parent=g_, edge=0.01)
    show_range(g_, f_in, f_out)
    return g_
chart_state("Chart84", A("chart2"), Bf("chart2") + 1,
            [(2.2, "1", "DO THEY KNOW IT'S\nCHRISTMAS?", "BAND AID", False), (1.2, "2", "LAST CHRISTMAS", "WHAM!", True)],
            "UK CHART", "CHRISTMAS 1984")
t_n1 = T("number", 4)                        # "...finally hit NUMBER one" (2021)
chart_state("Chart21a", A("chart2021"), t_n1, [(2.05, "3", "LAST CHRISTMAS", "WHAM!", True)], "UK CHART", "1 JANUARY 2021")
chart_state("Chart21b", t_n1, Bf("chart2021") + 1, [(2.05, "1", "LAST CHRISTMAS", "WHAM!", True)], "UK CHART", "1 JANUARY 2021")
chart_state("Chart23", A("chart2023"), Bf("chart2023") + 1, [(2.05, "1", "LAST CHRISTMAS", "WHAM!", True)], "CHRISTMAS No.1", "2023")

def confetti(name, f0, f1):
    pieces = []
    for k, col in enumerate(((1, 0.3, 0.3), (0.3, 0.8, 1), (1, 0.85, 0.2), (0.4, 1, 0.5), (1, 0.5, 0.85))):
        bpy.ops.mesh.primitive_plane_add(size=0.05, location=P(0, 0, -20)); pc = bpy.context.object
        pc.name = f"Confetti_{k}"; pc.data.materials.append(flat(f"M_Confetti_{k}", col)); pc.visible_shadow = False; move_to(pc, CHT); pieces.append(pc)
    cc = bpy.data.collections.get("Confetti_Pieces") or bpy.data.collections.new("Confetti_Pieces")
    for pc in pieces:
        if pc.name not in cc.objects: cc.objects.link(pc)
    bpy.ops.mesh.primitive_plane_add(size=1, location=P(0, -0.4, 3.6)); e = bpy.context.object
    e.name = name; e.scale = (3, 1.5, 1); apply_scale(e); move_to(e, CHT)
    ps = e.modifiers.new("Confetti", 'PARTICLE_SYSTEM').particle_system; st = ps.settings
    st.count = 500; st.frame_start, st.frame_end = f0, f0 + 20; st.lifetime = 200; st.normal_factor = -0.5
    st.effector_weights.gravity = 0.12; st.brownian_factor = 0.4; st.use_rotations = True; st.rotation_mode = 'NOR'; st.phase_factor_random = 2.0
    st.angular_velocity_mode = 'RAND'; st.angular_velocity_factor = 4
    st.render_type = 'COLLECTION'; st.instance_collection = cc; st.particle_size = 1.0; st.size_random = 0.4
    e.show_instancer_for_render = False; e.show_instancer_for_viewport = False
    show_range(e, f0, f1)
confetti("Confetti21", t_n1, Bf("chart2021") + 1)
confetti("Confetti23", A("chart2023"), Bf("chart2023") + 1)

# ===================================================================== CAMERA (one camera, hard cuts)
cam.animation_data_clear()
REC_STEP_L = REC_STEP
cam_shot(cam, A("rec_in"), Bf("rec_in"), tuple(REC_P0), REC_TGT, tuple(REC_P0 + REC_D * REC_STEP * (Bf("rec_in") - 1)), REC_TGT)
cam_shot(cam, A("rec_out"), END, tuple(REC_P0 - REC_D * REC_STEP * (END - A("rec_out") + 1)), REC_TGT, tuple(REC_P0 - REC_D * REC_STEP), REC_TGT)
cam_shot(cam, A("house"), Bf("house"), (-1.5, 1.6, 1.9), (0.75, 7.2, 1.35), (-1.0, 3.2, 1.75), (0.8, 7.2, 1.35))
t_up = mid(4)      # first half: Andrew watching TV (over the TV); second half: George on the stairs
cam_shot(cam, A("living"), t_up - 1, (502.5, -3.15, 1.7), (499.4, -0.95, 0.75), (502.3, -3.0, 1.65), (499.4, -0.95, 0.75))
cam_shot(cam, t_up, Bf("living"), (498.7, -4.9, 1.7), (495.8, -2.2, 1.25), (498.6, -4.6, 1.9), (495.8, -0.9, 2.1))
cam_shot(cam, A("comesdown"), Bf("comesdown"), (495.6, -6.1, 1.55), (498.3, -1.8, 1.1), (495.7, -5.8, 1.55), (498.3, -1.8, 1.1))
cam_shot(cam, A("synth"), Bf("synth"), (604.3, -2.6, 1.65), (605.2, 0.5, 1.25), (604.6, -2.1, 1.6), (605.2, 0.5, 1.3))
t_g = t_george
cam_shot(cam, A("bandaid"), t_g - 1, (600.0, -4.7, 1.9), (600.0, 0.4, 1.25), (600.0, -4.1, 1.8), (600.0, 0.4, 1.25))
cam_shot(cam, t_g, Bf("bandaid"), (600.0, -2.0, 1.55), (600.0, -0.1, 1.5), (600.0, -1.8, 1.55), (600.0, -0.1, 1.5))
cam_shot(cam, A("chart2"), Bf("chart2"), (800.0, -4.2, 1.75), (800.0, 0.9, 1.75), (800.0, -3.9, 1.75), (800.0, 0.9, 1.75))
cam_shot(cam, A("donate"), Bf("donate"), (595.5, -3.6, 2.15), (594.5, 0.0, 1.15), (595.4, -3.3, 2.1), (594.5, 0.0, 1.15))
cam_shot(cam, A("memorial"), Bf("memorial"), (600.0, -4.2, 1.25), (600.0, -0.1, 1.35), (600.0, -3.6, 1.3), (600.0, -0.1, 1.35))
cam_shot(cam, A("chart2021"), Bf("chart2021"), (800.0, -4.4, 1.7), (800.0, 0.9, 1.75), (800.0, -3.8, 1.75), (800.0, 0.9, 1.75))
cam_shot(cam, A("tribute"), Bf("tribute"), (600.5, -3.6, 1.2), (599.7, -0.1, 1.45), (600.4, -3.2, 1.25), (599.7, -0.1, 1.5))
cam_shot(cam, A("chart2023"), Bf("chart2023"), (800.0, -4.4, 1.7), (800.0, 0.9, 1.75), (800.0, -3.8, 1.75), (800.0, 0.9, 1.75))

# ===================================================================== SKY moods per shot
for fr, preset in ((1, "cozy"), (A("house"), "sunset"), (A("living"), "cozy"), (A("synth"), "night"), (A("chart2"), "night"),
                   (A("rec_out"), "cozy")):
    set_sky(preset, fr)
set_interp(sc.world.node_tree, "nodes")

# ===================================================================== HUD: year counter + labels + captions
year = bpy.data.objects["HUD_Year"]
year.animation_data_clear()
for fr, v in ((1, 2026), (REC_REWIND[0], 2026), (REC_REWIND[1], 1984), (A("memorial") - 1, 1984), (A("memorial") + 30, 2016),
              (A("chart2021") - 1, 2016), (A("chart2021") + 25, 2021), (A("chart2023") - 1, 2021), (A("chart2023") + 18, 2023),
              (A("rec_out") - 1, 2023), (A("rec_out") + 40, 2026), (END, 2026)):
    key_counter(year, v, fr)
set_interp(year, '["counter_value"]', 'BEZIER')
register_counter_handler()

label("LBL_George", "GEORGE MICHAEL", T("george"), Bf("house") + 1, y=560, size=96, hl=("MICHAEL",))
label("LBL_GeorgeSub", "OF WHAM!", T("george") + 4, Bf("house") + 1, y=650, size=56)
label("LBL_Andrew", "ANDREW RIDGELEY", T("andrew"), Bf("living") + 1, y=560, size=92, hl=("RIDGELEY",))
label("LBL_LC", "LAST CHRISTMAS", T("last"), Bf("comesdown") + 1, y=560, size=110, hl=("CHRISTMAS",), title=True)
label("LBL_Goal", "GOAL: CHRISTMAS #1", T("goes", 2), Bf("synth") + 1, y=560, size=88, hl=("#1",))
label("LBL_BandAid", "BAND AID 1984", T("band"), t_george, y=560, size=104, hl=("1984",))
label("LBL_BandAidSub", "\"DO THEY KNOW IT'S CHRISTMAS?\"", T("releases") + 6, t_george, y=650, size=42)
label("LBL_GeorgeBA", "GEORGE!", t_george, Bf("bandaid") + 1, y=560, size=130, hl=("GEORGE!",))
label("LBL_Donate", "ROYALTIES DONATED", T("royalties"), Bf("donate") + 1, y=560, size=86, hl=("DONATED",))
label("LBL_36", "36 YEARS LATER", T("thirty-six"), t_n1, y=1180, size=100, hl=("36",))
label("LBL_Tribute", "\"A FITTING TRIBUTE\"", T("fitting") - 4, Bf("tribute") + 1, y=560, size=84, hl=("TRIBUTE\"",), title=True)
label("LBL_TributeSub", "ANDREW RIDGELEY", T("fitting") + 4, Bf("tribute") + 1, y=650, size=52)
label("LBL_End", "BEST CHRISTMAS SONG?", T("bad"), END - 10, y=560, size=86, hl=("SONG?",), title=True)

# album cover card pops up when the chart flips to #1 (2021)
bpy.ops.mesh.primitive_plane_add(size=1)
card = bpy.context.object; card.name = "AlbumCover_Card"; card.data.materials.append(COVER); move_to(card, C("HUD_CAPTIONS"))
ui_place(card, 540, 1060); cam_, Dd, W, H = _cam_frame(); s_ = 330 / 1920 * H; card.scale = (s_, s_, 1)
card.rotation_euler = (0, 0, math.radians(-5))
bpy.ops.mesh.primitive_plane_add(size=1)
cb = bpy.context.object; cb.name = "AlbumCover_CardBorder"; cb.data.materials.append(flat("M_UI_White", (1, 1, 1)))
move_to(cb, C("HUD_CAPTIONS")); cb.parent = card; cb.location = (0, 0, -0.001); cb.scale = (1.06, 1.06, 1); cb.visible_shadow = False
_show_between(card, t_n1 + 8, Bf("chart2021") + 1)

for n, (a, b, txt, hl, si) in enumerate(caption_chunks()):
    size = min(92, int(980 / (0.78 * max(len(txt), 4))))
    t = make_text(f"CAP_{n:03d}", txt.upper(), 540, 1330, size, [h.strip('"').upper() for h in hl])
    _show_between(t, a, b, pop=(si != 17))          # the 2016 line appears quietly

# ===================================================================== AUDIO in the timeline
se = sc.sequence_editor_create()
strips = se.strips if hasattr(se, "strips") else se.sequences
strips.new_sound("Voiceover", r"F:\Working Folder\Nanay\audio\02_voiceover.mp3", 1, 1)
sc.render.ffmpeg.audio_codec = 'AAC'
sc.frame_set(1)
