"""Kråkan M15 • dimensions in mm. Positive X to beak, Z up. Surface patterns in 3D."""
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from math import *
from pathlib import Path
from collections import defaultdict
np.random.seed(42)
U=np.random.uniform
out=Path(__file__).resolve().parents[1]
parts=defaultdict(list)
def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-10)
def xyz(*a):return np.stack(np.broadcast_arrays(*a),-1)
def patch(n,p,m,flip=False,wrap=False,barbs=None):
 I,J=p.shape[:2];v=np.arange(I*J).reshape(I,J)
 i=v[:-1];j=np.roll(i,-1,1)
 if not wrap:i=i[:,:-1];j=j[:,:-1]
 q=np.stack([i,j,j+J,i+J],-1).reshape(-1,4)
 if flip:q=q[:,::-1]
 uv=barbs.reshape(-1,2) if barbs is not None else np.zeros((I*J,2))
 parts[n].append((p.reshape(-1,3),q,np.full(len(q),m),uv))
def export():
 Path('surf').mkdir(exist_ok=True)
 for n,h in parts.items():
  vs,fs,ms,uv=zip(*h);f=np.vstack([u+off for u,off in zip(fs,np.cumsum([0]+list(map(len,vs))))])
  v=np.vstack(vs)
  if n.startswith("Vinge") and not n.endswith("tyg"):
   side_sign=1 if n[6]=="V" else -1
   a=v[:,1]*side_sign;b=breadth(v[:,0],v[:,2])+5.1
   v[:,1]=side_sign*(a+b+np.sqrt((a-b)**2+5))/2
  assert np.isfinite(v).all()
  np.savez('surf/'+n+'.npz',v=v.astype('f'),f=f.astype('i'),m=np.concatenate(ms),uv=np.vstack(uv).astype('f'))
  print(n,len(v),v.min(0).round(1),v.max(0).round(1),round(area(v,f)))
def area(v,f):
 a,b,c,d=v[f].transpose(1,0,2);return .5*np.linalg.norm(np.cross(a-c,b-d),axis=1).sum()
bodydata=np.array([
 [127,-7,-5,2],[134,-63,47,50],[150,-96,80,73],[175,-127,113,85],[202,-117,143,92],[235,-100,167,98],[265,-80,181,100],[290,-52,189,96],[313,-24,191,90],[339,8,194,81],[355,41,198,74],[375,69,206,69],[396,87,219,65],[410,96,226,61],[427,104,222,55],[444,113,208,46],[457,124,192,34],[465,137,178,22],[469,151,162,5],[469.3,156,157,.5]])
B=PchipInterpolator(bodydata[:,0],bodydata[:,1:])
def sp(a,p):return np.sign(a)*abs(a)**p
def body(z,t):
 lo,hi,b=B(z).T if np.ndim(z)<2 else np.moveaxis(B(z),-1,0)
 p=.93+.07*np.clip((z-360)/65,0,1)
 return xyz((hi+lo)/2+(hi-lo)*sp(np.cos(t),p)/2,b*sp(np.sin(t),p),z)
def normal(z,t):
 return unit(np.cross(body(z,t+.001)-body(z,t-.001),body(z+.04,t)-body(z-.04,t)))
def breadth(x,z):
 g=B(np.clip(z,127,469.25));lo,hi,r=np.moveaxis(g,-1,0);p=.93+.07*np.clip((z-360)/65,0,1)
 return r*np.maximum(0,1-np.abs((2*x-lo-hi)/(hi-lo))**(2/p))**(p/2)
def side(x,z,k=1):return xyz(x,k*breadth(x,z),z)
def tube(name,line,w,m,step=6):
 d=unit(np.gradient(line,axis=0));ref=np.array([.02,.99,.03])
 b=unit(np.cross(d,ref));a=np.cross(d,b)
 an=np.linspace(0,2*pi,step,endpoint=False)[None,:,None]
 patch(name,line[:,None,:]+np.broadcast_to(w,(len(line),))[:,None,None]*(np.cos(an)*a[:,None,:]+np.sin(an)*b[:,None,:]),m,True,True)
def meshbody():
 z=np.linspace(127,469.3,245)[:,None];t=np.linspace(-pi,pi,192,endpoint=False)[None,:]
 patch('Bröst och hjässa',body(z,t),0,False,True)
def pinion(name,line,norm,w,lift,m,hand=1,fine=0,base=.18,tail=.025):
 n=len(line);t=np.linspace(0,1,n)[:,None]
 norm=np.broadcast_to(norm,line.shape);d=unit(np.gradient(line,axis=0));across=unit(np.cross(norm,d))
 norm=unit(np.cross(d,across))
 # arch, swept barbs and a fine raised rachis
 u=np.linspace(-1,1,[7,11,17][fine])[None,:]
 shape=(base+(1-base)*np.sin(pi*(t**.94)*.85)**.72)*np.maximum(0,1-t**[3.4,5,8][fine])**[.89,.67,.61][fine]+tail
 offset=u*shape*w*(1+u*hand*.115)
 rag=(np.maximum(abs(u)-.52,0)*np.sin(t*(15+U(0,12))+u*5+U(0,4)))*.07
 offset*=1+rag
 rib=(1-abs(u)**1.4)*w*.17+(.42 if fine else .19)*np.exp(-u*u*100)
 arch=(lift*(t**1.18)+shape*rib)+hand*u*(t**2)*w*.12
 v=line[:,None,:]+across[:,None,:]*offset[:,:,None]+norm[:,None,:]*arch[:,:,None]-d[:,None,:]*(np.abs(u)*w*.30*shape)[:,:,None]
 dist=np.cumsum(np.linalg.norm(np.diff(line,axis=0),axis=1));dist=np.r_[0,dist]
 uv=np.stack(np.broadcast_arrays(u,dist[:,None]),-1)
 patch(name,v,m,True,False,uv)
 if fine==2:
  tube(name,v[1:-2,len(u[0])//2],np.linspace(.52,.105,len(v)-3),6)
 return v
def coat():
 # nape, breast, cheek and throat. Rows overlap toward the tail
 for j,z0 in enumerate(np.arange(177,453,10)):
  count=42 if z0<358 else 39
  for i,t0 in enumerate(np.arange(-pi,pi,2*pi/count)+(j%2)*pi/count):
   t0+=U(-.065,.065);z=z0+U(-4,4)
   if z<337 and abs(t0)>.97 and abs(t0)<2.57:continue
   if z>=382 and abs(t0)<.70:continue
   if z>=394 and z<438 and abs(t0)<1.32:continue
   if z>440 and abs(t0)<1.20:continue
   a=abs(t0);sgn=np.sign(t0)
   throat=316<z<395 and a<.81
   nape=z>345 and a>1.92
   length=U(30,46) if z<350 else U(26,39)
   if throat:length=U(44,68)
   if nape:length=U(28,46)
   length=min(length,z-130)
   t=np.linspace(0,1,13)
   th=t0+sgn*t*min(.42,(pi-a)*.64)*(.52+.45*np.sin(a))*(.55 if throat else 1)
   zz=z-length*t*(.96 if z<350 or throat else .72)
   if z>400 and a<2.1:zz+=t*9
   no=normal(zz,th)
   pts=body(zz,th)+no*(-1.8-1.6*t)[:,None]
   pts[:,0]-=t**2*(U(8,19) if nape else U(1,7))
   if throat:pts[:,0]+=t**2*U(2,7)
   w=U(7.5,12) if z<348 else U(4.5,8.4)
   if throat:w*=.69
   lift=U(6,11) if not throat else U(11,21)
   pinion('Fjäderkrage' if z>328 else 'Bröstfjädrar',pts,no,w,lift,np.random.choice([1,1,2,3]),sgn,1 if throat or nape else 0)
 for j in range(7):
  for i in range(-5,6):
   y=i*7.7+U(-2,2);x=219-j*14+U(-4,4)-abs(y)*.38
   t=np.linspace(0,1,15);xx=x-t*U(37,61)
   yy=y*(.8+.28*t);zz=468.5-.0083*(xx-156)**2-.0105*yy**2
   p=xyz(xx,yy,zz-2);normal0=unit(xyz((xx-156)*.018,yy*.020,1))
   pinion('Hjässfjädrar',p,normal0,U(5,8.5),U(4,10),np.random.choice([1,1,2,3]),np.sign(y),1)
def bill():
 for upper,D in [(True,[[186,404,379,28],[208,416,387,28],[224,418,390,25],[243,415,390,22],[263,406,386,18],[279,395,376,13],[289,381,366,8.2],[294,366,356,4.4],[294,353,353.2,.48]]),(False,[[185,378,360,24],[203,385,365,25],[223,388,369,23],[246,388,373,19],[263,384,372,15],[274,378,371,9],[284,369,368.4,1]])]:
  D=np.array(D);t=np.linspace(0,len(D)-1,97)[:,None]
  x,top,bot,w=np.moveaxis(PchipInterpolator(range(len(D)),D)(t),-1,0)
  a=np.linspace(0,2*pi,64,endpoint=False)[None,:];y=sp(np.cos(a),.88);z=sp(np.sin(a),.85)
  if upper:y=y*(1-.23*z)
  else:y=y*(1+.11*z)
  p=xyz(x,w*y,(top+bot)*.5+(top-bot)*z*.5)
  patch('Övernäbb' if upper else 'Undernäbb',p,4 if upper else 5,False,True)
  if upper:
   for s in (-1,1):
    tube('Näbbkant',p[10:82,56 if s==1 else 40],np.linspace(.85,.28,72),6)
 # dark mouth inset
 X=np.linspace(192,285,45);Z=PchipInterpolator([192,208,224,243,263,279,285],[381,386,389,389,385,376,370])(X)
 W=np.interp(X,[192,225,249,270,285],[26,22,18,11,2])
 a=np.arange(24)[None,:]*pi/12
 patch('Näbbspalt',xyz(X[:,None],np.cos(a)*W[:,None],Z[:,None]+2.7*np.sin(a)),7,False,True)
def ell(n,p,axis,r,m):
 a=np.linspace(-pi*.4999,pi*.4999,33)[:,None];t=np.arange(56)[None,:]*2*pi/56
 g=xyz(np.cos(t)*np.cos(a),np.sin(t)*np.cos(a),np.sin(a))
 patch(n,np.array(p)+(g*np.array(r))@np.asarray(axis),m,False,True)
def face():
 for s in [-1,1]:
  x,z=198,412
  p=side(x,z,s)
  N=unit(np.array([.54,.84*s,.14]))
  A=unit(np.cross(N,[0,0,1]));C=np.cross(A,N)
  axes=[A,N,C]
  ell('Ögonlock',p+N*.9,axes,[13.3,5.9,11.8],7)
  ell('Iris',p+N*4.3,axes,[10.4,6.5,9.1],8)
  ell('Pupill',p+N*8,axes,[8.3,3.3,7.5],9)
  for sign in [-1,1]:
   a=np.linspace(0,pi,29)
   line=p+N*5.35+np.cos(a)[:,None]*A*11.4+C[None,:]*(np.sin(a)*9.1*sign)[:,None]
   tube('Ögonkant',line,1.1+np.sin(a)*.58,5)
  for j in range(34):
   t=np.linspace(0,1,16);a=U(.15,2*pi)
   x=197+12*cos(a)-t*U(14,32);z=408+11*sin(a)+t*(6*sin(a)-6)
   if x[0]>198 and z[0]>402:continue
   p0=side(x,z,s)
   pinion('Kindfjädrar',p0,unit(xyz(.32,.93*s,0)),U(2.4,4.3),U(2,5),np.random.choice([1,1,2,3]),s,1)
  # nasals
  no=unit(np.array([.26,.9*s,.50]));v=unit(np.cross(no,[0,0,1]));ax=[v,no,np.cross(v,no)]
  P=np.array([246,s*18.6,406.5])
  ell('Näsborre',P,ax,[6.7,1.6,3.5],5);ell('Näshål',P+no*.94,ax,[5.2,1.2,2.38],7)
  for j in range(5):
   t=np.linspace(0,1,14);x=225-3*j-t*U(31,51);z=411+3.9*j+t*15+np.sin(t*pi)*1.8
   y=np.maximum(breadth(x,z),20)
   pinion('Ögonbryn',xyz(x,s*(y+4.2),z),unit(xyz(.49,s*.86,.31)),4.9,8,np.random.choice([1,2,3]),s,1)
  for j in range(15):
   t=np.linspace(0,1,13);x=205+U(-3,4)+t*U(19,35)
   z=398+1.6*j+U(-1,1)-t*(4+j*.34)
   y=31-7*t-8*t*t+.48*(15-j)
   pinion('Näbbborst',xyz(x,s*y,z),unit(xyz(.45,s*.86,.37)),U(1.7,3.4),U(1.5,4),2,s)
contour=np.array([[-240,137,137,54],[-206,148,174,67],[-161,156,202,79],[-103,154,245,91],[-49,167,297,100],[6,178,337,106],[58,199,354,108],[95,219,348,104],[127,253,325,91],[143,283,283,76]])
C=PchipInterpolator(contour[:,0],contour[:,1:])
def wing(x,t,s):
 lo,hi,b=np.moveaxis(C(x),-1,0);z=lo+(hi-lo)*t
 raw=b-(t-.42)**2*73-16*np.exp(-((x-149)/24)**2)-np.maximum(0,(x-100))*.19
 y=breadth(x,z)+3
 y=(raw+y+np.sqrt((raw-y)**2+15))/2
 return xyz(x,y*s,z)
def wings():
 for s,key in [(1,'V'),(-1,'H')]:
  n='Vinge '+key
  x=np.linspace(142,-201,111)[:,None];t=np.linspace(.055,.91,44)[None,:]
  v=wing(x,t,s)
  patch(n+' • tyg',v,0,s<0)
  for j,(count,start,stop,length,wide) in enumerate([(10,39,-227,197,17),(12,87,-142,142,17),(13,113,-65,112,16),(12,126,11,90,14),(10,138,69,67,13),(7,139,112,42,10)]):
   for i in range(count):
    u=(i+.41)/count;tt=np.linspace(0,1,39 if j<2 else 24)
    end=stop+(u**1.95)*[92,67,59,45,33,11][j]+U(-5,5)
    xx0=min(140,end+length*(1.025-.2*u)+U(-10,10))
    xx=(1-tt)*xx0+tt*end
    flow=u+.095*np.sin(pi*tt)+(.55-u)*.3*(1-tt)
    p=wing(xx,flow,s)
    p[:,2]+=(tt**2)*(u-.55)*[32,28,21,17,13,10][j]
    p[:,1]+=s*(1.1+j*1.12)
    dx=wing(xx+.05,flow,s)-wing(xx-.05,flow,s);dt=wing(xx,flow+.001,s)-wing(xx,flow-.001,s)
    no=unit(np.cross(dt,dx))*s
    w=wide*U(.76,1.0)
    pinion(n+' • pennor' if j<2 else n+' • täckfjädrar',p,no,w,U(5,10)+j*.65,np.random.choice([1,1,2,2,3]),s,2 if j<3 else 1,base=.40)
  for j in range(8):
   t=np.linspace(0,1,35)
   x=6-34*j*.22-t*(250-12*j);z=231+8.8*j-t*(108-1.75*j)-sin(j*3.4)*7*t
   y=103-(x/250)**2*43+6*np.sin(pi*t)+1.2*j-11*(1-t)**5
   pinion(n+' • slagpennor',xyz(x,y*s,z),unit(xyz(-.16,s,.02)),10.4+U(-1,3),U(3,6),[2,1,3][j%3],s,2,.48)
  for j in range(13):
   t=np.linspace(0,1,29)
   start=107-j*5.7
   x=start-t*U(114,156)
   z=228+j*8.6-t*U(52,71)+7*np.sin(t*pi)
   y=108+9*np.sin(t*pi)+2.4*t+U(-1,1)-.022*(z-264)**2*.012
   y+=np.sin(pi*t)*j*.32
   pinion(n+' • mellanlager',xyz(x,y*s,z),unit(xyz(-.1,s,.14)),U(10,15),U(4.5,8),[2,1,3][j%3],s,2,.34)
  for j in range(14):
   u=j/13;t=np.linspace(0,1,24)
   x=110-71*u-t*(81+u*19)
   z=338+U(-6,6)-u*2-t*(31+29*u)+np.sin(pi*t)*11
   y=82+u*24+t*(21-14*u)+U(-3,3)
   pinion(n+' • skulderfjädrar',xyz(x,y*s,z),unit(xyz(.13,s*.72,.69)),U(9,14),U(4,8),[1,2,3][j%3],s,1,.26)
def tail():
 for i in range(-6,7):
  a=i/6;t=np.linspace(0,1,41)
  x=-70-t*(236-53*abs(a)**1.5)
  y=a*(39+38*t)
  z=193-111*t-6*t*t-abs(a)*(21-36*t)+11*np.sin(t*pi)
  p=xyz(x,y,z)
  pinion('Kilformad stjärt',p,unit(xyz(-.45,a*.18,1)),15,4,1+(i%3),np.sign(a),2,.68)
 for i in range(-6,7):
  a=i/6;t=np.linspace(0,1,37);x=-61-t*(174-28*abs(a));y=a*(45+28*t)
  z=214-94*t+4*np.sin(t*pi)-9*abs(a)
  pinion('Stjärttäckare',xyz(x,y,z),unit(xyz(-.47,a*.24,1)),16,4,2+i%2,np.sign(a),2,.55)
def details():
 for s in [-1,1]:
  for j in range(24):
   t=np.linspace(0,1,14);a=U(.12,1.21)*s;z=U(376,396)-t*U(20,40)
   a=a+.25*s*t
   pinion('Hakfjädrar',body(z,a)+normal(z,a)*1.6,normal(z,a),U(3,6),U(5,9),1+j%3,s,1)
  for j in range(9):
   t=np.linspace(0,1,20);z=U(421,447)-t*U(18,34);x=B(z)[:,0]+U(8,21)-t*U(14,26)
   y=np.maximum(breadth(x,z),.4)+np.sin(pi*t)*3
   pinion('Nacke',xyz(x,s*y,z),unit(xyz(-.74,s*.47,.55)),U(3,6),U(7,11),1+j%3,s,1)
def legs():
 # drape over the fixed thigh covers
 for s in [-1,1]:
  for j in range(3):
   for i in range(11):
    t=np.linspace(0,1,16);x=-61+i*12+U(-3,3)-t*U(11,26)+8*j
    z=177+j*16-t*U(33,50)+.004*(x+7)**2
    y=96-((x+4)/19)**2-(np.maximum(0,166-z)/9)**2
    pinion('Lårfjädrar',xyz(x,y*s,z),unit(xyz((x+5)*.006,s,-.15)),U(7,11),U(4,8),np.random.choice([1,2,3]),s,1)
if __name__=='__main__':
 meshbody();coat();bill();face();wings();tail();legs();details();export()
