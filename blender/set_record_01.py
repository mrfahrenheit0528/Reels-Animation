# Record-player desk set (x=700), used by S1 and S8. Exec'd from build_01.py (needs box, cyl, materials, END, COVER helpers).
R = C("SET_Record"); O = Vector((700, 0, 0))
def P(x, y, z): return tuple(O + Vector((x, y, z)))
WALLPOSTER = toon("M_PosterCream", (0.96, 0.9, 0.76), 0.8)
FRAMEW = toon("M_FrameWood", (0.36, 0.2, 0.1), 0.6)
CRATE = toon_tex("M_Crate", "planks", (0.72, 0.52, 0.3), (0.55, 0.37, 0.2), scale=6, plane="XZ")
SPINES = [toon(n, c, 0.65) for n, c in (("M_SpineRed", (0.8, 0.2, 0.18)), ("M_SpineBlue", (0.2, 0.35, 0.7)),
          ("M_SpineYel", (0.95, 0.75, 0.25)), ("M_SpineGreen", (0.2, 0.55, 0.35)), ("M_SpineCream", (0.92, 0.88, 0.75)),
          ("M_SpineBlack", (0.12, 0.12, 0.14)), ("M_SpinePink", (0.9, 0.45, 0.6)))]
CANDLE = toon("M_Candle", (0.95, 0.93, 0.85), 0.8)
FLAME = flat("M_Flame", (1.0, 0.75, 0.2))
MUGW = toon("M_MugWhite", (0.95, 0.95, 0.95), 0.75)

box("Rec_Wall", (6, 0.2, 4), P(0, 0.95, 2), WALL2, R, 0, shadow=False)
box("Rec_Floor", (6, 4, 0.1), P(0, 0, -0.05), FLOOR, R, 0, shadow=False)
box("Rec_Table", (2.1, 1.0, 0.08), P(0, 0.1, 0.76), WOOD, R, 0.02, shadow=False)
for sx in (-0.98, 0.98):
    for sy in (-0.32, 0.52):
        box("Rec_TableLeg", (0.07, 0.07, 0.72), P(sx, sy, 0.36), WOOD, R, 0.012, shadow=False)

# --- turntable
box("Rec_Base", (0.62, 0.48, 0.1), P(0, 0.1, 0.85), toon_tex("M_Turntable", "stripes", (0.85, 0.6, 0.35), (0.78, 0.52, 0.3), scale=30, plane="XY", width=0.7), R, 0.012, bevel=0.02, shadow=False)
cyl("Rec_Platter", 0.2, 0.02, P(-0.06, 0.1, 0.91), DARK, R, verts=40, outline_t=0.006, shadow=False)
rec = cyl("Rec_Vinyl", 0.19, 0.008, P(-0.06, 0.1, 0.925), VINYL, R, verts=48, outline_t=0.005, shadow=False)
for k, rr in enumerate((0.16, 0.13, 0.10)):
    bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.0015, location=(0, 0, 0.005))
    gr = bpy.context.object; gr.name = "Rec_Groove"; gr.data.materials.append(flat("M_Groove", (0.22, 0.22, 0.25)))
    gr.parent = rec; gr.location = (0, 0, 0.005); move_to(gr, R)
lab = cyl("Rec_Label", 0.06, 0.004, (0, 0, 0.006), LABELRED, R, verts=32, outline_t=0, shadow=False)
lab.parent = rec; lab.location = (0, 0, 0.006)
mark = box("Rec_LabelMark", (0.05, 0.012, 0.003), (0.02, 0, 0.009), GOLD, R, 0); mark.parent = rec; mark.location = (0.025, 0, 0.009)
cyl("Rec_ArmPivot", 0.03, 0.06, P(0.2, 0.28, 0.93), CHROME, R, verts=12, outline_t=0.004, shadow=False)
arm_rod = box("Rec_ArmRod", (0.012, 0.3, 0.012), P(0.15, 0.14, 0.955), CHROME, R, 0.003, shadow=False)
arm_rod.rotation_euler = (0, 0, math.radians(-20))
box("Rec_ArmHead", (0.04, 0.06, 0.02), P(0.1, 0.0, 0.95), DARK, R, 0.004, shadow=False)
for kx in (0.2, 0.25):
    cyl("Rec_Knob", 0.018, 0.02, P(kx, -0.08, 0.91), CHROME, R, verts=12, outline_t=0.003, shadow=False)

# --- album cover on a little stand, angled toward the camera (real cover image)
cover_img = bpy.data.images.load(globals().get("REC_COVER_PATH", r"F:\Working Folder\Nanay\assets\01_album_cover.jpg"), check_existing=True)
def cover_mat():
    m = bpy.data.materials.get("M_AlbumCover") or bpy.data.materials.new("M_AlbumCover")
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = cover_img
    em = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tx.outputs["Color"], em.inputs[0]); nt.links.new(em.outputs[0], out.inputs[0])
    return m
COVER = cover_mat()
SL_LOC = Vector(P(0.6, 0.3, 1.04)); SL_ROT = (math.radians(78), 0, math.radians(18))
bpy.ops.mesh.primitive_plane_add(size=0.44, location=SL_LOC, rotation=SL_ROT)
sl = bpy.context.object; sl.name = "Rec_Sleeve"; sl.data.materials.append(COVER); move_to(sl, R); sl.visible_shadow = False
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); slb = bpy.context.object; slb.name = "Rec_SleeveBack"
slb.scale = (0.45, 0.45, 0.008); apply_scale(slb); slb.data.materials.append(DARK); outline(slb, 0.006); move_to(slb, R)
slb.parent = sl; slb.location = (0, 0, -0.0055)
stand = box("Rec_Stand", (0.05, 0.02, 0.26), (0, 0, 0), FRAMEW, R, 0.005, shadow=False)
stand.parent = sl; stand.location = (0, 0.02, -0.12); stand.rotation_euler = (math.radians(-60), 0, 0)
lip = box("Rec_StandLip", (0.44, 0.04, 0.03), (0, 0, 0), FRAMEW, R, 0.005, shadow=False)
lip.parent = sl; lip.location = (0, -0.22, 0.01)

# --- record crate with sleeves (left)
cx, cy = -0.68, 0.22
for nm, size, off in (("Rec_CrateBottom", (0.46, 0.4, 0.03), (0, 0, 0.815)),
                      ("Rec_CrateL", (0.03, 0.4, 0.3), (-0.215, 0, 0.95)), ("Rec_CrateR", (0.03, 0.4, 0.3), (0.215, 0, 0.95)),
                      ("Rec_CrateF", (0.46, 0.03, 0.2), (0, -0.185, 0.9)), ("Rec_CrateB", (0.46, 0.03, 0.3), (0, 0.185, 0.95))):
    box(nm, size, P(cx + off[0], cy + off[1], off[2]), CRATE, R, 0.008, shadow=False)
for i in range(7):
    h = 0.34 - 0.012 * (i % 3)
    sv = box("Rec_CrateSleeve", (0.38, 0.022, h), P(cx, cy - 0.14 + i * 0.045, 0.83 + h / 2), SPINES[i], R, 0.004, shadow=False)
    sv.rotation_euler = (math.radians(-8 + (i % 2) * 5), 0, 0)

# --- lamp (far left back), mug + candle (front), mini tree (right back), stacked sleeves (front right)
cyl("Rec_Lamp_Base", 0.1, 0.04, P(-0.86, 0.48, 0.82), GOLD, R, outline_t=0.006, shadow=False)
cyl("Rec_Lamp_Pole", 0.015, 0.55, P(-0.86, 0.48, 1.1), GOLD, R, verts=8, outline_t=0.004, shadow=False)
cyl("Rec_Lamp_Shade", 0.18, 0.22, P(-0.86, 0.48, 1.44), toon("M_LampShade", (1, 0.9, 0.7), 0.9), R, verts=20, r2=0.1, outline_t=0.008, shadow=False)
bpy.ops.object.light_add(type='POINT', location=P(-0.86, 0.45, 1.36)); ll = bpy.context.object; ll.name = "Rec_LampLight"
ll.data.energy = 25; ll.data.color = (1, 0.8, 0.5); ll.data.shadow_soft_size = 0.2; move_to(ll, R)
mug = cyl("Rec_Mug", 0.06, 0.12, P(-0.32, -0.22, 0.86), MUGW, R, outline_t=0.006, shadow=False)
bpy.ops.mesh.primitive_torus_add(major_radius=0.035, minor_radius=0.01, location=P(-0.38, -0.22, 0.87), rotation=(math.radians(90), 0, 0))
mh = bpy.context.object; mh.name = "Rec_MugHandle"; mh.data.materials.append(MUGW); outline(mh, 0.004); move_to(mh, R)
cyl("Rec_Cocoa", 0.052, 0.005, P(-0.32, -0.22, 0.915), toon("M_Cocoa", (0.42, 0.24, 0.14)), R, outline_t=0, shadow=False)
cyl("Rec_CandleDish", 0.07, 0.015, P(0.77, -0.23, 0.808), GOLD, R, outline_t=0.004, shadow=False)
cyl("Rec_Candle", 0.035, 0.16, P(0.77, -0.23, 0.895), CANDLE, R, outline_t=0.004, shadow=False)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=P(0.77, -0.23, 0.995)); fl = bpy.context.object; fl.name = "Rec_Flame"
fl.scale = (1, 1, 1.8); fl.data.materials.append(FLAME); move_to(fl, R); fl.visible_shadow = False
bpy.ops.object.light_add(type='POINT', location=P(0.77, -0.28, 1.05)); cl = bpy.context.object; cl.name = "Rec_CandleLight"
cl.data.energy = 6; cl.data.color = (1, 0.7, 0.35); move_to(cl, R)
cyl("Rec_TreePot", 0.06, 0.08, P(0.9, 0.42, 0.84), ORN[0], R, outline_t=0.005, shadow=False)
for k, (r_, z_) in enumerate(((0.13, 0.98), (0.1, 1.08), (0.07, 1.17))):
    cyl("Rec_Tree", r_, 0.16, P(0.9, 0.42, z_), PINE, R, verts=12, r2=0.0, outline_t=0.006, shadow=False)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.02, location=P(0.9, 0.42, 1.26)); st = bpy.context.object; st.name = "Rec_TreeStar"
st.data.materials.append(GOLD); move_to(st, R)
for k in range(6):
    a = k * 1.1; z_ = 0.95 + 0.04 * k; r_ = 0.12 - 0.017 * k
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=P(0.9 + r_ * math.cos(a), 0.42 + r_ * math.sin(a), z_))
    ob = bpy.context.object; ob.name = "Rec_TreeOrn"; ob.data.materials.append(ORN[k % 4]); move_to(ob, R)
for k, (dz, rz) in enumerate(((0.0, 8), (0.012, -5))):
    s2 = box("Rec_FlatSleeve", (0.33, 0.33, 0.01), P(0.55, -0.24, 0.81 + dz), SPINES[k + 1], R, 0.004, shadow=False)
    s2.rotation_euler = (0, 0, math.radians(rz))

# --- wall: framed gold record, framed photo, string lights
box("Rec_FrameGold", (0.5, 0.04, 0.6), P(0.02, 0.84, 1.75), FRAMEW, R, 0.01, shadow=False)
box("Rec_FrameGoldIn", (0.42, 0.02, 0.52), P(0.02, 0.815, 1.75), toon("M_FrameBlack", (0.1, 0.1, 0.12)), R, 0, shadow=False)
cyl("Rec_GoldDisc", 0.15, 0.01, P(0.02, 0.8, 1.79), GOLD, R, verts=32, rot=(math.radians(90), 0, 0), outline_t=0.004, shadow=False)
cyl("Rec_GoldDiscLabel", 0.04, 0.012, P(0.02, 0.799, 1.79), LABELRED, R, verts=20, rot=(math.radians(90), 0, 0), outline_t=0, shadow=False)
box("Rec_GoldPlate", (0.2, 0.01, 0.05), P(0.02, 0.8, 1.57), WALLPOSTER, R, 0.003, shadow=False)
box("Rec_FramePhoto", (0.34, 0.04, 0.42), P(0.5, 0.84, 1.8), GOLD, R, 0.008, shadow=False)
box("Rec_Photo", (0.28, 0.02, 0.36), P(0.5, 0.815, 1.8), WALLPOSTER, R, 0, shadow=False)
for k, (px, pz, c_) in enumerate(((0.43, 1.75, (0.35, 0.25, 0.6)), (0.5, 1.77, (0.85, 0.5, 0.3)), (0.57, 1.75, (0.3, 0.55, 0.5)))):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=P(px, 0.8, pz + 0.07)); hd = bpy.context.object
    hd.name = "Rec_PhotoHead"; hd.data.materials.append(flat(f"M_PhotoInk{k}", c_)); move_to(hd, R)
    box("Rec_PhotoBody", (0.06, 0.01, 0.1), P(px, 0.8, pz - 0.02), flat(f"M_PhotoInk{k}", c_), R, 0, shadow=False)
BULBS = [flat("M_BulbR", (1, 0.3, 0.25)), flat("M_BulbG", (0.3, 1, 0.45)), flat("M_BulbY", (1, 0.85, 0.3)), flat("M_BulbB", (0.35, 0.6, 1))]
for k in range(17):
    x_ = -1.3 + k * 0.165; z_ = 2.25 - 0.12 * math.sin(((k % 8) / 8) * math.pi)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=P(x_, 0.82, z_)); b_ = bpy.context.object
    b_.name = "Rec_Bulb"; b_.scale = (1, 1, 1.4); b_.data.materials.append(BULBS[k % 4]); move_to(b_, R); b_.visible_shadow = False

# record spin: constant speed, fast rewind in S1; S8 ends exactly one frame before frame 1 (seamless loop)
V_SPIN = -3.7   # degrees per frame
RW_A, RW_B = globals().get("REC_REWIND", (146, 187))      # fast rewind frames in the opening shot
LOOP_A = globals().get("REC_LOOP_START", 1101)             # first frame of the closing record shot
rec.rotation_euler = (0, 0, 0); rec.keyframe_insert("rotation_euler", index=2, frame=1)
rec.rotation_euler[2] = math.radians(V_SPIN * (RW_A - 1)); rec.keyframe_insert("rotation_euler", index=2, frame=RW_A)
rec.rotation_euler[2] = math.radians(V_SPIN * (RW_A - 1) + 1500); rec.keyframe_insert("rotation_euler", index=2, frame=RW_B)
rec.rotation_euler[2] = math.radians(-V_SPIN + (-V_SPIN) * (END - LOOP_A)); rec.keyframe_insert("rotation_euler", index=2, frame=LOOP_A)
rec.rotation_euler[2] = math.radians(-V_SPIN); rec.keyframe_insert("rotation_euler", index=2, frame=END)
set_interp(rec, "rotation_euler", 'LINEAR')

# S1 / S8 camera: 3/4 desk view with a slow push-in; S8 ends one step before S1 begins -> seamless loop
REC_TGT = P(0.2, 0.2, 1.15); REC_P0 = Vector(P(0.35, -2.4, 2.05))
REC_D = (Vector(REC_TGT) - REC_P0).normalized(); REC_STEP = 0.0012
