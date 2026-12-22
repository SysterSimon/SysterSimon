"""Circular cable envelopes. Parallel transport prevents twists at inflection points."""
import cadquery as c, numpy as np,math
from pathlib import Path
from scipy.interpolate import CubicSpline,make_interp_spline
from OCP.Geom import Geom_BSplineSurface
from OCP.gp import gp_Pnt
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array2OfReal,TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
def col(arr,cls=TColStd_Array1OfReal):
 x=cls(1,len(arr))
 for k,v in enumerate(arr):x.SetValue(k+1,v.item() if hasattr(v,'item') else v)
 return x
def strand(pts,r):
 path=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
 p=CubicSpline(path,pts)
 d=np.linspace(0,path[-1],1+int(np.ceil(path[-1]/.75)))
 N=p(d,1);N/=np.linalg.norm(N,axis=1)[:,None]
 X=np.zeros_like(N);X[0]=np.cross(N[0],np.eye(3)[np.argmin(abs(N[0]))]);X[0]/=np.linalg.norm(X[0])
 for j in range(1,len(N)):
  P,Q=N[j-1:j+1]
  X[j]=X[j-1]-(Q+P)*(Q@X[j-1])/(1+P@Q)
 Y=np.cross(N,X)
 a=np.array([1,1,0,-1,-1,-1,0,1,1])
 b=np.array([0,1,1,1,0,-1,-1,-1,0])
 pts=p(d)[:,None,:]+r*(X[:,None,:]*a[None,:,None]+Y[:,None,:]*b[None,:,None])
 sp=make_interp_spline(d,pts,k=3)
 nc=len(sp.c)
 poles=TColgp_Array2OfPnt(1,9,1,nc);weights=TColStd_Array2OfReal(1,9,1,nc)
 for k,s in enumerate(sp.c):
  for j,u in enumerate(s):
   poles.SetValue(j+1,k+1,gp_Pnt(*u));weights.SetValue(j+1,k+1,math.sqrt(.5) if j%2 else 1.)
 v,m=np.unique(sp.t,return_counts=True)
 surface=Geom_BSplineSurface(poles,weights,col(range(5)),col(v),col([3,2,2,2,3],TColStd_Array1OfInteger),col(m,TColStd_Array1OfInteger),2,3)
 f=c.Face(BRepBuilderAPI_MakeFace(surface,1.e-7).Face())
 caps=[c.Face.makeFromWires(c.Wire.assembleEdges([e])) for e in f.Edges() if e.IsClosed()]
 assert len(caps)==2
 sol=c.Solid.makeSolid(c.Shell.makeShell([f]+caps))
 assert sol.isValid()
 return sol
if __name__=='__main__':
 import os
 f=Path(os.environ['S'])/'sample.step'
 for src in ['V6','H6','H2']:
  z=np.load(Path(__file__).resolve().parents[1]/'Data/C40.npz')
  p=strand(z[src],float(z[src+'r']));p.exportStep(str(f))
  re=c.importers.importStep(str(f)).val()
  print(src,p.Volume(1.e-6),re.Volume(1.e-6),re.isValid(),p.Volume(),flush=True)
