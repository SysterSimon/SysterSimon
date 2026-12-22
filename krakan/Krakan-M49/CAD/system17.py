"""Planar body groups. Nominal chassis frame in mm at 65 degrees. Angles in radians."""
from pathlib import Path
import numpy as np,json,csv
from math import *
from k17 import move
out=Path(__file__).resolve().parents[1]
A=np.array([13.713191366,172.334655264])
def q(a):return A+move(degrees(a))
F=q(radians(65))
def turn(n,a,i):
 b=q(a)
 if n=='K':return 0.,A,A
 if n=='P':return (a-radians(65))*62/22,A+[0,42],A+[0,42]
 if n=='H':return 0.,F[4],b[4]
 u,v={'S':(4,2),'L':(0,2),'G':(1,3)}[n]
 t=F[v]-F[u];z=b[v]-b[u]
 return atan2(t[1]*z[0]-t[0]*z[1],t@z),F[u],b[u]
def rot(t):return np.array([[cos(t),sin(t)],[-sin(t),cos(t)]])
def pieces(battery=0):return list(csv.reader(open(out/"Data"/"Massor.csv"),delimiter=";"))[1:]
def clusters(battery=0):
 d=pieces(battery);grp={}
 for r in d:
  m,x,y,z,I=map(float,r[4:9]);i=int(r[2]) if r[3]!='K' else 0
  grp.setdefault((r[3],i),[]).append([m,x,y,z,I])
 ret={}
 for k,p in grp.items():
  m,x,y,z,I=np.array(p).T
  C=np.average(np.array(p)[:,1:4],weights=m,axis=0)
  if k[0]=='H':C[[0,2]]=F[4]
  inertia=sum(I+m*((x-C[0])**2+(z-C[2])**2))
  ret[k]=[m.sum(),C,inertia]
 return ret
def state(grp,l,r):
 v=[]
 for (n,i),(m,C,I) in grp.items():
  a=l if i>=0 else r
  ang,old,new=turn(n,a,i);x,z=rot(ang)@(C[[0,2]]-old)+new
  v.append([m,x,C[1],z,I,ang])
 return np.array(v)
def static(grp,l,r):
 a=state(grp,l,r)
 x,y,z=np.average(a[:,1:4],weights=a[:,0],axis=0)
 u=(90+y)/180
 L=q(l)[4];R=q(r)[4];dx,dz=[x,z]-u*L-(1-u)*R
 theta=atan2(-dx,dz)
 d=rot(theta)@(L-R)
 return [x,y,z,dx,dz,degrees(theta),u*100,d[1],d[0],hypot(dx,dz)]
