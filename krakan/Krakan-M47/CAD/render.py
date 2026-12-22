import os,bpy as b
s=b.context.scene;s.render.resolution_x=832;s.render.resolution_y=602;s.cycles.samples=3;s.cycles.max_bounces=2;s.cycles.use_adaptive_sampling=False
s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.compression=8;s.render.use_persistent_data=True
for j in [1,73,55]+[i for i in range(3,170,2) if i!=55 and (i<73 or i>97)]:
 s.frame_set(j);s.render.filepath=os.path.join(os.environ['S'],'frames',f'{j:04d}.png')
 b.ops.render.render(write_still=True)
