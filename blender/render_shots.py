# Render test stills: blender -b file -y -P render_shots.py -- 60 230 ...   -> renders/shots_02/s_####.png (40%)
import bpy, sys, os
frames = [int(a) for a in sys.argv[sys.argv.index("--") + 1:]]
sc = bpy.context.scene
sc.render.resolution_percentage = 40
sc.render.image_settings.file_format = 'PNG'
out = r"F:\Working Folder\Nanay\renders\shots_02"
os.makedirs(out, exist_ok=True)
for fr in frames:
    sc.frame_set(fr)
    sc.render.filepath = os.path.join(out, f"s_{fr:04d}.png")
    bpy.ops.render.render(write_still=True)
