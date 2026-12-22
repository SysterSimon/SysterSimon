import os
exec(open(os.environ['S']+'/studio.py').read())
# The original 169-frame lowering / rest / rise starts after 2.5 s of alert head movement.
s.frame_start=1;s.frame_end=240;s.render.fps=24;s.frame_step=1
s.render.fps_base=1.
b.context.preferences.filepaths.save_version=0
# Delay every object and shape-key action by the same amount, including gait and loom.
for a in list(b.data.actions):
 for fc in a.fcurves:
  xx=[(k.co.copy(),k.handle_left.copy(),k.handle_right.copy()) for k in fc.keyframe_points]
  for k,(p,l,r) in zip(fc.keyframe_points,xx):
   k.co.x=p.x+60;k.handle_left.x=l.x+60;k.handle_right.x=r.x+60
  fc.update()
head.animation_data_clear()
stage=np.loadtxt(A/'Data'/'Stag.csv',skiprows=1,delimiter=';');stage=stage[stage[:,0]==165]
pose=np.loadtxt(A/'Data'/'Bildrutor.csv',delimiter=';')
ry=lambda a:M.Rotation(a,3,'Y')
T=ry(radians(29))
def pt(x,y,z):return V((.106,0,.254))+T@V((x,y,z))*.001
def axis(o,p,q,j):
 v=q-p;o.location=.5*(q+p);o.rotation_quaternion=v.to_track_quat('Z','Y');o.scale.z=v.length*1000
 for n in ('location','rotation_quaternion','scale'):o.keyframe_insert(n,frame=j)
objects={}
for side,y in [('V',13),('H',-13)]:
 obs=[b.data.objects['M51-'+n+'-'+side] for n in ('Led-uppe','Led-nere','Stag','Horn','Vippa')]
 for obj in obs:obj.animation_data_clear()
 objects[y]=obs
def smooth(t,a,b):
 t=min(1.,max(0.,(t-a)/(b-a)))
 return t*t*t*(10+t*(-15+6*t))
def nod(f):
 # Measured motion file drives the body; added gestures use only neck pitch.
 if f<=61:return 15.8*smooth(f,10,24)-4.5*smooth(f,29,35)-11.3*smooth(f,40,52)
 if 133<=f<=157:return 17.5-9.2*smooth(f,134,144)+9.2*smooth(f,147,157)
 return pose[min(168,max(0,f-61)),38]
for i in range(1,242):
 pitch=nod(i)
 head.rotation_euler=(0,radians(pitch),0)
 head.keyframe_insert('rotation_euler',frame=i)
 ax,az,bx,bz=[np.interp(pitch,stage[:,1],col) for col in stage[:,4:8].T]
 for y,(top,bot,rod,arm,rocker) in objects.items():
  P=pt(-5,y,39);H=pt(0,y,165)
  J=pt(ax,y,az);B=pt(bx,y,bz);top.location=J;bot.location=B
  top.keyframe_insert('location',frame=i);bot.keyframe_insert('location',frame=i)
  axis(arm,P,B,i);axis(rocker,H,J,i);axis(rod,J,B,i)
 orbit=smooth(i,61,133)-smooth(i,157,229)
 aim(20-11*orbit,7.5-1.6*orbit,.752-.031*orbit,-.015+.009*orbit,.243-.020*orbit)
 cam.keyframe_insert('location',frame=i);cam.keyframe_insert('rotation_euler',frame=i)
 cam.data.keyframe_insert('ortho_scale',frame=i)
for mark in list(s.timeline_markers):s.timeline_markers.remove(mark)
for i,n in [(1,'Vaksam'),(10,'Nickar'),(61,'Hukar sig'),(133,'Vilar på stjärten'),(144,'Lyfter blicken'),(157,'Reser sig'),(229,'Stående')]:s.timeline_markers.new(n,frame=i)
s.render.filepath='//Bildrutor/Vy-'
s.render.resolution_x=1440;s.render.resolution_y=1152;s.cycles.samples=24
s.frame_set(1)
b.data.texts.new('M51 • Helbild').write('Kråkan med fjäderdräkt. 24 b/s, 10 sekunder. M51:s benrörelse med en fristående nickning före hukningen och en blick upp i vila. Nacken visas med en antagen stigande och fallande länk på vardera sida. En rörelseillustration i 3D. Ingen uppmätt rörelse.')
def test():
 for i in [1,24,40,61,80,97,125,133,144,157,169,193,221,240]:
  s.frame_set(i);h=head.rotation_euler.y
  top,bot,rod,arm,rocker=objects[13]
  assert abs((top.location-bot.location).length-.12)<.000003
  assert abs(h-radians(nod(i)))<.00001
  assert abs(root.rotation_euler.y-radians(pose[min(168,max(0,i-61)),5]))<.00001
  ob=b.data.objects['59B-Sko']
  low=min((ob.matrix_world@v.co).z for v in ob.data.vertices)*1000
  print('KOLL',i,'pitch',round(degrees(h),1),'root',round(degrees(root.rotation_euler.y),1),'low',round(low,3),flush=True)
  if 133<=i<=157:assert abs(low)<.01
 s.frame_set(1)
test()
b.ops.wm.save_as_mainfile(filepath=str(R/'Krakan-Helbild.blend'),compress=True)
