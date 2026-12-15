"""
YouTube channel banner (2560x1440). Title + both faces sit inside the 1546x423 centre strip
(the only part every device shows); the rest is extra sky/railing for TV and desktop.
Builds on build_cover.py.
"""
import bpy, math, random
exec(open(r"F:\Working Folder\Nanay\blender\build_cover.py", encoding="utf-8").read())
random.seed(11)
sc = bpy.context.scene; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 2560, 1440, 100

# drop the cover's title and notes, re-place them for the banner
for o in list(bpy.data.objects):
    if o.name.startswith(("Title_", "Note")): bpy.data.objects.remove(o, do_unlink=True)

CX = -0.575            # camera x: faces on the right of the safe strip, title on the left
title_word("Title_MUSIC", "MUSIC", 0.4, YEL, (-1.2, -0.45, 1.83), math.radians(-4), fit_w=0.95)
title_word("Title_INLIFE", "IN LIFE", 0.3, WHT, (-1.2, -0.45, 1.52), math.radians(-4), fit_w=0.78)

# notes: a few inside the strip edges, more in the TV-only sky around it
for (x, z, s, double, tilt) in ((-2.05, 1.75, 0.3, False, 10), (0.95, 1.9, 0.32, True, -8), (-0.3, 2.12, 0.22, False, 6),
                                (-2.6, 2.45, 0.45, True, 8), (-1.2, 2.55, 0.38, False, -10), (0.2, 2.5, 0.42, True, -6),
                                (1.4, 2.4, 0.4, False, 12), (-2.9, 1.2, 0.35, False, -12), (1.55, 1.15, 0.32, False, 8),
                                (-0.9, 2.85, 0.3, False, 5), (0.9, 2.85, 0.28, False, -5)):
    note((x, -0.2, z), s, random.choice(NOTE_COLS), double, tilt)

cam.data.lens = 50
cam.location = (CX, -5.9, 1.66); cam.rotation_euler = look_at_rot(cam.location, (CX, 0, 1.66))
