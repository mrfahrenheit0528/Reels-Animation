"""
reel_tools.py — helpers for the cartoon reel style (outlined toon shading + 2D faces).

Run inside Blender:  exec(open(r"F:\\Working Folder\\Nanay\\blender\\reel_tools.py").read())
Everything here is safe to re-run: materials, groups and fonts are reused if they already exist.
"""
import bpy, math
from mathutils import Vector

FONT_CAPTION = r"C:\Windows\Fonts\ariblk.ttf"     # bold sans (Arial Black) for captions
FONT_TITLE   = r"C:\Windows\Fonts\georgiab.ttf"   # bold serif for title / ending text

# ----------------------------------------------------------------- utilities
def coll(name):
    sc = bpy.context.scene
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in [x.name for x in sc.collection.children_recursive]:
        sc.collection.children.link(c)
    return c

def move_to(o, c):
    for uc in list(o.users_collection): uc.objects.unlink(o)
    c.objects.link(o)

def apply_scale(o):
    me = o.data
    if o.type == 'MESH' and me.users == 1:
        from mathutils import Matrix
        me.transform(Matrix.Diagonal((*o.scale, 1.0)))
        o.scale = (1, 1, 1)

def smooth(o, on=True):
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = on

def font(path):
    for f in bpy.data.fonts:
        if f.filepath and bpy.path.abspath(f.filepath).lower() == path.lower(): return f
    return bpy.data.fonts.load(path)

# ----------------------------------------------------------------- materials
def toon_group():
    g = bpy.data.node_groups.get("ToonShade")
    if g: return g
    g = bpy.data.node_groups.new("ToonShade", "ShaderNodeTree")
    g.interface.new_socket("Color", in_out='INPUT', socket_type='NodeSocketColor').default_value = (0.8, 0.8, 0.8, 1)
    s = g.interface.new_socket("Shadow", in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 0.62
    g.interface.new_socket("Shader", in_out='OUTPUT', socket_type='NodeSocketShader')
    n, L = g.nodes, g.links
    gi = n.new("NodeGroupInput"); go = n.new("NodeGroupOutput")
    dif = n.new("ShaderNodeBsdfDiffuse"); dif.inputs[0].default_value = (1, 1, 1, 1)
    s2r = n.new("ShaderNodeShaderToRGB")
    bw = n.new("ShaderNodeRGBToBW")
    # step: lit (>= threshold) -> 1.0, shadow -> Shadow value
    gt = n.new("ShaderNodeMath"); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.6; gt.name = "Threshold"
    mix = n.new("ShaderNodeMix"); mix.data_type = 'FLOAT'
    mul = n.new("ShaderNodeMix"); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1.0
    em = n.new("ShaderNodeEmission")
    L.new(dif.outputs[0], s2r.inputs[0]); L.new(s2r.outputs[0], bw.inputs[0]); L.new(bw.outputs[0], gt.inputs[0])
    L.new(gt.outputs[0], mix.inputs[0]); L.new(gi.outputs["Shadow"], mix.inputs[2]); mix.inputs[3].default_value = 1.0
    L.new(gi.outputs["Color"], mul.inputs[6])
    L.new(mix.outputs[0], mul.inputs[7])
    L.new(mul.outputs[2], em.inputs[0]); L.new(em.outputs[0], go.inputs[0])
    return g

def toon(name, color, shadow=0.62):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    gn = nt.nodes.new("ShaderNodeGroup"); gn.node_tree = toon_group()
    gn.inputs["Color"].default_value = (*color, 1); gn.inputs["Shadow"].default_value = shadow
    out = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(gn.outputs[0], out.inputs[0])
    m.diffuse_color = (*color, 1)
    return m

def toon_tex(name, kind, c1, c2, scale=1.0, shadow=0.65, plane="XZ", **kw):
    """Toon material with a simple procedural pattern.
    kind: 'brick' | 'planks' | 'stripes' | 'siding' | 'shingles' | 'speckle'
    plane: which object-space plane the pattern lies in for 2D patterns ('XY', 'XZ', 'YZ')."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = {"XY": (0, 0, 0), "XZ": (math.radians(90), 0, 0), "YZ": (math.radians(90), 0, math.radians(90))}[plane]
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    gn = nt.nodes.new("ShaderNodeGroup"); gn.node_tree = toon_group(); gn.inputs["Shadow"].default_value = shadow
    out = nt.nodes.new("ShaderNodeOutputMaterial"); L.new(gn.outputs[0], out.inputs[0])
    C1, C2 = (*c1, 1), (*c2, 1)
    if kind in ("brick", "planks", "shingles"):
        b = nt.nodes.new("ShaderNodeTexBrick")
        b.inputs["Color1"].default_value = C1
        b.inputs["Color2"].default_value = tuple(min(1, v * 0.88) for v in c1) + (1,)
        b.inputs["Mortar"].default_value = C2
        b.inputs["Scale"].default_value = scale
        if kind == "brick":
            b.inputs["Mortar Size"].default_value = 0.025; b.inputs["Brick Width"].default_value = 0.5; b.inputs["Row Height"].default_value = 0.2
        elif kind == "planks":
            b.inputs["Mortar Size"].default_value = 0.008; b.inputs["Brick Width"].default_value = 2.4; b.inputs["Row Height"].default_value = 0.22
            b.offset = 0.37
        else:
            b.inputs["Mortar Size"].default_value = 0.03; b.inputs["Brick Width"].default_value = 0.4; b.inputs["Row Height"].default_value = 0.18
        b.inputs["Bias"].default_value = 0.0
        L.new(mp.outputs[0], b.inputs["Vector"]); L.new(b.outputs["Color"], gn.inputs["Color"])
    elif kind in ("stripes", "siding"):
        w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = 'BANDS'
        w.bands_direction = 'X' if kind == "stripes" else 'Y'
        w.inputs["Scale"].default_value = scale; w.inputs["Distortion"].default_value = 0
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = 'CONSTANT'
        r.color_ramp.elements[0].color = C1; r.color_ramp.elements[1].position = kw.get("width", 0.8); r.color_ramp.elements[1].color = C2
        L.new(mp.outputs[0], w.inputs["Vector"]); L.new(w.outputs["Fac"], r.inputs[0]); L.new(r.outputs[0], gn.inputs["Color"])
    else:  # speckle
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = 'CONSTANT'
        r.color_ramp.elements[0].color = C1; r.color_ramp.elements[1].position = kw.get("width", 0.62); r.color_ramp.elements[1].color = C2
        L.new(tc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], r.inputs[0]); L.new(r.outputs[0], gn.inputs["Color"])
    m.diffuse_color = C1
    return m

def flat(name, color):
    """Unlit flat color (faces, UI, text)."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*color, 1)
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
    m.diffuse_color = (*color, 1)
    return m

def outline_mat():
    m = bpy.data.materials.get("M_Outline")
    if m: return m
    m = flat("M_Outline", (0.04, 0.03, 0.06))
    m.use_backface_culling = True
    fix_outline_shadow(m)
    return m

def fix_outline_shadow(m):
    """The outline shell must not cast shadows onto the object it wraps."""
    nt = m.node_tree
    if any(n.type == 'LIGHT_PATH' for n in nt.nodes): return
    em = [n for n in nt.nodes if n.type == 'EMISSION'][0]
    out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    lp = nt.nodes.new("ShaderNodeLightPath"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Shadow Ray"], mx.inputs[0])
    nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.use_transparent_shadow = True

def outline(o, thickness=0.025):
    """Inverted-hull outline: a flipped solidify shell drawn in black, back faces culled."""
    if o.type != 'MESH': return
    om = outline_mat()
    if om.name not in [s.material.name for s in o.material_slots if s.material]:
        o.data.materials.append(om)
    idx = [i for i, s in enumerate(o.material_slots) if s.material == om][0]
    md = o.modifiers.get("Outline") or o.modifiers.new("Outline", 'SOLIDIFY')
    md.thickness = thickness; md.offset = 1.0
    md.use_flip_normals = True; md.use_rim = False; md.use_even_offset = True
    md.material_offset = idx
    md.show_in_editmode = False

def ink(o, mat, thick=0.025, smooth_shade=True):
    o.data.materials.clear(); o.data.materials.append(mat)
    apply_scale(o); smooth(o, smooth_shade); outline(o, thick)
    o.visible_shadow = True
    return o

# ----------------------------------------------------------------- sky presets
SKIES = {
    "day":     ((0.70, 0.86, 1.00), (0.18, 0.45, 0.95)),
    "sunset":  ((1.00, 0.62, 0.38), (0.42, 0.20, 0.45)),
    "storm":   ((0.55, 0.45, 0.85), (0.25, 0.18, 0.55)),
    "night":   ((0.12, 0.18, 0.45), (0.03, 0.05, 0.18)),
    "dawn":    ((1.00, 0.80, 0.85), (0.80, 0.55, 0.85)),
    "cozy":    ((1.00, 0.78, 0.50), (0.55, 0.30, 0.20)),
}
def set_sky(preset, frame=None):
    w = bpy.context.scene.world
    ramp = [n for n in w.node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp
    lo, hi = SKIES[preset]
    ramp.elements[0].color = (*lo, 1); ramp.elements[1].color = (*hi, 1)
    if frame is not None:
        for e in ramp.elements: e.keyframe_insert("color", frame=frame)

# ----------------------------------------------------------------- characters
EXPRESSIONS = {"neutral": 0, "happy": 1, "shocked": 2, "angry": 3, "wink": 4, "sad": 5, "smug": 6}

def _vis_driver(o, root, shown):
    """Show object only when root['expression'] is in `shown`."""
    cond = " or ".join(f"e=={v}" for v in shown)
    for prop in ("hide_render", "hide_viewport"):
        o.driver_remove(prop)
        fc = o.driver_add(prop); d = fc.driver; d.type = 'SCRIPTED'
        v = d.variables.new(); v.name = "e"; v.type = 'SINGLE_PROP'
        v.targets[0].id_type = 'OBJECT'; v.targets[0].id = root; v.targets[0].data_path = '["expression"]'
        d.expression = f"not ({cond})"

def _disc(name, r, depth, mat, loc, parent, rot=(math.radians(90), 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=r, depth=depth)
    o = bpy.context.object; o.name = name; o.data.materials.append(mat)
    o.scale = scale; apply_scale(o)
    o.parent = parent; o.location = loc; o.rotation_euler = rot
    o.visible_shadow = False
    return o

def _arc(name, radius, start, end, width, mat, loc, parent, flip=False, rot_y=0.0, curv=0.24):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = width; cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); N = 10; sp.points.add(N - 1)
    for i in range(N):
        a = math.radians(start + (end - start) * i / (N - 1))
        x = math.cos(a) * radius
        z = math.sin(a) * radius * (-1 if flip else 1)
        y = (x * x + z * z) / (2 * curv)          # bend back to follow the round head
        sp.points[i].co = (x, y, z, 1)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    cu.materials.append(mat)
    o.parent = parent; o.location = loc; o.rotation_euler = (0, rot_y, 0)
    o.visible_shadow = False
    return o

def make_character(name, loc=(0, 0, 0), skin=(0.98, 0.72, 0.55), shirt=(0.95, 0.65, 0.1),
                   pants=(0.15, 0.3, 0.75), shoes=(0.85, 0.1, 0.1), hair="bun",
                   hair_color=(0.08, 0.06, 0.06), height=1.0, extra=None):
    """Simple cartoon figure (pill body, big round head, 2D face).
    hair: 'bun' | 'side_part' | 'afro' | 'short' | 'none' | 'santa'
    Expressions: set root['expression'] (and keyframe it): see EXPRESSIONS."""
    C = coll("CHARACTERS")
    root = bpy.data.objects.new(name, None); C.objects.link(root)
    root.empty_display_type = 'PLAIN_AXES'; root.location = loc; root.scale = (height,) * 3
    root["expression"] = 0
    ui = root.id_properties_ui("expression"); ui.update(min=0, max=6, description=str(EXPRESSIONS))
    T = 0.022
    M = lambda part, col: toon(f"M_{name}_{part}", col)
    parts = []

    def mesh(kind, nm, mat, loc_, size, par=root, verts=20):
        if kind == "sphere": bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1)
        elif kind == "cyl":  bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=1, depth=2)
        elif kind == "cone": bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=1, radius2=0, depth=2)
        o = bpy.context.object; o.name = f"{name}_{nm}"; o.scale = size
        if kind == "cyl":   # rounded edges like soft toy figures
            apply_scale(o)
            bv = o.modifiers.new("Round", 'BEVEL'); bv.width = min(size[0], size[2]) * 0.45
            bv.segments = 4; bv.limit_method = 'ANGLE'
        ink(o, mat, T); o.parent = par; o.location = loc_
        move_to(o, C); parts.append(o); return o

    # body
    mesh("cyl", "Torso", M("Shirt", shirt), (0, 0, 1.05), (0.2, 0.15, 0.27))
    mesh("sphere", "Hips", M("Pants", pants), (0, 0, 0.8), (0.2, 0.15, 0.1))
    # legs: pivots at hips so they can swing
    for side, x in (("L", 0.095), ("R", -0.095)):
        piv = bpy.data.objects.new(f"{name}_Leg_{side}", None); C.objects.link(piv)
        piv.parent = root; piv.location = (x, 0, 0.8); piv.empty_display_size = 0.08
        mesh("cyl", f"Leg_{side}_Mesh", M("Pants", pants), (0, 0, -0.36), (0.075, 0.075, 0.36), par=piv)
        mesh("cyl", f"Shoe_{side}", M("Shoes", shoes), (0, -0.05, -0.75), (0.08, 0.13, 0.05), par=piv)
    # arms: pivots at shoulders
    for side, x in (("L", 0.25), ("R", -0.25)):
        piv = bpy.data.objects.new(f"{name}_Arm_{side}", None); C.objects.link(piv)
        piv.parent = root; piv.location = (x, 0, 1.28); piv.empty_display_size = 0.08
        piv.rotation_euler = (0, math.radians(-8 if side == "L" else 8), 0)
        mesh("cyl", f"Arm_{side}_Mesh", M("Shirt", shirt), (0, 0, -0.25), (0.06, 0.06, 0.25), par=piv)
        mesh("sphere", f"Hand_{side}", M("Skin", skin), (0, 0, -0.55), (0.075, 0.075, 0.075), par=piv)
    # head
    neck = mesh("cyl", "Neck", M("Skin", skin), (0, 0, 1.36), (0.06, 0.06, 0.05))
    head = mesh("sphere", "Head", M("Skin", skin), (0, 0, 1.62), (0.24, 0.24, 0.24))
    HR = 0.24

    # hair
    hc = M("Hair", hair_color)
    if hair in ("bun", "side_part", "short", "afro"):
        mesh("sphere", "HairCap", hc, (0, 0.06, 0.07), (0.255, 0.24, 0.22), par=head)
    if hair == "bun":
        mesh("sphere", "HairBun", hc, (0, 0.05, 0.27), (0.1, 0.1, 0.1), par=head)
    elif hair == "side_part":
        t = mesh("sphere", "HairTuft", hc, (0.07, -0.13, 0.17), (0.17, 0.09, 0.06), par=head)
        t.rotation_euler = (0, math.radians(-15), 0)
    elif hair == "afro":
        mesh("sphere", "Afro", hc, (0, 0.11, 0.12), (0.36, 0.28, 0.32), par=head)
    elif hair == "santa":
        red, white = M("SantaRed", (0.85, 0.08, 0.08)), M("White", (0.97, 0.97, 0.97))
        hat = mesh("cone", "SantaHat", red, (0, 0.02, 0.3), (0.2, 0.2, 0.2), par=head)
        hat.rotation_euler = (math.radians(-15), 0, 0)
        mesh("cyl", "SantaHatBand", white, (0, 0.0, 0.14), (0.25, 0.25, 0.04), par=head)
        mesh("sphere", "SantaPom", white, (0, 0.08, 0.5), (0.06, 0.06, 0.06), par=head)
        b = mesh("sphere", "SantaBeard", white, (0, -0.1, -0.16), (0.2, 0.12, 0.17), par=head)

    # ---- 2D face (unlit, no outline) parented to head; head faces -Y
    W, K, P = flat("M_FaceWhite", (1, 1, 1)), flat("M_FaceInk", (0.05, 0.03, 0.04)), flat("M_FaceBlush", (1, 0.55, 0.6))
    MO = flat("M_FaceMouth", (0.45, 0.07, 0.08))
    fy = -HR * 0.93
    def on_face(x, z):  # point on the head sphere surface (local), slightly in front
        y = -math.sqrt(max(HR**2 - x**2 - z**2, 0)) - 0.004
        return (x, y, z)
    face = []
    ALL = list(EXPRESSIONS.values())
    for side, x in (("L", 0.085), ("R", -0.085)):
        # open eye: white + pupil
        ew = _disc(f"{name}_Eye_{side}", 0.048, 0.004, W, on_face(x, 0.03), head, scale=(1, 1.25, 1))
        ew.rotation_euler = (math.radians(90), 0, math.atan2(x, HR) * -1)
        pu = _disc(f"{name}_Pupil_{side}", 0.024, 0.004, K, (0, 0, 0.003), ew, rot=(0, 0, 0))
        shown = [0, 1, 2, 3, 5, 6] if side == "R" else ALL
        _vis_driver(ew, root, shown); _vis_driver(pu, root, shown); face += [ew, pu]
        # closed / wink arc
        wk = _arc(f"{name}_EyeClosed_{side}", 0.04, 20, 160, 0.008, K, on_face(x, 0.02), head)
        _vis_driver(wk, root, [4] if side == "R" else []); face.append(wk)
        # brows: angry (tilted in), shocked (raised), sad (tilted out)
        for tag, zz, ang, show in (("Angry", 0.105, 22, [3]), ("Up", 0.13, 0, [2]), ("Sad", 0.105, -18, [5])):
            br = _disc(f"{name}_Brow{tag}_{side}", 0.045, 0.004, K, on_face(x, zz), head, scale=(1, 0.25, 1))
            br.rotation_euler = (math.radians(90), math.radians(ang if side == "L" else -ang), 0)
            _vis_driver(br, root, show); face.append(br)
        # blush
        bl = _disc(f"{name}_Blush_{side}", 0.032, 0.003, P, on_face(x * 1.6, -0.05), head, scale=(1, 0.6, 1))
        bl.rotation_euler = (math.radians(90), 0, math.atan2(x * 1.6, HR) * -1); face.append(bl)
    # mouths
    m_neu = _disc(f"{name}_Mouth_Neutral", 0.035, 0.004, K, on_face(0, -0.08), head, scale=(1, 0.18, 1)); _vis_driver(m_neu, root, [0, 3])
    m_hap = _arc(f"{name}_Mouth_Smile", 0.05, 200, 340, 0.009, K, on_face(0, -0.06), head); _vis_driver(m_hap, root, [1, 4])
    m_o   = _disc(f"{name}_Mouth_O", 0.035, 0.004, MO, on_face(0, -0.1), head, scale=(1, 1.3, 1)); _vis_driver(m_o, root, [2])
    m_sad = _arc(f"{name}_Mouth_Frown", 0.045, 20, 160, 0.009, K, on_face(0, -0.12), head); _vis_driver(m_sad, root, [5])
    m_smg = _arc(f"{name}_Mouth_Smug", 0.045, 230, 330, 0.009, K, on_face(0.03, -0.07), head, rot_y=math.radians(12)); _vis_driver(m_smg, root, [6])
    face += [m_neu, m_hap, m_o, m_sad, m_smg]
    for f in face:
        move_to(f, C)
        for ch in f.children: move_to(ch, C)
    root.location = loc
    return root

def all_fcurves(idblock):
    ad = getattr(idblock, "animation_data", None)
    act = ad.action if ad else None
    if act is None: return []
    if hasattr(act, "fcurves"): return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in strip.channelbags: out += list(cb.fcurves)
    return out

def set_interp(idblock, data_path_prefix, interp='CONSTANT'):
    for fc in all_fcurves(idblock):
        if fc.data_path.startswith(data_path_prefix):
            for k in fc.keyframe_points: k.interpolation = interp

def set_expression(root, expr, frame=None):
    root["expression"] = EXPRESSIONS[expr] if isinstance(expr, str) else expr
    if frame is not None:
        root.keyframe_insert('["expression"]', frame=frame)
        set_interp(root, '["expression"]')

def talk(root, start, end, a="shocked", b="happy", every=5):
    """Simple lip-flap for singing/talking: alternate two expressions."""
    f, i = start, 0
    while f < end:
        set_expression(root, a if i % 2 == 0 else b, f); f += every; i += 1

def show_range(root, f_in, f_out):
    """Keyframe visibility of an object and all its descendants (visible from f_in to f_out-1)."""
    for ob in [root] + list(root.children_recursive):
        for f, hide in ((f_in - 1, True), (f_in, False), (f_out, True)):
            if f < 0: continue
            ob.hide_render = hide; ob.keyframe_insert("hide_render", frame=f)
        set_interp(ob, "hide_render")

def look_at_rot(frm, to):
    d = Vector(to) - Vector(frm)
    return d.to_track_quat('-Z', 'Y').to_euler()

def cam_shot(cam, a, b, frm_a, to_a, frm_b=None, to_b=None):
    """Camera move for one shot from frame a to b (inclusive) with a hard cut afterwards."""
    frm_b = frm_b or frm_a; to_b = to_b or to_a
    for f, frm, to in ((a, frm_a, to_a), (b, frm_b, to_b)):
        cam.location = frm; cam.rotation_euler = look_at_rot(frm, to)
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    for fc in all_fcurves(cam):
        for k in fc.keyframe_points:
            if int(k.co.x) == b: k.interpolation = 'CONSTANT'
            elif int(k.co.x) == a: k.interpolation = 'BEZIER'; k.easing = 'AUTO'

# ----------------------------------------------------------------- captions
def caption_materials():
    return flat("M_UI_White", (1, 1, 1)), flat("M_UI_Yellow", (1.0, 0.78, 0.1)), flat("M_UI_Black", (0, 0, 0))

def _cam_frame():
    cam = bpy.context.scene.camera
    cam.data.clip_start = min(cam.data.clip_start, 0.02)
    # on-screen text sits 0.2 m in front of the lens so close-up props never hide it
    D = 0.2; H = 36 / cam.data.lens * D  # sensor_fit AUTO -> 36mm on the long (vertical) side
    W = H * 1080 / 1920
    return cam, D, W, H

def ui_place(o, x_px, y_px, z_off=0.0):
    cam, D, W, H = _cam_frame()
    o.parent = cam; o.matrix_parent_inverse.identity()
    o.location = ((x_px / 1080 - 0.5) * W, (0.5 - y_px / 1920) * H, -D + z_off)
    o.rotation_euler = (0, 0, 0); o.visible_shadow = False

def make_text(name, body, x_px, y_px, size_px, highlight=(), font_path=FONT_CAPTION, outline_px=None, coll_name="HUD_CAPTIONS"):
    """Screen-space text with black outline. Words in `highlight` turn yellow."""
    cam, D, W, H = _cam_frame()
    WH, YE, BK = caption_materials()
    C = coll(coll_name)
    fnt = font(font_path)
    def mk(nm, mats):
        cu = bpy.data.curves.new(nm, 'FONT'); cu.body = body; cu.font = fnt
        cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size_px / 1920 * H
        for m in mats: cu.materials.append(m)
        o = bpy.data.objects.new(nm, cu); C.objects.link(o); return o
    t = mk(name, [WH, YE]); ui_place(t, x_px, y_px)
    # per-character yellow for highlighted words
    hl = {h.upper().strip(".,!?") for h in highlight}
    i = 0
    for word in body.split(" "):
        is_hl = word.upper().strip(".,!?…") in hl
        for j in range(len(word)):
            t.data.body_format[i + j].material_index = 1 if is_hl else 0
        i += len(word) + 1
    ol = mk(name + "_Outline", [BK])
    ol.data.offset = t.data.size * (outline_px if outline_px else 0.075)
    ol.parent = t; ol.location = (0, 0, -0.0004); ol.visible_shadow = False
    # drop shadow
    sh = mk(name + "_Shadow", [BK]); sh.data.offset = ol.data.offset
    sh.parent = t; sh.location = (t.data.size * 0.05, -t.data.size * 0.07, -0.0006); sh.visible_shadow = False
    return t

def _show_between(o, f_in, f_out, pop=True):
    objs = [o] + list(o.children)
    for ob in objs:
        for f, hide in ((f_in - 1, True), (f_in, False), (f_out, True)):
            if f < 0: continue
            ob.hide_render = hide; ob.hide_viewport = hide
            ob.keyframe_insert("hide_render", frame=f); ob.keyframe_insert("hide_viewport", frame=f)
    if pop:
        s = o.scale.copy()
        o.scale = s * 0.6; o.keyframe_insert("scale", frame=f_in)
        o.scale = s * 1.08; o.keyframe_insert("scale", frame=f_in + 3)
        o.scale = s; o.keyframe_insert("scale", frame=f_in + 5)

def caption_track(chunks, y_px=1340, size_px=92):
    """chunks: list of (start_frame, end_frame, "TEXT", ["HIGHLIGHT", ...]).
    Creates one text object per chunk that pops in and hides itself afterwards."""
    out = []
    for n, (a, b, txt, hl) in enumerate(chunks):
        t = make_text(f"CAP_{n:03d}", txt.upper(), 540, y_px, size_px, hl)
        _show_between(t, a, b); out.append(t)
    return out

# ----------------------------------------------------------------- year counter
def counter_handler(scene, depsgraph=None):
    for o in scene.objects:
        if "counter_value" in o.keys() and o.type == 'FONT':
            v = o["counter_value"]
            ad = o.animation_data
            act = ad.action if ad else None
            fcs = []
            if act is not None:
                if hasattr(act, "fcurves"):
                    fcs = list(act.fcurves)
                else:  # layered actions (Blender 4.4+)
                    for layer in act.layers:
                        for strip in layer.strips:
                            for cb in strip.channelbags: fcs += list(cb.fcurves)
            for fc in fcs:
                if fc.data_path == '["counter_value"]':
                    v = fc.evaluate(scene.frame_current)
            v = int(round(v))
            txt = f"{o.get('counter_prefix', '')}{v}{o.get('counter_suffix', '')}"
            if o.data.body != txt:
                o.data.body = txt
                for ch in o.children:
                    if ch.type == 'FONT': ch.data.body = txt

def register_counter_handler():
    hs = bpy.app.handlers.frame_change_pre
    for h in list(hs):
        if getattr(h, "__name__", "") == "counter_handler": hs.remove(h)
    hs.append(counter_handler)
    bpy.context.scene.render.use_lock_interface = True

def key_counter(obj, value, frame, linear=True):
    obj["counter_value"] = float(value)
    obj.keyframe_insert('["counter_value"]', frame=frame)
