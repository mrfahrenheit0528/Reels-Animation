"""
Reel 01 "I Saw Mommy Kissing Santa Claus" (v2: timed to audio/01_voiceover.mp3).
Run in a fresh copy of reel_template.blend.

Shots (frames @30fps, from timing_01.py):
  S1  1-187     record player (present day); rewinds 2026 -> 1952 on "got in trouble"
  S2  188-360   snowy 1952 village; Tommie Connor outside the house writing the song
  S3a 361-427   studio: Jimmy sings ("Thirteen-year-old Jimmy Boyd records it")
  S3b 428-491   radio glows, #1 on "number one"
  S4a 492-586   from the stairs: Mom + Santa by the tree
  S4b 587-655   close-up: kid shocked ("kissing a man who isn't Dad?")
  S5  656-847   church, storm sky: priest + Jimmy face each other; Jimmy explains
  S6  848-946   Santa's hat + beard come off -> Dad winks
  S7  947-1100  stage: Michael alone first, brothers light up after "and his brothers"
  S8  1101-1192 back to the record; ends exactly where S1 starts (seamless loop)
"""
import bpy, math, random
from mathutils import Vector

exec(open(r"F:\Working Folder\Nanay\blender\reel_tools.py").read())
exec(open(r"F:\Working Folder\Nanay\blender\timing_01.py").read())
random.seed(52)
sc = bpy.context.scene
END = 1192
sc.frame_start, sc.frame_end = 1, END
cam = bpy.data.objects["Camera"]
T = lambda word, nth=1, after=0.0: f(word_time(word, nth, after)[0])      # frame where a word starts
TE = lambda word, nth=1, after=0.0: f(word_time(word, nth, after)[1])     # frame where a word ends

# ----------------------------------------------------------- clean template examples
for n in ("TITLE_Top", "CAP_Example", "LABEL_Example"):
    o = bpy.data.objects.get(n)
    if o:
        for ch in list(o.children_recursive): bpy.data.objects.remove(ch, do_unlink=True)
        bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.collections["CHARACTERS"].objects): bpy.data.objects.remove(o, do_unlink=True)
for o in list(bpy.data.collections["ENVIRONMENT"].objects):
    if o.name not in ("Camera", "Light"): bpy.data.objects.remove(o, do_unlink=True)

# ----------------------------------------------------------- helpers
def C(name): return coll(name)
def box(name, size, loc, mat, c, outline_t=0.02, rot=(0, 0, 0), shadow=True, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    apply_scale(o)
    if bevel:
        b = o.modifiers.new("Round", 'BEVEL'); b.width = bevel; b.segments = 3
    o.data.materials.append(mat)
    if outline_t: outline(o, outline_t)
    o.visible_shadow = shadow; move_to(o, c); return o

def cyl(name, r, depth, loc, mat, c, verts=24, outline_t=0.02, rot=(0, 0, 0), shadow=True, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.data.materials.append(mat)
    smooth(o, True)
    if outline_t: outline(o, outline_t)
    o.visible_shadow = shadow; move_to(o, c); return o

def ball(name, r, loc, mat, c, outline_t=0.02, scale=(1, 1, 1), shadow=True):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale; apply_scale(o)
    o.data.materials.append(mat); smooth(o, True)
    if outline_t: outline(o, outline_t)
    o.visible_shadow = shadow; move_to(o, c); return o

def prism(name, w, d, h, loc, mat, c, outline_t=0.03, shadow=True, rot_z=0.0):
    me = bpy.data.meshes.new(name)
    x, y = w / 2, d / 2
    v = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, 0, h), (x, 0, h)]
    fc = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
    me.from_pydata(v, [], fc); me.update()
    o = bpy.data.objects.new(name, me); c.objects.link(o); o.location = loc; o.rotation_euler[2] = rot_z
    me.materials.append(mat)
    if outline_t: outline(o, outline_t)
    o.visible_shadow = shadow; return o

def star(name, r, loc, mat, c, rot=(math.radians(90), 0, 0)):
    me = bpy.data.meshes.new(name); v = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        v.append((math.cos(a) * rr, math.sin(a) * rr, 0))
    me.from_pydata(v, [], [list(range(10))]); me.update()
    o = bpy.data.objects.new(name, me); c.objects.link(o); o.location = loc; o.rotation_euler = rot
    s = o.modifiers.new("Thick", 'SOLIDIFY'); s.thickness = r * 0.3; s.offset = 0
    me.materials.append(mat); outline(o, 0.012); return o

def snow_emitter(name, loc, size, count, c, frames=(-300, END)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    e = bpy.context.object; e.name = name; e.scale = (size[0], size[1], 1); apply_scale(e)
    move_to(e, c)
    flake = bpy.data.objects.get("SnowFlake")
    if flake is None:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(0, 0, -50))
        flake = bpy.context.object; flake.name = "SnowFlake"
        flake.data.materials.append(flat("M_Snowflake", (1, 1, 1))); flake.visible_shadow = False
        move_to(flake, C("PROPS"))
    ps = e.modifiers.new("Snow", 'PARTICLE_SYSTEM').particle_system
    st = ps.settings; st.name = name + "_Settings"
    st.count = count; st.frame_start, st.frame_end = frames; st.lifetime = 600
    st.emit_from = 'FACE'; st.normal_factor = -0.9; st.factor_random = 0.3
    st.effector_weights.gravity = 0.0; st.brownian_factor = 0.15
    st.render_type = 'OBJECT'; st.instance_object = flake
    st.particle_size = 0.025; st.size_random = 0.6
    e.show_instancer_for_render = False; e.show_instancer_for_viewport = False
    return e

def label(name, text, f_in, f_out, y=600, size=90, hl=(), title=False):
    t = make_text(name, text, 540, y, size, hl, font_path=FONT_TITLE if title else FONT_CAPTION)
    _show_between(t, f_in, f_out)
    return t

def key_light(lamp, pairs, interp='CONSTANT'):
    for fr, e in pairs:
        lamp.data.energy = e; lamp.data.keyframe_insert("energy", frame=fr)
    set_interp(lamp.data, "energy", interp)

def arm_pose(root, side, frame, raise_deg, fwd_deg=0):
    piv = bpy.data.objects[f"{root.name}_Arm_{side}"]
    sgn = 1 if side == "L" else -1
    piv.rotation_euler = (math.radians(fwd_deg), math.radians(-8 * sgn), math.radians(0))
    piv.rotation_euler[1] = math.radians(-(8 + raise_deg) * sgn)
    piv.keyframe_insert("rotation_euler", frame=frame)

# ----------------------------------------------------------- materials (with textures)
SNOW = toon_tex("M_Snow", "speckle", (0.93, 0.95, 1.0), (0.86, 0.9, 0.98), scale=0.6, shadow=0.8, width=0.6)
SNOW_PLAIN = toon("M_SnowPlain", (0.93, 0.95, 1.0), 0.78)
PINE = toon("M_Pine", (0.10, 0.40, 0.28), 0.65)
TRUNK = toon_tex("M_Trunk", "stripes", (0.42, 0.24, 0.12), (0.34, 0.19, 0.09), scale=18, plane="YZ")
BRICK = toon_tex("M_HouseBrick", "brick", (0.72, 0.32, 0.22), (0.88, 0.80, 0.72), scale=2.2, shadow=0.7)
BRICK_B = toon_tex("M_HouseBrickBlue", "siding", (0.45, 0.6, 0.78), (0.36, 0.48, 0.64), scale=7, plane="XZ", shadow=0.7, width=0.9)
BRICK_Y = toon_tex("M_HouseSidingYellow", "siding", (0.95, 0.82, 0.48), (0.8, 0.66, 0.36), scale=7, plane="XZ", shadow=0.7, width=0.9)
TRIM = toon("M_Trim", (0.97, 0.95, 0.9), 0.75)
DOOR = toon_tex("M_Door", "stripes", (0.20, 0.38, 0.26), (0.15, 0.3, 0.2), scale=14, plane="XZ", width=0.9)
ROOFTRIM = toon_tex("M_RoofShingles", "shingles", (0.42, 0.18, 0.14), (0.25, 0.1, 0.08), scale=3)
WIN = flat("M_WindowWarm", (1.0, 0.82, 0.4))
WIN_NIGHT = flat("M_WindowNight", (0.12, 0.18, 0.42))
CHURCH = toon_tex("M_ChurchSiding", "siding", (0.96, 0.94, 0.89), (0.82, 0.8, 0.78), scale=9, plane="XZ", shadow=0.72, width=0.88)
CHURCH_SIDE = toon_tex("M_ChurchSidingSide", "siding", (0.96, 0.94, 0.89), (0.82, 0.8, 0.78), scale=9, plane="YZ", shadow=0.72, width=0.88)
CHROOF = toon_tex("M_ChurchRoof", "shingles", (0.38, 0.32, 0.45), (0.25, 0.2, 0.3), scale=2.5)
STAINED = flat("M_Stained", (0.35, 0.55, 0.95))
STONE = toon_tex("M_Stone", "brick", (0.62, 0.62, 0.66), (0.45, 0.45, 0.5), scale=3.5)
FLOOR = toon_tex("M_WoodFloor", "planks", (0.58, 0.35, 0.19), (0.32, 0.18, 0.09), scale=1.6, plane="XY")
WALL = toon_tex("M_Wallpaper", "stripes", (0.90, 0.76, 0.58), (0.82, 0.62, 0.48), scale=6, plane="XZ", shadow=0.8, width=0.75)
WALL_SIDE = toon_tex("M_WallpaperSide", "stripes", (0.90, 0.76, 0.58), (0.82, 0.62, 0.48), scale=6, plane="YZ", shadow=0.8, width=0.75)
WALL2 = toon_tex("M_WallGreen", "stripes", (0.32, 0.50, 0.40), (0.27, 0.43, 0.34), scale=8, plane="XZ", shadow=0.75, width=0.7)
RUG = toon_tex("M_Rug", "stripes", (0.65, 0.15, 0.15), (0.85, 0.7, 0.3), scale=5, plane="XY", width=0.85)
TREEG = toon("M_XmasTree", (0.10, 0.45, 0.25), 0.62)
GOLD = flat("M_Gold", (1.0, 0.8, 0.2))
ORN = [flat("M_OrnRed", (0.95, 0.15, 0.15)), flat("M_OrnBlue", (0.25, 0.55, 1.0)), GOLD, flat("M_OrnPink", (1, 0.5, 0.7))]
BULBS = [flat("M_BulbRed", (1, 0.2, 0.2)), flat("M_BulbGreen", (0.3, 1, 0.4)), flat("M_BulbBlue", (0.3, 0.6, 1)), GOLD]
WOOD = toon_tex("M_Wood", "stripes", (0.47, 0.28, 0.14), (0.4, 0.23, 0.11), scale=20, plane="XY", width=0.7)
DARK = toon("M_DarkMetal", (0.15, 0.15, 0.18))
CHROME = toon("M_Chrome", (0.80, 0.82, 0.86), 0.55)
CURTAIN = toon("M_Curtain", (0.65, 0.08, 0.12), 0.6)
STAGE = toon_tex("M_StageFloor", "planks", (0.35, 0.21, 0.13), (0.18, 0.1, 0.06), scale=1.4, plane="XY")
VINYL = toon("M_Vinyl", (0.06, 0.06, 0.07), 0.8)
LABELRED = flat("M_RecordLabel", (0.85, 0.15, 0.12))
RADIO_GLOW = flat("M_RadioGlow", (1.0, 0.75, 0.3))
GREEN_WREATH = toon("M_Wreath", (0.1, 0.45, 0.2))
ROAD = toon_tex("M_SnowyRoad", "speckle", (0.62, 0.66, 0.76), (0.72, 0.76, 0.86), scale=2, shadow=0.8)
LAMPGLOW = flat("M_LampGlow", (1.0, 0.85, 0.5))
CAR = toon("M_CarTeal", (0.25, 0.65, 0.65))
SLED = toon("M_SledRed", (0.85, 0.15, 0.12))
COAL = toon("M_Coal", (0.08, 0.08, 0.1))
CARROT = toon("M_Carrot", (0.95, 0.5, 0.1))
SMOKE = toon("M_Smoke", (0.75, 0.75, 0.8), 0.85)
NOTEBOOK = toon("M_Notebook", (0.95, 0.92, 0.8))

# ===================================================================== VILLAGE (exterior)
V = C("SET_Village")
box("Village_Ground", (240, 240, 0.2), (0, 0, -0.1), SNOW, V, outline_t=0)
for i, (x, y, s) in enumerate([(-40, 95, 35), (10, 115, 45), (55, 100, 30), (-85, 125, 50)]):
    ball(f"Village_Hill_{i}", 1, (x, y, -s * 0.6), SNOW_PLAIN, V, outline_t=0.3, scale=(s * 1.4, s * 0.6, s))

def house(prefix, x, y, wall_mat, door_mat=DOOR, w=5, d=4, h=2.8, rot=0.0, lights=False, chimney=True):
    hb = box(f"{prefix}_Body", (w, d, h), (x, y, h / 2), wall_mat, V, 0.03)
    prism(f"{prefix}_RoofTrim", w + 0.8, d + 0.8, h * 0.66, (x, y, h - 0.05), ROOFTRIM, V)
    prism(f"{prefix}_RoofSnow", w + 0.7, d + 0.6, h * 0.68, (x, y, h + 0.05), SNOW_PLAIN, V)
    if chimney:
        box(f"{prefix}_Chimney", (0.6, 0.6, 1.6), (x + w * 0.3, y + 0.6, h + 1.2), BRICK, V, 0.02)
        box(f"{prefix}_ChimneySnow", (0.7, 0.7, 0.15), (x + w * 0.3, y + 0.6, h + 2.05), SNOW_PLAIN, V, 0.015)
    fy = y - d / 2
    box(f"{prefix}_Door", (0.9, 0.1, 1.8), (x, fy - 0.02, 0.9), door_mat, V, 0.02)
    box(f"{prefix}_Step", (1.4, 0.6, 0.15), (x, fy - 0.35, 0.075), STONE, V, 0.015)
    for i, dx in enumerate((-w * 0.32, w * 0.32)):
        box(f"{prefix}_WindowFrame_{i}", (1.1, 0.08, 1.0), (x + dx, fy - 0.02, h * 0.54), TRIM, V, 0.02)
        box(f"{prefix}_Window_{i}", (0.9, 0.06, 0.8), (x + dx, fy - 0.07, h * 0.54), WIN, V, 0)
        box(f"{prefix}_WindowBarV_{i}", (0.06, 0.05, 0.8), (x + dx, fy - 0.1, h * 0.54), TRIM, V, 0)
        box(f"{prefix}_WindowBarH_{i}", (0.9, 0.05, 0.06), (x + dx, fy - 0.1, h * 0.54), TRIM, V, 0)
        box(f"{prefix}_WindowSill_{i}", (1.2, 0.2, 0.08), (x + dx, fy - 0.1, h * 0.54 - 0.52), SNOW_PLAIN, V, 0.01)
    if lights:   # string of coloured bulbs along the front eave
        for k in range(int((w + 0.6) / 0.3)):
            bx = x - (w + 0.6) / 2 + k * 0.3
            ball(f"{prefix}_Bulb", 0.06, (bx, fy - 0.45, h - 0.12 - 0.06 * math.sin(k * 0.9) ** 2), BULBS[k % 4], V, 0.006, shadow=False)
    return hb

# Tommie's house + neighbours
HX, HY = 0, 10
house("House", HX, HY, BRICK, lights=True)
bpy.ops.mesh.primitive_torus_add(major_radius=0.25, minor_radius=0.07, location=(HX, HY - 2.1, 1.35), rotation=(math.radians(90), 0, 0))
w_ = bpy.context.object; w_.name = "House_Wreath"; w_.data.materials.append(GREEN_WREATH); smooth(w_); outline(w_, 0.01); move_to(w_, V)
ball("House_WreathBow", 0.07, (HX, HY - 2.17, 1.15), ORN[0], V, 0.008)
house("Neighbour_A", -9.5, 13, BRICK_B, lights=True, w=4.5)
house("Neighbour_B", 9.5, 13.5, BRICK_Y, w=4.6, chimney=False)
house("Neighbour_C", -18, 18, BRICK_Y, w=5)
# chimney smoke puffs rising in a loop
for k in range(5):
    p = ball("House_Smoke", 0.35, (HX + 1.5, HY + 0.6, 5.2), SMOKE, V, 0.015, shadow=False)
    for fr in range(188 - 60 * k, 361, 60 * 5):
        pass
    for cyc in range(-1, 3):
        f0 = 188 + cyc * 75 + k * 15
        p.location = (HX + 1.5, HY + 0.6, 5.0); p.scale = (0.4, 0.4, 0.4); p.keyframe_insert("location", frame=f0); p.keyframe_insert("scale", frame=f0)
        p.location = (HX + 1.5 + 0.8, HY + 0.9, 7.2); p.scale = (1.1, 1.1, 1.1); p.keyframe_insert("location", frame=f0 + 74); p.keyframe_insert("scale", frame=f0 + 74)
    set_interp(p, "location", 'LINEAR'); set_interp(p, "scale", 'LINEAR')
# street + path + fence
box("Village_Road", (90, 4, 0.04), (0, -1.5, 0.02), ROAD, V, 0)
box("Village_Path", (1.4, 7.5, 0.05), (HX, HY - 5.8, 0.025), ROAD, V, 0)
for i in range(16):
    x = -7.5 + i * 0.6
    if abs(x) < 1.0: continue
    box("Fence_Picket", (0.12, 0.06, 1.0), (x, HY - 5, 0.5), TRIM, V, 0.015)
    box("Fence_SnowCap", (0.16, 0.1, 0.06), (x, HY - 5, 1.02), SNOW_PLAIN, V, 0.01)
box("Fence_Rail", (15, 0.05, 0.08), (0, HY - 4.97, 0.7), TRIM, V, 0.01)
# street lamps with warm glow
for k, (lx, ly) in enumerate(((-3.2, 0.9), (4.5, 0.9), (13.5, 19.5))):
    cyl("Lamp_Pole", 0.06, 3.2, (lx, ly, 1.6), DARK, V, verts=10, outline_t=0.01)
    ball("Lamp_Head", 0.22, (lx, ly, 3.3), LAMPGLOW, V, 0.012, shadow=False)
    cyl("Lamp_Cap", 0.26, 0.15, (lx, ly, 3.55), DARK, V, verts=12, r2=0.05, outline_t=0.01)
    bpy.ops.object.light_add(type='POINT', location=(lx, ly, 3.1)); pl = bpy.context.object
    pl.name = "Lamp_Light"; pl.data.energy = 150; pl.data.color = (1, 0.8, 0.5); pl.data.shadow_soft_size = 0.3; move_to(pl, V)
# snowman in the front yard
SMX, SMY = -3.0, 7.0
ball("Snowman_Base", 0.55, (SMX, SMY, 0.5), SNOW_PLAIN, V, 0.02)
ball("Snowman_Mid", 0.4, (SMX, SMY, 1.2), SNOW_PLAIN, V, 0.02)
ball("Snowman_Head", 0.28, (SMX, SMY, 1.75), SNOW_PLAIN, V, 0.02)
cyl("Snowman_Nose", 0.05, 0.3, (SMX + 0.08, SMY - 0.38, 1.75), CARROT, V, verts=10, r2=0, rot=(math.radians(90), 0, 0), outline_t=0.006)
cyl("Snowman_HatBrim", 0.3, 0.04, (SMX, SMY, 1.98), COAL, V, outline_t=0.01)
cyl("Snowman_Hat", 0.19, 0.32, (SMX, SMY, 2.15), COAL, V, outline_t=0.01)
for k, dx in enumerate((-0.09, 0.09)):
    ball("Snowman_Eye", 0.035, (SMX + dx, SMY - 0.25, 1.82), COAL, V, 0)
for k, z in enumerate((1.3, 1.1, 0.75)):
    ball("Snowman_Button", 0.04, (SMX, SMY - 0.42 + (0.05 if k == 2 else 0) - (0.1 if k == 2 else 0), z), COAL, V, 0)
for k, sgn in enumerate((-1, 1)):
    st = box("Snowman_Arm", (0.7, 0.05, 0.05), (SMX + sgn * 0.65, SMY, 1.3), TRUNK, V, 0.008)
    st.rotation_euler = (0, math.radians(-25 * sgn), 0)
box("Snowman_Scarf", (0.62, 0.62, 0.1), (SMX, SMY, 1.53), ORN[0], V, 0.01, bevel=0.04)
# sled, mailbox, bushes, parked 1950s car
box("Sled_Base", (0.5, 1.2, 0.06), (2.6, 6.6, 0.18), SLED, V, 0.01)
for sx in (-0.22, 0.22):
    box("Sled_Runner", (0.05, 1.3, 0.05), (2.6 + sx, 6.6, 0.05), DARK, V, 0.006)
cyl("Mailbox_Post", 0.05, 1.0, (1.5, 4.6, 0.5), WOOD, V, verts=8, outline_t=0.008)
box("Mailbox", (0.3, 0.5, 0.28), (1.5, 4.6, 1.12), toon("M_Mailbox", (0.2, 0.3, 0.7)), V, 0.012, bevel=0.06)
box("Mailbox_Flag", (0.03, 0.05, 0.22), (1.67, 4.62, 1.25), ORN[0], V, 0.005)
for k, (bx, by) in enumerate(((-2.0, 7.6), (2.1, 7.8), (-1.6, 7.7), (1.6, 7.6), (-8.5, 10.6), (8.8, 11.2))):
    ball("Bush", 0.45, (bx, by, 0.35), PINE, V, 0.02, scale=(1.2, 1, 0.8))
    ball("Bush_Snow", 0.4, (bx, by, 0.55), SNOW_PLAIN, V, 0.015, scale=(1.15, 0.95, 0.45))
CX0, CY0 = 6.5, -1.6
box("Car_Body", (1.7, 3.6, 0.6), (CX0, CY0, 0.55), CAR, V, 0.02, bevel=0.2)
box("Car_Cabin", (1.5, 1.8, 0.55), (CX0, CY0 + 0.2, 1.05), CAR, V, 0.02, bevel=0.18)
box("Car_Window", (1.52, 1.5, 0.35), (CX0, CY0 + 0.2, 1.08), WIN_NIGHT, V, 0)
box("Car_RoofSnow", (1.4, 1.6, 0.1), (CX0, CY0 + 0.2, 1.36), SNOW_PLAIN, V, 0.01, bevel=0.04)
for wx in (-0.8, 0.8):
    for wy in (-1.1, 1.1):
        cyl("Car_Wheel", 0.3, 0.2, (CX0 + wx, CY0 + wy, 0.3), DARK, V, rot=(0, math.radians(90), 0), outline_t=0.01)
for hx in (-0.55, 0.55):
    ball("Car_Headlight", 0.1, (CX0 + hx, CY0 - 1.8, 0.65), LAMPGLOW, V, 0.008)

# church (with steps, stone base, lamp, bushes)
CX, CY = 16, 30
box("Church_Base", (6.3, 9.3, 0.5), (CX, CY, 0.25), STONE, V, 0.03)
box("Church_Body", (6, 9, 4.5), (CX, CY, 2.25), CHURCH_SIDE, V, 0.04)
prism("Church_Roof", 9.6, 6.8, 3.2, (CX, CY, 4.4), CHROOF, V, 0.05, rot_z=math.radians(90))
box("Church_Tower", (2.4, 2.4, 8), (CX, CY - 5.2, 4), CHURCH, V, 0.04)
box("Church_TowerBand", (2.6, 2.6, 0.25), (CX, CY - 5.2, 7.9), TRIM, V, 0.02)
box("Church_Belfry", (1.2, 0.1, 1.4), (CX, CY - 6.42, 6.8), DARK, V, 0.015)
cyl("Church_Spire", 1.75, 4, (CX, CY - 5.2, 10), CHROOF, V, verts=4, r2=0.0, outline_t=0.05, rot=(0, 0, math.radians(45)))
box("Church_CrossV", (0.15, 0.15, 1.2), (CX, CY - 5.2, 12.6), GOLD, V, 0.015)
box("Church_CrossH", (0.7, 0.15, 0.15), (CX, CY - 5.2, 12.8), GOLD, V, 0.015)
box("Church_Door", (1.3, 0.1, 2.3), (CX, CY - 6.45, 1.15 + 0.4), DOOR, V, 0.02)
box("Church_DoorArch", (1.6, 0.12, 0.3), (CX, CY - 6.46, 2.85), TRIM, V, 0.015)
box("Church_RoundWindow", (0.9, 0.08, 0.9), (CX, CY - 6.45, 5.6), STAINED, V, 0.02, rot=(0, math.radians(45), 0))
for k in range(3):
    box("Church_Step", (2.6 - k * 0.3, 0.45, 0.18), (CX, CY - 6.85 - (2 - k) * 0.45 + 0.45, 0.09 + k * 0.18), STONE, V, 0.012)
for k in range(3):
    box(f"Church_SideWindow_{k}", (0.08, 0.9, 1.6), (CX - 3.02, CY - 2.5 + k * 2.6, 2.4), STAINED, V, 0.015)
for k, (bx, by) in enumerate(((CX - 2.4, CY - 7.2), (CX + 2.4, CY - 7.2), (CX - 3.5, CY - 6.9), (CX + 3.5, CY - 6.9))):
    ball("Church_Bush", 0.5, (bx, by, 0.38), PINE, V, 0.02, scale=(1.2, 1, 0.8))
    ball("Church_BushSnow", 0.45, (bx, by, 0.6), SNOW_PLAIN, V, 0.015, scale=(1.15, 0.95, 0.45))
box("Church_Sign", (1.4, 0.1, 0.9), (CX + 3.8, CY - 8.6, 1.1), WOOD, V, 0.015)
for sx in (-0.55, 0.55):
    box("Church_SignPost", (0.08, 0.08, 1.2), (CX + 3.8 + sx, CY - 8.6, 0.6), WOOD, V, 0.008)

def snowy_pine(x, y, s):
    cyl("Pine", 0.15 * s, 1 * s, (x, y, 0.5 * s), TRUNK, V, verts=8, outline_t=0.03 * s)
    for k in range(3):
        cyl("Pine_Tier", (1.1 - k * 0.25) * s, 1.6 * s, (x, y, (1.5 + k * 0.85) * s), PINE, V, verts=14, r2=0, outline_t=0.04 * s)
        cyl("Pine_Snow", (0.55 - k * 0.12) * s, 0.8 * s, (x, y, (1.95 + k * 0.85) * s), SNOW_PLAIN, V, verts=14, r2=0, outline_t=0.03 * s)
spots = [(-6, 17), (6, 18), (-13, 8), (13, 7), (-12, 24), (11, 24), (-4, 27), (4, 38), (24, 22), (25, 36), (9, 40),
         (-15, 35), (-22, 12), (20, 12), (-8, 45), (30, 45), (-25, 50), (21, 27), (11, 32), (-30, 25), (35, 20)]
for (x, y) in spots: snowy_pine(x + random.uniform(-0.5, 0.5), y, random.uniform(1.1, 1.8))
snow_emitter("Village_Snow", (6, 14, 10), (40, 40), 7000, V)

# ===================================================================== LIVING ROOM (x=500)
L = C("SET_LivingRoom"); O = Vector((500, 0, 0))
def P(x, y, z): return tuple(O + Vector((x, y, z)))
box("Room_Floor", (12, 10, 0.2), P(0, 0, -0.1), FLOOR, L, 0, shadow=False)
box("Room_BackWall", (12, 0.2, 4), P(0, 4, 2), WALL, L, 0, shadow=False)
box("Room_LeftWall", (0.2, 10, 4), P(-5, 0, 2), WALL_SIDE, L, 0, shadow=False)
box("Room_RightWall", (0.2, 10, 4), P(5.5, 0, 2), WALL_SIDE, L, 0, shadow=False)
box("Room_Baseboard", (12, 0.1, 0.18), P(0, 3.88, 0.09), TRIM, L, 0, shadow=False)
box("Room_Crown", (12, 0.1, 0.12), P(0, 3.88, 3.3), TRIM, L, 0, shadow=False)
cyl("Room_Rug", 1.6, 0.02, P(2.2, 1.0, 0.01), RUG, L, verts=40, outline_t=0, shadow=False)
box("Room_WindowFrame", (1.9, 0.12, 1.6), P(0.6, 3.9, 1.8), TRIM, L, 0.02, shadow=False)
box("Room_WindowGlass", (1.6, 0.1, 1.3), P(0.6, 3.84, 1.8), WIN_NIGHT, L, 0, shadow=False)
box("Room_WindowBarV", (0.07, 0.08, 1.3), P(0.6, 3.79, 1.8), TRIM, L, 0, shadow=False)
box("Room_WindowBarH", (1.6, 0.08, 0.07), P(0.6, 3.79, 1.8), TRIM, L, 0, shadow=False)
for k in range(14):
    ball("Room_WindowSnowDot", 0.025, P(0.6 + random.uniform(-0.7, 0.7), 3.78, 1.8 + random.uniform(-0.55, 0.55)), flat("M_Snowflake", (1, 1, 1)), L, 0, shadow=False)
# picture frames + fireplace
for k, (px_, col) in enumerate(((-1.6, (0.35, 0.55, 0.8)), (3.9, (0.8, 0.55, 0.3)))):
    box(f"Room_PictureFrame_{k}", (0.8, 0.06, 0.6), P(px_, 3.88, 2.3), WOOD, L, 0.012, shadow=False)
    box(f"Room_Picture_{k}", (0.66, 0.05, 0.46), P(px_, 3.85, 2.3), toon(f"M_Picture_{k}", col), L, 0, shadow=False)
box("Fireplace_Body", (1.8, 0.5, 1.3), P(-0.9 - 0.4, 3.7, 0.65), STONE, L, 0.02, shadow=False)
box("Fireplace_Mantel", (2.1, 0.6, 0.12), P(-1.3, 3.65, 1.36), WOOD, L, 0.015, shadow=False)
box("Fireplace_Hole", (1.0, 0.1, 0.7), P(-1.3, 3.44, 0.45), COAL, L, 0, shadow=False)
for k in range(3):
    ball("Fireplace_Flame", 0.14 - k * 0.03, P(-1.3 + (k - 1) * 0.22, 3.38, 0.28 + 0.05 * (k % 2)), flat("M_Flame", (1, 0.55, 0.15)), L, 0, scale=(1, 1, 1.6), shadow=False)
for k in range(2):
    box("Stocking", (0.18, 0.06, 0.35), P(-1.8 + k * 0.9, 3.33, 1.12), ORN[0] if k == 0 else toon("M_StockingGreen", (0.15, 0.5, 0.25)), L, 0.01, shadow=False)
bpy.ops.object.light_add(type='POINT', location=P(-1.3, 3.0, 0.5)); fl = bpy.context.object
fl.name = "Fireplace_Light"; fl.data.energy = 60; fl.data.color = (1, 0.55, 0.2); move_to(fl, L)
# christmas tree
TX, TY = 2.6, 2.6
cyl("XTree_Trunk", 0.12, 0.4, P(TX, TY, 0.2), TRUNK, L, verts=10)
cyl("XTree_Pot", 0.35, 0.4, P(TX, TY, 0.2), ORN[0], L, verts=16, r2=0.28)
for k in range(4):
    cyl("XTree_Tier", 1.05 - k * 0.22, 0.9, P(TX, TY, 0.75 + k * 0.55), TREEG, L, verts=16, r2=0.05, outline_t=0.025)
for k in range(30):
    h = random.uniform(0.6, 2.4); rr = (1.0 - (h - 0.5) * 0.36) * 0.98; a = random.uniform(math.radians(200), math.radians(340))
    ball("XTree_Ornament", 0.07, P(TX + math.cos(a) * rr, TY + math.sin(a) * rr, h), random.choice(ORN), L, 0.008)
star("XTree_Star", 0.22, P(TX, TY - 0.05, 2.95), GOLD, L)
for k, (dx, dy, s, col) in enumerate([(-0.8, -0.6, 0.35, (0.2, 0.5, 0.9)), (0.7, -0.7, 0.3, (0.9, 0.8, 0.2)), (-0.1, -1.0, 0.25, (0.8, 0.2, 0.5))]):
    box(f"Present_{k}", (s * 1.2, s, s), P(TX + dx, TY + dy, s / 2), toon(f"M_Present_{k}", col), L, 0.012)
    box(f"Present_Ribbon_{k}", (0.05, s * 1.02, s * 1.02), P(TX + dx, TY + dy, s / 2), GOLD, L, 0)
# radio on a side table
RX, RY = -2.6 + 5.4, 3.2      # moved to the right of the window, away from the fireplace
RX = -3.6
box("Radio_Table", (1.0, 0.6, 0.06), P(RX, RY, 0.8), WOOD, L, 0.015)
for sx in (-0.42, 0.42):
    for sy in (-0.22, 0.22):
        box("Radio_TableLeg", (0.06, 0.06, 0.8), P(RX + sx, RY + sy, 0.4), WOOD, L, 0.01)
box("Radio_Body", (0.75, 0.38, 0.5), P(RX, RY, 1.08), toon_tex("M_RadioBody", "stripes", (0.55, 0.30, 0.15), (0.48, 0.25, 0.12), scale=25, plane="XZ", width=0.6), L, 0.02, bevel=0.08)
cyl("Radio_Grille", 0.15, 0.04, P(RX - 0.14, RY - 0.2, 1.1), toon_tex("M_Grille", "stripes", (0.85, 0.75, 0.55), (0.6, 0.5, 0.35), scale=60, plane="XZ", width=0.6), L, rot=(math.radians(90), 0, 0), outline_t=0.008)
cyl("Radio_Dial", 0.09, 0.04, P(RX + 0.2, RY - 0.2, 1.12), RADIO_GLOW, L, rot=(math.radians(90), 0, 0), outline_t=0.008)
for k in range(2):
    cyl("Radio_Knob", 0.035, 0.05, P(RX + 0.12 + k * 0.16, RY - 0.21, 0.92), GOLD, L, rot=(math.radians(90), 0, 0), outline_t=0.005)
for k in range(5):   # little music notes floating out of the radio during S3b
    n = ball("Radio_Note", 0.05, P(RX - 0.1 + k * 0.08, RY - 0.3, 1.3), GOLD, L, 0.006, shadow=False)
    st_ = box("Radio_NoteStem", (0.012, 0.012, 0.12), (0.045, 0, 0.06), GOLD, L, 0, shadow=False); st_.parent = n; st_.location = (0.045, 0, 0.06)
    f0 = 432 + k * 10
    for fr, z, dx in ((f0, 1.3, 0), (f0 + 40, 2.1, 0.25 * (1 if k % 2 else -1))):
        n.location = P(RX - 0.1 + k * 0.05 + dx, RY - 0.3, z); n.keyframe_insert("location", frame=fr)
    show_range(n, f0, f0 + 41)
bpy.ops.object.light_add(type='POINT', location=P(RX, RY - 0.6, 1.3))
rl = bpy.context.object; rl.name = "Radio_Glow"; rl.data.color = (1, 0.7, 0.35); rl.data.shadow_soft_size = 0.2; move_to(rl, L)
key_light(rl, ((1, 0), (430, 0), (431, 80), (491, 80), (492, 0)))
# staircase on the left; handrail on the wall side so it doesn't block the view
for i in range(9):
    box(f"Stairs_Step_{i}", (1.4, 0.36, 0.22 * (i + 1)), P(-4.2, -3.2 + i * 0.36, 0.11 * (i + 1)), WOOD, L, 0.015, shadow=False)
rail = box("Stairs_Rail", (0.08, 3.4, 0.08), P(-4.82, -1.75, 1.95), TRIM, L, 0.01, shadow=False)
rail.rotation_euler = (math.atan2(0.22, 0.36), 0, 0)

# ===================================================================== STUDIO / STAGE (x=600)
S = C("SET_Studio"); O = Vector((600, 0, 0))
box("Studio_Floor", (16, 10, 0.2), P(0, 0, -0.1), STAGE, S, 0)
box("Studio_Ceiling", (16, 10, 0.2), P(0, 0, 4.2), DARK, S, 0)
for k in range(34):
    cyl("Studio_CurtainFold", 0.25, 4.2, P(-8 + k * 0.48, 3.6 + (k % 2) * 0.12, 2.1), CURTAIN, S, verts=12, outline_t=0.012)
box("Studio_LeftWall", (0.2, 10, 4.2), P(-8, 0, 2.1), DARK, S, 0)
box("Studio_RightWall", (0.2, 10, 4.2), P(8, 0, 2.1), DARK, S, 0)
box("Studio_FrontWall", (16, 0.2, 4.2), P(0, -5, 2.1), DARK, S, 0)
box("Stage_Riser", (6, 2.4, 0.25), P(0, 0.2, 0.125), STAGE, S, 0.02)
def mic_stand(name, x, y, h, vintage=False, z0=0.0):
    cyl(name + "_Base", 0.18, 0.04, P(x, y, z0 + 0.02), DARK, S, outline_t=0.008)
    cyl(name + "_Pole", 0.02, h, P(x, y, z0 + h / 2), CHROME, S, verts=10, outline_t=0.005)
    if vintage:
        box(name + "_Head", (0.16, 0.1, 0.24), P(x, y, z0 + h + 0.1), CHROME, S, 0.008, bevel=0.05)
        box(name + "_Band", (0.17, 0.11, 0.04), P(x, y, z0 + h + 0.1), DARK, S, 0)
    else:
        cyl(name + "_Handle", 0.03, 0.18, P(x, y - 0.06, z0 + h + 0.05), DARK, S, verts=12, outline_t=0.005, rot=(math.radians(-30), 0, 0))
        ball(name + "_Head", 0.055, P(x, y - 0.12, z0 + h + 0.14), CHROME, S, 0.006)
mic_stand("JimmyMic", 6.0, -0.35, 1.05, vintage=True)
box("OnAir_Sign", (1.2, 0.1, 0.4), P(4.6, 3.3, 2.0), flat("M_OnAir", (0.95, 0.15, 0.1)), S, 0.02)
onair = make_text("OnAir_Text", "ON AIR", 0, 0, 60, (), coll_name="SET_Studio")
onair.parent = None; onair.location = P(4.6, 3.22, 2.0); onair.rotation_euler = (math.radians(90), 0, 0); onair.scale = (30, 30, 30)
bpy.ops.object.light_add(type='SPOT', location=P(6.0, -1.8, 3.9))
js = bpy.context.object; js.name = "Spot_Jimmy"; js.data.energy = 900; js.data.spot_size = math.radians(40)
js.data.color = (1, 0.92, 0.8); js.rotation_euler = look_at_rot(js.location, P(6.0, 0.2, 1.0)); move_to(js, S)
J5X = [-1.8, -0.9, 0.0, 0.9, 1.8]
t_michael = 947
t_bro = TE("brothers")                 # brothers appear right after the narrator says "and his brothers"
spot_on = {2: t_michael, 0: t_bro, 1: t_bro + 4, 3: t_bro + 8, 4: t_bro + 12}
for i, x in enumerate(J5X):
    mic_stand(f"J5Mic_{i}", x, -0.55, 0.75 if i == 2 else 1.3, z0=0.25)
    bpy.ops.object.light_add(type='SPOT', location=P(x, -1.4, 3.95))
    sp = bpy.context.object; sp.name = f"Spot_J5_{i}"; sp.data.spot_size = math.radians(28); sp.data.spot_blend = 0.3
    sp.data.color = (1, 0.9, 0.75); sp.rotation_euler = look_at_rot(sp.location, P(x, 0.2, 0.9)); move_to(sp, S)
    key_light(sp, ((1, 0), (spot_on[i] - 1, 0), (spot_on[i], 1200), (1100, 1200), (1101, 0)))

# ===================================================================== RECORD PLAYER DESK (x=700)
exec(open(r"F:\Working Folder\Nanay\blender\set_record_01.py", encoding="utf-8").read())

# ===================================================================== CHARACTERS
CH = C("CHARACTERS")
# Tommie Connor: adult songwriter outside the house, scribbling in a notebook
tommie = make_character("Tommie", loc=(0.6, 3.6, 0), hair="short", shirt=(0.30, 0.22, 0.16), pants=(0.22, 0.22, 0.28),
                        shoes=(0.1, 0.08, 0.06), hair_color=(0.2, 0.14, 0.1), height=1.08)
tommie.rotation_euler[2] = math.radians(-20)
scarf = box("Tommie_Scarf", (0.3, 0.26, 0.08), (0, 0, 1.36), ORN[0], CH, 0.01, bevel=0.03); scarf.parent = tommie; scarf.location = (0, 0, 1.36)
hat = cyl("Tommie_HatBrim", 0.3, 0.03, (0, 0, 0), DARK, CH, outline_t=0.01); hat.parent = bpy.data.objects["Tommie_Head"]; hat.location = (0, 0.02, 0.17)
hat2 = cyl("Tommie_HatTop", 0.2, 0.16, (0, 0, 0), DARK, CH, outline_t=0.01); hat2.parent = hat; hat2.location = (0, 0, 0.08)
nb = box("Tommie_Notebook", (0.22, 0.03, 0.28), (0, 0, 0), NOTEBOOK, CH, 0.006); nb.parent = bpy.data.objects["Tommie_Hand_L"]; nb.location = (-0.02, -0.08, 0.05)
pen = box("Tommie_Pencil", (0.015, 0.015, 0.16), (0, 0, 0), toon("M_Pencil", (1, 0.8, 0.1)), CH, 0.003); pen.parent = bpy.data.objects["Tommie_Hand_R"]; pen.location = (0, -0.05, 0.05)
arm_pose(tommie, "L", 188, 25, fwd_deg=-60)
for fr in range(188, 361, 12):    # scribbling
    arm_pose(tommie, "R", fr, 20 + (8 if (fr // 12) % 2 else 0), fwd_deg=-55)
set_expression(tommie, "neutral", 188); set_expression(tommie, "happy", 262); set_expression(tommie, "smug", T("cheeky"))

jimmy = make_character("Jimmy", loc=(606.0, 0.15, 0), hair="side_part", shirt=(0.20, 0.30, 0.55), pants=(0.25, 0.25, 0.3),
                       shoes=(0.1, 0.08, 0.06), hair_color=(0.75, 0.45, 0.2), height=0.92)
bow = box("Jimmy_BowTie", (0.14, 0.04, 0.06), (0, 0, 0), ORN[0], CH, 0.006, bevel=0.015); bow.parent = jimmy; bow.location = (0, -0.16, 1.3)
talk(jimmy, 363, 427)
kid = make_character("SongKid", loc=(495.8, -1.25, 1.32), hair="short", shirt=(0.35, 0.55, 0.9), pants=(0.35, 0.55, 0.9),
                     shoes=(0.9, 0.9, 0.95), hair_color=(0.35, 0.2, 0.1), height=0.72)
kid.rotation_euler[2] = math.radians(120)
set_expression(kid, "neutral", 492); set_expression(kid, "shocked", 588)
mom = make_character("Mom", loc=(501.9, 1.5, 0), hair="bun", shirt=(0.85, 0.35, 0.55), pants=(0.85, 0.35, 0.55),
                     shoes=(0.6, 0.1, 0.2), hair_color=(0.3, 0.15, 0.08), height=0.95)
santa = make_character("SantaDad", loc=(502.75, 1.5, 0), hair="santa", shirt=(0.85, 0.08, 0.08), pants=(0.85, 0.08, 0.08),
                       shoes=(0.08, 0.06, 0.06), height=1.0)
belt = box("SantaDad_Belt", (0.42, 0.32, 0.07), (0, 0, 0), COAL, CH, 0.008); belt.parent = santa; belt.location = (0, 0, 0.88)
for ch_, ang in ((mom, 90), (santa, -90)):
    ch_.rotation_euler = (math.radians(6), 0, math.radians(ang)); ch_.keyframe_insert("rotation_euler", frame=1)
    ch_.keyframe_insert("rotation_euler", frame=847)
    ch_.rotation_euler = (0, 0, math.radians(ang * 0.35)); ch_.keyframe_insert("rotation_euler", frame=848)
    set_interp(ch_, "rotation_euler")
set_expression(mom, "happy", 1); set_expression(santa, "happy", 1); set_expression(santa, "wink", T("costume"))
head = bpy.data.objects["SantaDad_Head"]
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1)
dh = bpy.context.object; dh.name = "SantaDad_RealHair"; dh.scale = (0.255, 0.24, 0.22)
ink(dh, toon("M_SantaDad_RealHair", (0.25, 0.15, 0.08)), 0.022); dh.parent = head; dh.location = (0, 0.06, 0.07); move_to(dh, CH)
for fr, hide in ((1, True), (862, False)):
    dh.hide_render = hide; dh.keyframe_insert("hide_render", frame=fr)
set_interp(dh, "hide_render")
for nm in ("SantaDad_SantaHat", "SantaDad_SantaHatBand", "SantaDad_SantaPom", "SantaDad_SantaBeard"):
    o = bpy.data.objects[nm]; base = o.location.copy()
    o.keyframe_insert("location", frame=850)
    o.location = base + Vector((0, -0.05, 0.9 if "Beard" not in nm else 0.6)); o.keyframe_insert("location", frame=872)
    o.hide_render = False; o.keyframe_insert("hide_render", frame=871)
    o.hide_render = True; o.keyframe_insert("hide_render", frame=872)
    set_interp(o, "hide_render")
# church: Jimmy and the priest face each other (3/4 to camera so both faces read)
jimmy2 = make_character("Jimmy_Church", loc=(15.2, 22.3, 0), hair="side_part", shirt=(0.20, 0.30, 0.55), pants=(0.25, 0.25, 0.3),
                        shoes=(0.1, 0.08, 0.06), hair_color=(0.75, 0.45, 0.2), height=0.92)
bow2 = box("Jimmy_Church_BowTie", (0.14, 0.04, 0.06), (0, 0, 0), ORN[0], CH, 0.006, bevel=0.015); bow2.parent = jimmy2; bow2.location = (0, -0.16, 1.3)
priest = make_character("Priest", loc=(16.8, 22.3, 0), hair="short", shirt=(0.08, 0.08, 0.1), pants=(0.08, 0.08, 0.1),
                        shoes=(0.05, 0.05, 0.05), hair_color=(0.6, 0.6, 0.6), height=1.05)
collar = box("Priest_Collar", (0.12, 0.03, 0.05), (0, 0, 0), flat("M_CollarWhite", (1, 1, 1)), CH, 0.004); collar.parent = priest; collar.location = (0, -0.17, 1.33)
jimmy2.rotation_euler[2] = math.radians(55); priest.rotation_euler[2] = math.radians(-55)
set_expression(priest, "angry", 656); set_expression(jimmy2, "sad", 656)
t_exp = T("Jimmy", 2)
talk(jimmy2, t_exp, 846, "shocked", "happy", 6)
for fr, up in ((t_exp - 1, 0), (t_exp + 6, 55), (t_exp + 20, 35), (t_exp + 32, 60), (846, 40)):
    arm_pose(jimmy2, "R", fr, up, fwd_deg=-40)
set_expression(priest, "neutral", 830)
# the Jackson 5 on a riser; Michael (smallest) in the middle
J5_COL = [(0.95, 0.65, 0.1), (0.95, 0.65, 0.1), (0.95, 0.45, 0.6), (0.95, 0.65, 0.1), (0.95, 0.65, 0.1)]
heights = [1.0, 0.98, 0.74, 0.96, 0.93]
j5 = []
for i, x in enumerate(J5X):
    ch_ = make_character(f"J5_{i}", loc=(600 + x, 0.0, 0.25), hair="afro", skin=(0.55, 0.36, 0.24), shirt=J5_COL[i],
                         pants=(0.3, 0.2, 0.5), shoes=(0.95, 0.95, 0.95), hair_color=(0.08, 0.05, 0.04), height=heights[i])
    set_expression(ch_, "neutral", 1); set_expression(ch_, "happy", spot_on[i])
    j5.append(ch_)
talk(j5[2], T("Michael", 2), 1100)
for i in (0, 1, 3, 4): talk(j5[i], spot_on[i] + 6, 1100, "happy", "shocked", 7)

# ===================================================================== CAMERA (one camera, hard cuts)
cam.animation_data_clear()
# S1 / S8: the same slow push-in toward the record; S8 ends one step before S1 begins -> seamless loop
cam_shot(cam, 1, 187, tuple(REC_P0), REC_TGT, tuple(REC_P0 + REC_D * REC_STEP * 186), REC_TGT)
cam_shot(cam, 1101, END, tuple(REC_P0 - REC_D * REC_STEP * (END - 1101 + 1)), REC_TGT, tuple(REC_P0 - REC_D * REC_STEP), REC_TGT)
cam_shot(cam, 188, 360, (0.0, -12, 2.6), (0.3, 8, 1.8), (0.0, 0.2, 1.8), (0.55, 3.6, 1.45))
cam_shot(cam, 361, 427, (605.0, -3.2, 1.6), (606.0, 0.1, 1.35), (605.4, -2.4, 1.55), (606.0, 0.1, 1.35))
cam_shot(cam, 428, 491, (496.4, 0.5, 1.45), (496.4, 3.2, 1.1), (496.4, 1.1, 1.35), (496.4, 3.2, 1.1))
cam_shot(cam, 492, 586, (495.3, -1.9, 2.85), (502.3, 1.6, 1.4), (495.35, -1.7, 2.8), (502.3, 1.6, 1.45))
cam_shot(cam, 587, 655, (496.3, -0.55, 2.6), (495.8, -1.25, 2.45), (496.25, -0.65, 2.55), (495.8, -1.25, 2.45))
cam_shot(cam, 656, 847, (13.6, 13.0, 1.8), (16.0, 24.0, 4.2), (15.95, 17.4, 1.5), (16.0, 22.3, 1.45))
cam_shot(cam, 848, 946, (502.6, -1.4, 1.75), (502.6, 1.5, 1.6), (502.6, -1.0, 1.72), (502.6, 1.5, 1.6))
cam_shot(cam, 947, t_bro - 1, (600.0, -2.3, 1.55), (600, 0, 1.42), (600.0, -1.9, 1.5), (600, 0, 1.4))   # Michael alone
cam_shot(cam, t_bro, 1100, (600.0, -2.6, 1.4), (600, 0, 1.05), (600.0, -4.4, 1.75), (600, 0, 1.15))      # brothers revealed

# ===================================================================== SKY moods per shot
for fr, preset in ((1, "cozy"), (188, "sunset"), (361, "cozy"), (656, "storm"), (848, "cozy"), (947, "night"), (1101, "cozy")):
    set_sky(preset, fr)
set_interp(sc.world.node_tree, "nodes")

# ===================================================================== HUD: year counter + labels + captions
year = bpy.data.objects["HUD_Year"]
year.animation_data_clear()
for fr, v in ((1, 2026), (146, 2026), (187, 1952), (949, 1952), (983, 1970), (1100, 1970), (1101, 1970), (1116, 2026), (END, 2026)):
    key_counter(year, v, fr)
set_interp(year, '["counter_value"]', 'BEZIER')
for fc in all_fcurves(year):
    for k in fc.keyframe_points:
        if int(k.co.x) in (1100,): k.interpolation = 'CONSTANT'
register_counter_handler()

label("LBL_Tommie", "TOMMIE CONNOR", T("Tommie"), 361, y=560, size=96, hl=("CONNOR",))
label("LBL_TommieSub", "SONGWRITER", T("Tommie") + 4, 361, y=650, size=52)
label("LBL_Jimmy", "JIMMY BOYD, AGE 13", 366, 428, y=560, size=84, hl=("13",))
label("LBL_Number1", "#1", T("number"), 492, y=600, size=300, hl=("#1",))
label("LBL_Question", "?", T("isn't"), 656, y=560, size=300, hl=("?",))
label("LBL_Scandal", "SCANDAL?", T("condemned"), 848, y=560, size=130, hl=("SCANDAL?",), title=True)
label("LBL_Dad", "IT WAS DAD!", TE("Dad", 2), 947, y=560, size=120, hl=("DAD!",))
label("LBL_Michael", "MICHAEL, AGE 12", T("Michael", 2), t_bro, y=560, size=96, hl=("12",))
label("LBL_J5", "THE JACKSON 5", t_bro + 4, 1101, y=560, size=100, hl=("5",))
label("LBL_End", "JIMMY OR MICHAEL?", T("who", 3), END - 10, y=560, size=96, hl=("MICHAEL?",), title=True)

# album cover card on "a classic all over again"
bpy.ops.mesh.primitive_plane_add(size=1)
card = bpy.context.object; card.name = "AlbumCover_Card"; card.data.materials.append(COVER); move_to(card, C("HUD_CAPTIONS"))
ui_place(card, 780, 960); cam_, Dd, W, H = _cam_frame(); s = 330 / 1920 * H; card.scale = (s, s, 1)
card.rotation_euler = (0, 0, math.radians(-6))
bpy.ops.mesh.primitive_plane_add(size=1)
cb = bpy.context.object; cb.name = "AlbumCover_CardBorder"; cb.data.materials.append(flat("M_UI_White", (1, 1, 1)))
move_to(cb, C("HUD_CAPTIONS")); cb.parent = card; cb.location = (0, 0, -0.001); cb.scale = (1.06, 1.06, 1); cb.visible_shadow = False
_show_between(card, T("classic"), 1101)

# word-by-word captions (1-2 words), sized to fit
for n, (a, b, txt, hl) in enumerate(caption_chunks()):
    size = min(92, int(980 / (0.78 * max(len(txt), 4))))
    t = make_text(f"CAP_{n:03d}", txt.upper(), 540, 1330, size, [h.upper() for h in hl])
    _show_between(t, a, b)

# ===================================================================== AUDIO in the timeline
se = sc.sequence_editor_create()
strips = se.strips if hasattr(se, "strips") else se.sequences
snd = strips.new_sound("Voiceover", r"F:\Working Folder\Nanay\audio\01_voiceover.mp3", 1, 1)
sc.render.ffmpeg.audio_codec = 'AAC'

sc.frame_set(1)
