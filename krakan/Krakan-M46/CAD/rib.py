from pathlib import Path
import numpy as np,csv,math
from scipy.interpolate import LinearNDInterpolator,CubicSpline,PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation
root=Path(__file__).resolve().parents[1]
v=np.load(root/'CAD/stycke1.npz')
mt=LinearNDInterpolator(v['q'].reshape(-1,2),v['v'].reshape(-1,3))
theta=np.deg2rad(14.200166306447722)
M=np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
pin=np.array([37.69735565,60.20446916])
holes=np.array([[x,y] for y in [-3.6,3.6] for x in [5,11]])@M+pin
pivot=np.array([85,82,322])
axis=np.array([.5,np.sqrt(.75),0.])
arm=np.loadtxt(root/'Data/Vingstag.csv',skiprows=1,delimiter=';')
prof=CubicSpline([39,50,72,110,142,180,228,270,308],[60.5,62.2,62,57,53,43,29,18,12.7],bc_type=((1,.25),(1,-.03)))
width=PchipInterpolator([39,55,90,160,230,282,308],[15,16,16,14,10,7.5,6])
def ribbon(x,sign):return np.stack([x,prof(x)+sign*width(x)/2],axis=-1)
def cap(x,d):
 a=np.linspace(0,np.pi,49);return np.c_[x+d*np.sin(a)*width(x)/2,prof(x)+d*np.cos(a)*width(x)/2]
X=np.linspace(39,308,270)
outline=np.vstack([ribbon(X[:-1],1),cap(308,1)[:-1],ribbon(X[:0:-1],-1),cap(39,-1)[:-1]])
def area2d(z):return abs(np.sum(z[:,0]*np.roll(z[:,1],1)-z[:,1]*np.roll(z[:,0],1)))*.5
area=area2d(outline)-np.pi*1.6**2
def unit(u):return u/np.linalg.norm(u,axis=-1,keepdims=True)
B=np.array([[-np.sqrt(.75),.5,0],[0,0,1],axis])
world=lambda a:np.array(a)@B+pivot
local=lambda a:(np.array(a)-pivot)@B.T
def flat(x):
 y=CubicSpline([54,61,73,90,120,160,210,270,308],[64.33,65.3,64.5,62,56,48,34,18,12.7],bc_type=((1,.25),(1,-.03)))(x)
 return np.column_stack((x,y))
def vec(a):
 v=mt(a)
 du=mt(a+[.3,0])-mt(a-[.3,0]);dv=mt(a+[0,.3])-mt(a-[0,.3])
 n=unit(np.cross(du,dv))
 return v,n
q=flat(np.arange(54,309))
P,N=vec(q)
def curve(offset=2.6):
 T=np.arange(0,len(q),1)
 a=local(P+offset*N)
 frame=[0,18,34,51,68,88,107,130,155,182,210,236,254]
 path=a[frame].copy()
 path[0]=[15,0,18.55]
 inc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
 cs=CubicSpline(inc,path,bc_type=((1,[1,0,0]),'natural'))
 ts=np.linspace(0,inc[-1],700);pts=world(cs(ts))
 return np.vstack([world([[1.5,0,18.55],[14,0,18.55]]),pts])
if __name__=='__main__':
 from scipy.spatial import cKDTree
 x=curve();tr=cKDTree(x);gap,idx=tr.query(P)
 u=x[2:];d=np.gradient(u,axis=0);dd=np.gradient(d,axis=0)
 R=np.linalg.norm(d,axis=1)**3/np.linalg.norm(np.cross(d,dd),axis=1)
 print('length',np.linalg.norm(np.diff(x,axis=0),axis=1).sum(),'radius',min(R))
 print('gaps',gap.min(),gap.max())
 print(np.round(np.c_[q[:30:3],local(P[:30:3]),local(x[idx[:30:3]]),gap[:30:3]],2))
