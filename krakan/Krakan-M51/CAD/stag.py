"""Equivalent planar pitch relay for packaging. Dimensions are explicit assumptions, not a reconstruction of user hardware."""
from krage import *
from scipy.optimize import brentq
K=np.array([-5.,0.,39.]); arm=10.;J=np.array([-15.,0.,-6.])
def joints(h,a,r=10.,b=15.):
 # Upper joint offset at neutral and lower spindle. Keep first pose vertical.
 H=np.array([0.,0.,h]);A=H+ry(a)@np.array([-b,0.,-6.])
 P=K.copy();P[0]=-b+r
 L=h-6-P[2]
 def low(t):return P+ry(t)@[-r,0.,0.]
 beta=brentq(lambda t:np.linalg.norm(A-low(t))-L,-60,75)
 B=low(beta)
 v=(A-B)/L;d=np.linalg.norm(np.cross(A-H,v));e=np.linalg.norm(np.cross(B-P,v))
 return A,B,P,beta,L,d,e
def rods(h,a):
 A,B,P,beta,L,d,e=joints(h,a)
 return [(A+[0,y,0],B+[0,y,0],P+[0,y,0]) for y in [-13,13]]
def w(v):return O+T@v
def ballmesh(pt,r):
 t=trimesh.creation.icosphere(subdivisions=2,radius=r);t.apply_translation(pt);return t
def bar(a,b,r):
 return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=28)
def checks():
 shell=merge_objs(list(bodies(trimesh.load_mesh(D/'41B-Krage.stl'))))
 head=headparts()
 rows=[];rat=[]
 for h in [160,165,170]:
  for a in np.arange(0.,17.51,.25):
   A,B,P,beta,L,d,e=joints(h,a)
   one=[]
   for V,U,W in rods(h,a):
    part=trimesh.util.concatenate([bar(w(V),w(U),1),ballmesh(w(V),3.5),ballmesh(w(U),3.5),bar(w(U),w(W),2)])
    mesh=sect(part)
    one.append([gap(mesh,shell),gap(mesh,head[0],ht(h,a,0,0)[0]),gap(mesh,head[1],ht(h,a,0,0)[1]),float(np.min([25,30]-abs((part.vertices-O)@T)[:,:2]))])
   rows.append([h,a,beta,L,*A[[0,2]],*B[[0,2]],d,e,*np.min(one,0)])
  for r,b in product([9.,10.,11.],[12.,15.,18.]):
   A,B,P,beta,L,d,e=joints(h,17.5,r,b)
   rat.append([h,r,b,beta,d,e])
 save('Stag.csv','Längd;Nick;Hornvinkel;Staglängd;Övre X;Övre Z;Nedre X;Nedre Z;Hävarm uppe;Hävarm nere;Till skal;Till modellhuvud inkl provsadel;Till undernäbb;Till sidor av 60x50',rows)
 save('Havarm.csv','Längd;Hornradie;Övre offset X;Hornvinkel;Hävarm uppe;Hävarm nere',rat)
 print('min',np.min(rows,0));print('max',np.max(rows,0));print('sensitivity',np.min(rat,0),np.max(rat,0))
if __name__=='__main__':checks()
