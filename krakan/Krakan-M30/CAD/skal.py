"""Upper shell core. Dimensions are in mm. Printable parts meet at trim planes."""
from form15 import *
import manifold3d as md, trimesh as tr,csv
M=md.Manifold
def mesh(m):
 g=m.to_mesh64()
 return tr.Trimesh(g.vert_properties[:,:3].copy(),g.tri_verts.copy(),process=False)
def make(v,f):
 return M(md.Mesh64(np.ascontiguousarray(v,dtype='d'),np.ascontiguousarray(f,dtype='uint64')))
def read(path):
 g=tr.load(path)
 if g.volume<0:g.invert()
 return make(g.vertices,g.faces)
def hull(wall=.96):
 z=np.r_[np.linspace(222.73,455.2,271),np.linspace(455.83,466,13),np.linspace(466.3,469.25,18)][:,None]
 t=np.linspace(0,2*pi,416,endpoint=False)[None,:]
 from compact import front
 p=front(body(z,t));n=unit(np.cross(front(body(z,t+.001))-front(body(z,t-.001)),front(body(z+.04,t))-front(body(z-.04,t))))
 top=p[-1]
 # Raised scalloped vanes in the printable outer surface
 phase=t*26/(2*pi)+.32*np.sin((z-213)*pi/17)
 f=np.abs((phase+.5)%1-.5)*2
 a=(z-3.8*f**2+1.1*np.cos(t*7))%17
 ripple=.58*np.exp(-((a-4)/1.95)**2)*(1-f**3)+.24*np.exp(-(f/.20)**2)
 mask=np.clip((np.minimum(z-227,376-z))/4,0,1)
 v=np.concatenate([p+(ripple*mask)[...,None]*n,(p-wall*n)[::-1]],axis=0)
 V=v.reshape(-1,3)
 I=np.arange(len(V)).reshape(v.shape[:2]);a=I[:-1].copy();b=I[1:].copy()
 a[len(z)-1]=I[-1];b[len(z)-1]=I[0]
 f=np.stack([a,np.roll(a,-1,1),np.roll(b,-1,1),b],-1).reshape(-1,4)
 faces=[f[:,[0,1,2]],f[:,[0,2,3]]]
 for k,sign in [(len(z)-1,1),(len(z),-1)]:
  last=I[k][::sign]
  faces.append(np.stack([last,np.roll(last,-1),np.full(len(last),len(V))],-1))
  V=np.vstack([V,v[k].mean(axis=0)])
 a=make(V,np.vstack(faces))
 assert a.status()==md.Error.NoError
 a=a.trim_by_plane((0,0,1),226.2)
 # Rounded shoulder port from X 59 to X 108.35 and Z 303 to 338
 r=6
 cutter=M.batch_hull([M.cylinder(250,r,quality=48,center=True).rotate([90,0,0]).translate((x,0,z)) for x in [65,102.35] for z in [309,332]])
 a=a-cutter
 return a
def emit(m,name):
 g=mesh(m);assert g.is_volume and g.body_count==1 and max(g.extents)<212
 g.export('geo/'+name+'.stl')
 print(name,round(g.volume*.00127,3),g.extents.round(3),g.bounds.round(2),flush=True)
 a=g.copy();a.apply_translation((-g.bounds[0]-g.bounds[1])*.5+[0,0,g.extents[2]*.5])
 a.export(out/'STL'/(name+'.stl'))
 return [name,1.27,g.volume*.00127,*g.center_mass,g.moment_inertia[1,1]*.00127]
def run():
 a=hull();print(a.status(),a.bounding_box(),flush=True)
 a=a.trim_by_plane((0,0,-1),-378.2);head,dome=a.split_by_plane((0,0,1),343.05)
 fore,back=dome.split_by_plane((1,0,0),37.53)
 items=[emit(o,n) for o,n in [(head,'07-Krage'),(fore,'08-Brost'),(back,'09-Rygg')]]
 with (out/'Skal.csv').open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Del','g per cm3','Massa g','X','Y','Z','Iyy g mm2']);w.writerows(items)
 rows=[]
 for path in sorted(Path('geo').glob('V-*.stl')):
  u=read(path);print(path.stem,u.status(),flush=True)
  if u.status()!=md.Error.NoError:continue
  gap=a.min_gap(u,12)
  rows.append([path.stem,gap,(a^u).volume() if gap<.0005 else 0])
  print(rows[-1],flush=True)
 with (out/'Skalspel.csv').open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Del vänster','Spel begränsat till 12 mm','Överlapp mm3']);w.writerows(rows)
if __name__=='__main__':run()
