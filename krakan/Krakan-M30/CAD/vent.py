from skal import *
from compact import front
def window(t,z,half,h):
 # Follow the horizontal sections in the parametric coordinate system.
 # The long axis is vertical. All ribs share an angular grid.
 P=[]
 for zh,f in [(-1,.03),(-.13,1),(.13,1),(1,.03)]:
  for w,d in [(-1,-1),(1,-1),(1,1),(-1,1)]:
   a=t+w*half*f
   p=front(body(z+zh*h,a))
   P.append(p+d*np.array([6*cos(a),6*sin(a),0]))
 F=[[0,1,2],[0,2,3],[12,14,13],[12,15,14]]
 for i in [0,4,8]:
  for j in range(4):
   a=i+j;b=i+(j+1)%4;F.extend([[a,a+4,b],[a+4,b+4,b]])
 v=np.array(P);q=np.array(F)
 c=make(v,q)
 if c.volume()<0:c=make(v,q[:,::-1])
 assert c.status()==md.Error.NoError and c.volume()>0
 return c
def cuts():
 holes=[];rows=[]
 for j,z in enumerate([240.35,253.15,265.95,278.75,291.55,304.35,317.15,329.95,360.5]):
  N=13 if j<8 else 8
  for i in range(-N,N):
   t=pi*(i+.5*(1-j%2))/N
   x,y,_=front(body(z,t))
   if abs(z-279)<11 or abs(x-57.5)<22 or abs(x-37.53)<17.5 or (z>290 and 41<x<143) or (z>272 and (x+34)**2+(abs(y)-28)**2<32**2):continue
   if x<0 and z>308:continue
   if z>340 and x<118:continue
   half=pi*.386/N;h=9.95 if j<8 else 11
   w=window(t,z,half,h)
   holes.append(w)
   rows.append([x,y,z,t,half,h])
 print('windows',len(rows),flush=True)
 np.savetxt(out/'Fonster.csv',rows,delimiter=';',header='X;Y;Z;Vinkel rad;Halvbredd rad;Halvhöjd',comments='',fmt='%.5f')
 return M.batch_boolean(holes,md.OpType.Add)
if __name__=='__main__':
 a=hull().trim_by_plane((0,0,-1),-378.2)
 a=(a-cuts()).simplify(.018)
 print(a.status(),a.num_tri(),flush=True)
 head,dome=a.split_by_plane((0,0,1),343.05)
 fore,back=dome.split_by_plane((1,0,0),37.53)
 items=[emit(o,n) for o,n in [(head,'07-Krage'),(fore,'08-Brost'),(back,'09-Rygg')]]
 with (out/'Skal.csv').open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Del','g per cm3','Massa g','X','Y','Z','Iyy g mm2']);w.writerows(items)
