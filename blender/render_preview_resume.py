# Background preview render: blender -b <file> -y -P render_preview.py
import bpy, os
exec(open(r"F:\Working Folder\Nanay\blender\reel_tools.py").read())
register_counter_handler()
sc = bpy.context.scene; r = sc.render
r.resolution_percentage = 40
out = r"F:\Working Folder\Nanay\renders\preview_frames"
os.makedirs(out, exist_ok=True)
r.image_settings.file_format = 'PNG'
r.filepath = os.path.join(out, "f_")
r.use_overwrite = False; sc.frame_start = 1669
bpy.ops.render.render(animation=True)
