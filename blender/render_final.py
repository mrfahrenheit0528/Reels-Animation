# Final full-resolution render: blender -b <file> -y -P render_final.py
import bpy, os
exec(open(r"F:\Working Folder\Nanay\blender\reel_tools.py").read())
register_counter_handler()
sc = bpy.context.scene; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
out = os.environ.get("REEL_OUT", r"F:\Working Folder\Nanay\renders\final_frames")
os.makedirs(out, exist_ok=True)
r.image_settings.file_format = 'PNG'
r.use_overwrite = False          # lets a stopped render resume where it left off
r.filepath = os.path.join(out, "f_")
bpy.ops.render.render(animation=True)
