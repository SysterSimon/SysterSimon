from paths import *
import cadquery as c
def rz(p,t):return p.rotate((0,0,0),(0,0,1),t)
def box(x,y,z,a,b,h,rad=0,along='Z'):
 v=c.Workplane().box(a,b,h)
 if rad:v=v.edges('|'+along).fillet(rad)
 return v.val().translate((x,y,z))
def tube(r,h,z,i=0):
 v=c.Workplane('XY',origin=(0,0,z)).circle(r)
 if i:v=v.circle(i)
 return v.extrude(h).val()
phi=degrees(atan2(*localframe(40)[1][0,[2,0]]))
def load(f):
 return rz(c.Shape.importBrep(str(out/'CAD'/f)).translate(tuple(-localframe(40)[0])).rotate((0,0,0),(1,0,0),-90).mirror('XY'),-phi)
def install(p,s):
 a=rz(p,phi-6*s).mirror('XY').rotate((0,0,0),(1,0,0),90).translate(tuple(localframe(40)[0]))
 return a if s==1 else a.mirror('XZ')
def cover(s):
 p=rz(load('Kapa40.brep'),s*6)
 p=p.fuse(tube(16,12,12.8,14.1)).clean()
 # new opening, and base for padded saddle
 p=p.fuse(box(0,18.25,15.95,15.8,8.5,3.4,.75).cut(tube(14.1,45,0)))
 p=p.cut(box(0,17,20.5,15.2,15,5.7,.85,'Y'))
 for i in [-1,1]:
  p=p.cut(box(i*8,19.5,16,2,3.2,8,.35))
 p=p.clean()
 outp={}
 for j,key in [(1,'70-Sadel'),(-1,'71-Rygg')]:
  sh=p.intersect(box(0,j*25.1,27,90,50,80)).clean()
  assert len(sh.Solids())==1 and sh.isValid(),key
  outp[key]=sh.Solids()[0]
 return outp
def fastening():
 cap=box(0,19.5,21.0,13.4,5.4,1.6,.6)
 base=box(0,19.5,17.875,13.4,5.4,.45)
 pad=box(0,19.5,19.9,13.4,5.4,.6)
 tape=tube(16.35,5,7,16)
 belt=box(0,19.5,18.025,15.8,2.5,9.15,1.1,'Y').cut(box(0,19.5,18.025,14.25,5,7.55,.07,'Y'))
 belt=belt.fuse(box(-4.2,19.5,23.5,4.6,3.8,3.4,.6)).clean()
 return {'72-Brygga':cap,'73-Bas':base,'74-Mellanlagg':pad,'75-Band':belt,'76-Lindning':tape}
if __name__=='__main__':
 for s in [1,-1]:
  parts={**cover(s),**fastening()}
  for k,o in parts.items():
   print(s,k,round(o.Volume(),1),o.isValid())
   for j,b in parts.items():
    if j<k:
     val=o.intersect(b).Volume()
     if val>1e-5:print('overlap',k,j,val)
