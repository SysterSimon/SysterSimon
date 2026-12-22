import os,bpy as b
s=b.context.scene
s.render.resolution_x=720;s.render.resolution_y=570;s.cycles.samples=2;s.cycles.max_bounces=1;s.cycles.use_adaptive_sampling=False
s.render.image_settings.file_format='PNG';s.render.image_settings.compression=8;s.render.filepath=os.path.abspath('frames')+'/'
s.frame_start=1;s.frame_end=239;s.frame_step=2
s.render.use_persistent_data=True
if hasattr(s.cycles,'debug_bvh_type'):s.cycles.debug_bvh_type='DYNAMIC_BVH'
b.ops.render.render(animation=True)
