"""Kråkan M49. Reference pose in mm. Positive X forward, Y left, Z up.
Local coordinates on the top surface of the tilted tray, first coordinate toward the beak."""
from math import *
from pathlib import Path
import numpy as np, cadquery as c, csv
out=Path(__file__).resolve().parents[1]
F=out/'Delar';D=out/'Data';T=236.83465526431
A=29;ang=radians(A);h=3.2;w=9.8
def loc(v):return v.rotate((0,0,0),(0,1,0),A).translate((106,0,254))
def rev(v):return v.translate((-106,0,-254)).rotate((0,0,0),(0,1,0),-A)
def box(x,y,z,a,b,d):return c.Solid.makeBox(a,b,d,(x-a/2,y-b/2,z))
def cyl(x,y,z,d,H):return c.Solid.makeCylinder(d/2,H,(x,y,z))
def cone(x,y,z,d,e,H):return c.Solid.makeCone(d/2,e/2,H,(x,y,z))
def hexagon(x,y,z,af,H):
 r=af/sqrt(3)
 return c.Workplane('XY',origin=(x,y,z)).polyline([(r*sin(i*pi/3),r*cos(i*pi/3)) for i in range(6)]).close().extrude(H).val()
def nut(x,y,z):return hexagon(x,y,z,5.5,2.4).cut(cyl(x,y,z-1,3,5))
def screw_u(x,y):
 return cyl(x,y,-10.29,3,8.15).fuse(cone(x,y,-2.15,3,6.72,1.86)).cut(hexagon(x,y,-1.45,2,2)).clean()
def screw_d(x,y):
 return cyl(x,y,T-4.5,3,10).fuse(cyl(x,y,T-7.5,5.5,3)).cut(hexagon(x,y,T-8.5,2.5,2.6)).clean()
def washer(x,y):return cyl(x,y,T-4.5,7,.5).cut(cyl(x,y,T-5,3.2,2))
# each nut slides in horizontally from the outer side of its rail
lower=[99.,113.];upper=[-15.,3.5];bands=[-7.8,16.5]
def tray():
 o=c.Workplane().box(53.75,61.6,h).edges('|Z').fillet(2.4).val().translate((1.475,0,-h/2))
 notch=c.Workplane().box(14,14.2,6).edges('|Z').fillet(2.4).val().translate((-24,0,-1.6))
 o=o.cut(notch)
 o=o.fillet(3.35,[e for e in o.Edges() if abs(e.Center().x+25.4)<.01 and abs(abs(e.Center().y)-7.1)<.01])
 o=o.fuse(c.Workplane().box(2.45,49,4.2).edges('|Z').fillet(.8).val().translate((27.125,0,2.1))).clean()
 for s in (-1,1):
  for x in upper:
   o=o.cut(cyl(x,12*s,-h-1,3.5,h+2)).cut(cone(x,12*s,-1.9,3.5,7.5,2))
  for x in bands:
   o=o.cut(box(x,31.9*s,-h-1,3.8,4,h+2))
 # ease strap turns on the underside
 edges=[e for e in o.Edges() if e.geomType()=='LINE' and abs(e.Center().z+h)<.01 and abs(abs(e.Center().y)-29.9)<.01]
 assert len(edges)==4
 o=o.fillet(.75,edges)
 return loc(o)
def roof(x):return 254-(x-106)*tan(ang)-h/cos(ang)
def profile(x,y):return 106+x*cos(ang)+y*sin(ang),254-x*sin(ang)+y*cos(ang)
def rail():
 a,b=84,123
 r=c.Workplane('XZ',origin=(0,12+w/2,0)).polyline([(a,T),(b,T),(b,roof(b)),(a,roof(a))]).close().extrude(w).val()
 for x in lower:
  r=r.cut(cyl(x,12,T-.5,3.5,6.65)).cut(box(x,13.2,T+2.35,5.85,9.6,2.7))
 for x in upper:
  r=r.cut(loc(cyl(x,12,-11.05,3.5,9))).cut(loc(box(x,13.2,-8.7,5.85,9.6,2.7)))
 for x in bands:
  r=r.cut(loc(box(x,12,-5.1,3.65,14,2.2)))
 return r.clean()
def components():
 r=rail()
 d={'N49-01-Platta':tray()}
 for tag,s in [('V',1),('H',-1)]:
  y=12*s
  d['N49-02-Skena-'+tag]=r if s==1 else r.mirror('XZ')
  for j,x in enumerate(lower):
   v=tag+str(j+1)
   d['N49-03-M3x10-'+v]=screw_d(x,y);d['N49-04-Bricka-'+v]=washer(x,y)
   d['N49-05-Mutter-'+v]=nut(x,y,T+2.35)
  for j,x in enumerate(upper):
   v=tag+str(j+3)
   d['N49-06-Forsankt-'+v]=loc(screw_u(x,y));d['N49-05-Mutter-'+v]=loc(nut(x,y,-8.4))
 return d
def load(file):
 a=c.Assembly.load(str(file))
 return {k.split('/')[-1]:o.obj.moved(o.loc) for k,o in a.objects.items() if o.obj is not None}
def save(n,r):
 with (D/(n+'.csv')).open('w',newline='') as f:csv.writer(f,delimiter=';').writerows(r)
