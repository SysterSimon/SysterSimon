from math import *
import cadquery as c
def ring(r,z,h,ri=0,x=0,y=0):
 p=c.Workplane('XY',origin=(x,y,z)).circle(r)
 if ri:p=p.circle(ri)
 return p.extrude(h)
def rim():
 a=ring(43,78,19,40.8).union(ring(23.55,78,19,19)).cut(ring(21,80,22))
 a=a.union(ring(41,78,3.8,23.3))
 for j in range(8):
  b=pi*j/4;w=6.6 if j%2 else 2.6
  rib=c.Workplane().box(18.9,w,15.4).translate((31.95,0,89.3))
  if j%2:rib=rib.union(ring(5.5,81.6,15.4,0,33.5,0))
  a=a.union(rib.rotate((0,0,0),(0,0,1),degrees(b)))
 a=a.edges('|Z').filter(lambda e:14<e.Length()<15.5).fillet(1.0)
 for j in range(4):
  b=j*pi/2
  a=a.cut(ring(1.725,77,22,0,33.5*cos(b+pi/4),33.5*sin(b+pi/4)))
  for k in (-1,1):
   t=b+k*pi/8
   a=a.cut(ring(4.05,77,22,0,32*cos(t),32*sin(t)))
  for k in (-1,1):
   t=b+k*pi/16
   a=a.cut(ring(2.42,77,6,0,27.2*cos(t),27.2*sin(t)))
 return a
def tower():
 # local axial coordinate y follows +Z before installation
 def hexagon(z,ht,w):
  return c.Workplane('XY',origin=(0,0,z)).polygon(6,w/cos(pi/6)).extrude(ht)
 a=ring(3.99,51,1.15).union(hexagon(52.14,5.25,6.6)).cut(ring(1.66,49,10))
 from k17 import move
 x,y=move(40)[1]-[0,42]
 b=ring(12.6,52.15,1.05).union(ring(8.15,53.15,4.50,0,x,y)).cut(hexagon(51.5,7,6.68))
 d=ring(12.6,57.65,1.85,1.7)
 bolt=ring(1.5,39.5,20).union(ring(2.75,59.5,3))
 return a,b,d,bolt
def guide():
 # tangential blend to large eye and 8.6 mm web
 from k17 import L
 a=ring(11.9,0,4).union(ring(5.,0,4,0,L))
 a=a.union(c.Workplane('XY').polyline([(3,-10.65),(25,-4.5),(L,-4.3),(L,4.3),(25,4.5),(3,10.65)]).close().extrude(4))
 a=a.cut(ring(8.24,-1,6)).cut(ring(1.65,-1,6,0,L))
 return a
if __name__=='__main__':
 for q in [rim(),guide(),*tower()]:
  print(q.val().Volume(),q.val().isValid(),len(q.val().Solids()),flush=True)
