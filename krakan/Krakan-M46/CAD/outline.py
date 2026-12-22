from feathers import *
from shapely import Point,LineString,Polygon,union_all,box
import shapely,json,os
from shapely.geometry.polygon import orient
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt
source=json.loads((out/'CAD/Konturer.json').read_text())
def Project(side):
 sign=1 if side=='V' else -1
 return lambda v:(v*[1,sign,1]-prof['p'])@prof['proj']
def match(side):
 P=Project(side)
 s=Polygon(source[side]['outline']['Vinge'][0]).buffer(0)
 r=[]
 for n,z,t,u,h,b,q,w in feathers(side):
  r.append((n,P(z),q,Polygon(b).buffer(0),z[:,:,1]* (1 if side=='V' else -1)))
 return s,r
def picture(side,a=4):
 s,r=match(side)
 W,H=405*a,200*a;zero=np.array([60.,88.])
 tag=np.zeros((H,W),np.uint8);depth=np.full((H,W),-500.)
 for j,(n,q,mid,b,ht) in enumerate(r,1):
  arr=np.dstack([(q*[1,-1]+zero)*a,ht])
  for A,B,D in [(arr[:-1,:-1],arr[1:,:-1],arr[1:,1:]),(arr[:-1,:-1],arr[1:,1:],arr[:-1,1:])]:
   for (x,y,z),(i,k,v),(u,w,l) in zip(*[p.reshape(-1,3) for p in (A,B,D)]):
    L=math.ceil(min(x,i,u));R=int(max(x,i,u));bot=math.ceil(min(y,k,w));top=int(max(y,k,w))
    if R<L or top<bot:continue
    i-=x;k-=y;u-=x;w-=y;delta=i*w-k*u
    if abs(delta)<1e-8:continue
    c=np.arange(L,R+1)-x;d=np.arange(bot,top+1)[:,None]-y
    U=(c*w-d*u)/delta;V=(d*i-c*k)/delta
    ctx=depth[bot:top+1,L:R+1];row=tag[bot:top+1,L:R+1]
    h=z+U*(v-z)+V*(l-z)
    m=(U>=-1e-7)&(V>=-1e-7)&(U+V<1.0000001)&(h>ctx)
    row[m]=j;ctx[m]=h[m]
 return tag,depth
if __name__=='__main__':
 for side in 'VH':
  s,r=match(side);t,h=picture(side,5)
  np.savez_compressed(out/f'Data/Vis-{side}.npz',t=t,h=h)
  cols=np.array([[240.,240.,240.]]+[np.array(dict(S=[89,115,153],P=[60,160,169],T=[193,136,68],M=[131,87,172],K=[210,100,124])[n[0]])*(.6+.2*(int(n[1:])%4)) for n,*_ in r])
  img=Image.fromarray(cols[t].astype('uint8'));draw=ImageDraw.Draw(img)
  for n,b,q,z,h in r:
   c=np.array((q*[1,-1]+[60,88])*5).round().astype(int)
   draw.line([tuple(p) for p in c[len(c)//2:]],fill='black',width=1)
   draw.text(tuple(c[-1]-[27,10]),n,fill='black',font_size=14)
  for x in range(0,350,25):
   i=(x+60)*5;draw.line((i,20,i,940),fill='#CCCCCC');draw.text((i,3),str(x),fill='black',font_size=15)
  img.resize((1458,720)).save(os.environ['S']+'/'+side+'.png')
