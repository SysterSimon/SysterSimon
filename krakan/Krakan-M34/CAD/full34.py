from pathlib import Path
import numpy as np,bpy as b,os,math
from mathutils import Vector as V,Matrix as M
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
def dark(n,r):
 m=b.data.materials.new(n);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.01,.018,.024,1);p.inputs['Roughness'].default_value=r
 return m
fabric=dark('34 • Förstärkning',.62);cord=dark('34 • Flätad lina',.38)
def delta(p,v,d):
 x,y,z=p.T
 # bilinear interpolation between the two adjacent meridians, tapered beyond the textile
 i1=np.clip(np.searchsorted(-v[:,0,0],-x),1,len(v)-1)
 i0=i1-1
 a=np.clip((x-v[i0,0,0])/(v[i1,0,0]-v[i0,0,0]),0,1)
 base=v[i0]*(1-a[:,None,None])+v[i1]*a[:,None,None]
 dz=d[i0]*(1-a[:,None,None])+d[i1]*a[:,None,None]
 j1=np.clip((base[:,:,2]<z[:,None]).sum(1),1,43)
 j0=j1-1;h=np.arange(len(p))
 r=np.clip((z-base[h,j0,2])/(base[h,j1,2]-base[h,j0,2]),0,1)
 off=dz[h,j0]*(1-r[:,None])+dz[h,j1]*r[:,None]
 dist=np.maximum(0,np.maximum(base[:,0,2]-z,z-base[:,-1,2]))
 return off*np.clip(1-dist/32,0,1)[:,None]
for side,sign in [('V',1),('H',-1)]:
 pivot=b.data.objects['15 • Skuldra '+side]
 v=np.load(out.parent/'Krakan-M33'/'CAD'/('Tyg'+side+'.npy')).reshape(111,44,3)
 new=np.load(out/'CAD'/('Tyg'+side+'.npy')).reshape(v.shape)
 tris={'pivot':np.array([85,82*sign,322])}
 for ob in pivot.children_recursive:
  if ob.type!='MESH' or ob.hide_render or 'Vinge' not in ob.name:continue
  mat=np.array(root.matrix_world.inverted()@ob.matrix_world)
  dat=ob.data.vertices;raw=np.empty(3*len(dat),dtype='f');dat.foreach_get('co',raw)
  w=(raw.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
  if 'tyg' in ob.name:
   assert np.max(abs(w-v.reshape(-1,3)))<.002
   w=new.reshape(-1,3)
  else:w+=delta(w,v,new-v)
  if 'slagpennor' in ob.name:w[:,1]+=sign*2.7*np.exp(-((w[:,0]+4)/38)**2-((w[:,2]-245)/35)**2)
  dat.foreach_set('co',((w/1000-mat[:3,3])@np.linalg.inv(mat[:3,:3]).T).astype('f').ravel());ob.data.update()
  ob.data.calc_loop_triangles();fs=np.empty(len(ob.data.loop_triangles)*3,dtype='i');ob.data.loop_triangles.foreach_get('vertices',fs)
  tris[ob.name]=w[fs.reshape(-1,3)]
 np.savez('wing'+side+'.npz',**tris)
 for n in ('61-Lapp','62-SnoreA','62-SnoreB'):
  b.ops.wm.stl_import(filepath=os.path.abspath('mount/'+side+'-'+n+'.stl'),global_scale=.001)
  ob=b.context.object;ob.name='34 '+side+'-'+n;ob.data.materials.append(fabric if 'Lapp' in n else cord)
  ob.parent=pivot;ob.matrix_parent_inverse=pivot.matrix_world.inverted()@root.matrix_world
  for c in list(ob.users_collection):c.objects.unlink(ob)
  pivot.users_collection[0].objects.link(ob)
# drive both shoulders from the solved four-bar positions. Frame 1 and 81 keep the folded pose.
rows=np.loadtxt(out/'Data'/'Vingstag.csv',skiprows=1,delimiter=';')
def motion(i):return .5-.5*math.cos(2*math.pi*np.clip((i-12)/56,0,1))
for side,sign in [('V',1),('H',-1)]:
 prefix='W-'+side+'-';p=b.data.objects['15 • Skuldra '+side]
 horn,rod,pin=[b.data.objects[prefix+a] for a in ('Horn','Stag','Stagpinne')]
 for ob in [horn,rod,pin]:assert ob.parent==root
 basis={ob:ob.matrix_parent_inverse@ob.matrix_basis for ob in [horn,rod,pin]}
 base=V((.085,sign*.082,.322));axis=V((.5*sign,math.sqrt(.75),0))
 servo=V((.1033,sign*.048,.270634655264));vec=lambda a:V((a[0],a[1]*sign,a[2]))*.001
 f0,g0=vec(rows[26,3:6]),vec(rows[26,6:9])
 for f in range(1,162):
  a=5.2*motion(f if f<=81 else 162-f)
  line=[np.interp(a,rows[:,0],col) for col in rows.T]
  u,w=vec(line[3:6]),vec(line[6:9]);turn=M.Rotation(math.radians(a),4,axis)
  p.rotation_quaternion=turn.to_quaternion();p.keyframe_insert('rotation_quaternion',frame=f)
  transforms={horn:M.Translation(servo)@M.Rotation(math.radians(sign*line[1]),4,'Z')@M.Translation(-servo),pin:M.Translation(base)@turn@M.Translation(-base),rod:M.Translation(u)@(g0-f0).rotation_difference(w-u).to_matrix().to_4x4()@M.Translation(-f0)}
  for ob,tr in transforms.items():
   ob.rotation_mode='QUATERNION'
   ob.matrix_basis=ob.matrix_parent_inverse.inverted()@tr@basis[ob]
   ob.keyframe_insert('location',frame=f);ob.keyframe_insert('rotation_quaternion',frame=f)
s.frame_set(81)
b.data.texts.new('34 • Vingfäste').write('M34 • Lyft till 5,2 grader vid ruta 40 och 122. Vingfästet är snörat. Se mönstret för hålbilden. Rörelsen är kinematisk.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M34.blend'),compress=True)
