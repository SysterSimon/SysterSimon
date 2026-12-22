from system17 import *
import cadquery as c
X,Z=13.71319136647753,172.33465526431058
O=np.array([X,Z])
def load(n):return c.Shape.importBrep(str(out/'CAD'/('K-V-'+n+'.brep')))
base=load('02-Sida')
sect=load('07-Sektor')
def angle(d):return sect.rotate((X,0,Z),(X,1,Z),40-d)
n=np.array([.5643164626316043,-.8255585563743818])
u=np.array([-n[1],n[0]])
def uv(p):return (np.array(p)[[0,2]]-O)@np.column_stack([u,n])
def coord(x,z):return O+x*u+z*n
def prism(p,ya,yb):
 return c.Workplane('XZ',origin=(0,yb,0)).polyline([tuple(k) for k in p]).close().extrude(yb-ya).val()
def make():
 # Bridge across the existing slot. Use the actual line of the sector flank.
 def xy(x,l):return [x,Z+((x-X)*n[0]-l)/u[0]]
 bridge=prism([xy(x,z) for x,z in [(28,-1.7),(41,-1.7),(41,10),(28,10)]],45.5,50.5)
 wall=base.fuse(bridge).clean().Solids()[0]
 edges=[]
 for e in wall.Edges():
  x,y,z=e.Center().toTuple();U,V=uv([x,y,z])
  if abs(e.Length()-5)<.00001 and abs(y-48)<.001 and min(abs(x-29),abs(x-40))<1e-4 and min(abs(V+1.7),abs(V-10))<1.e-4:edges.append(e)
 assert len(edges)==4
 wall=wall.fillet(1.7,edges)
 stop=prism([coord(i,j) for i,j in [(17,0),(28,0),(28,8.5),(17,8.5)]],38.25,45.5)
 stop=stop.fillet(.8,[e for e in stop.Edges() if abs(e.Length()-7.25)<.001])
 wall=wall.fuse(stop).clean().Solids()[0]
 fil=[e for e in wall.Edges() if abs(e.Center().y-45.5)<.001 and 16.9<=uv(e.Center().toTuple())[0]<=28.1 and -.1<=uv(e.Center().toTuple())[1]<=8.6]
 assert len(fil)==8
 wall=wall.fillet(.80,fil)
 rib=prism([coord(i,j) for i,j in [(5.9,-1),(27,-1),(27,7.2),(5.9,3.8)]],50.5,59.5)
 rib=rib.fillet(1.2,[e for e in rib.Edges() if abs(e.Length()-9)<.001 and uv(e.Center().toTuple())[0]>26])
 wall=wall.fuse(rib).clean().Solids()[0]
 return wall
if __name__=='__main__':
 wall=make()
 print(wall.isValid(),(wall.Volume()-base.Volume())*.00127)
 add=wall.cut(base)
 for k in [24.5,24.8,25,25.1,25.25,26,30,35,40,45,65]:
  a=angle(k)
  print(k,a.distance(add),a.intersect(add).Volume())
 print('face',[(f.Area(),f.Center().toTuple()) for f in wall.Faces() if f.geomType()=='PLANE' and np.linalg.norm(np.array(f.normalAt().toTuple())[[0,2]]+n)<.001])
 wall.exportStep('side.step');wall.exportBrep('side.brep');add.exportBrep('add.brep')
