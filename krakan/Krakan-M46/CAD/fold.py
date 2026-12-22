from print46 import *
def split(tri):
 # Slice the triangle mesh into narrow bands along the bend to avoid long chords
 outt=[]
 for mark in np.arange(-55.,335.,4):
  lo=tri[:,:,0].min(axis=1);hi=tri[:,:,0].max(axis=1)
  take=(lo<mark)&(hi>mark)
  outt.append(tri[hi<=mark]);todo=[tri[lo>=mark]]
  z=tri[take]
  for positive in (True,False):
   sel=(z[:,:,0]>=mark) if positive else (z[:,:,0]<mark)
   j=np.where(sel.sum(axis=1)==1)[0]
   if len(j)==0:continue
   ix=np.argmax(sel[j],axis=1)
   a,b,c=[z[j,(ix+t)%3] for t in (0,1,2)]
   def cross(v):
    u=a+(v-a)*((mark-a[:,0])/(v[:,0]-a[:,0]))[:,None];u[:,0]=mark
    return u
   u=cross(b);v=cross(c)
   cap=np.stack([a,u,v],axis=1)
   rest=np.vstack([np.stack([u,b,c],axis=1),np.stack([u,c,v],axis=1)])
   if positive:todo.append(cap);outt.append(rest)
   else:outt.append(cap);todo.append(rest)
  tri=np.vstack(todo)
 alltri=np.vstack(outt+[tri]);a,b,c=alltri.transpose(1,0,2)
 return alltri[np.linalg.norm(np.cross(a-b,a-c),axis=1)>1.e-7]
def bend(u,i):
 x=back(u[:,0])
 return origin+np.c_[x,u[:,1]]@axes.T+(sag(x)+offsets[i]+u[:,2])[:,None]*norm
if __name__=='__main__':
 rr=reduce(ref0);data={};w=[];areas=[]
 for i,p in enumerate(rr):
  a,b,c,h=make_zones(i,p)
  name=letters[i]+'-'+names[i]
  shape=trimesh.load(out/'STL'/('V-'+name+'.stl'))
  shape.apply_translation([*a.bounds[:2],0])
  tri=split(shape.triangles.copy());v,j=np.unique(tri.reshape(-1,3).round(5),axis=0,return_inverse=True)
  f=j.reshape(-1,3);v3=bend(v,i)
  data[name]=v3.astype('f');data[name+'.f']=f.astype('i');data[name+'.p']=v.astype('f')
  m=shape.volume*.00127
  cg=bend(shape.center_mass[None],i)[0]
  w.append([name,m,cg]);areas.append(a)
  print(name,len(v),len(f),round(m,3),cg.round(2),flush=True)
 np.savez_compressed(out/'Data/Bojd.npz',**data)
 print('cover',union_all(areas).intersection(develop(body)).area/develop(body).area)
 support,hardware=mass('V')
 support=[r for r in support if '35 g/m2' not in r[0]]+[('Fästen',1.,np.array([5.,106.,265.]))]
 full=w+support;m,cg=fields(full)
 rows=[]
 for pitch in [-15,-.6,0,10]:
  down=Rotation.from_euler('y',-pitch,degrees=True).apply([0,0,-g])
  for a,b,_,*pt in arm:
   if a<0:continue
   P,Q=np.array(pt).reshape(2,3);r=Rotation.from_rotvec(axis*np.deg2rad(a));d=(Q-P)/np.linalg.norm(Q-P)
   k=abs(np.cross(P-[103.3,48,270.634655],d)[2]) / abs(axis@np.cross(Q-pivot,d))
   mt=abs(axis@np.cross(r.apply(sum((x-pivot)*weight for n,weight,x in full+hardware)),down))
   extra=.89184*.5*g*(20*k+15)+1.724*g*15*abs(np.sin(np.deg2rad(pitch)))
   need=(mt*k+extra)/.7
   rows.append([pitch,a,b,k,mt,need,need*2/98.0665])
 with open(out/'Data/Servo.csv','w') as stream:
  wr=csv.writer(stream,delimiter=';');wr.writerow('Nick grader;Vinge grader;Servovinkel;Hävarmskvot;Vingled Nmm;Servo Nmm;2x servo kgf cm'.split(';'));wr.writerows(np.round(rows,5))
 allmass=2351.98025+2*(14.72-13.06)-17.122325-17.286505+2*m
 print('tot',m,'cg',cg,'beam',beam(full),'max',np.max(rows,axis=0),'mass',allmass)
