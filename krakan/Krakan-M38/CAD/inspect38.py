import os,cadquery as c
from pathlib import Path
src=Path(__file__).resolve().parents[2]/'Krakan-M37'
out=Path(__file__).resolve().parents[1]
X,Z=13.71319136647753,214.33465526431058
def box(s):
 b=s.BoundingBox()
 return [round(x,3) for x in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)]
if __name__=='__main__':
 a=c.Assembly.load(str(src/'Krakan-M37.step'))
 for k,m in a.objects.items():
  if m.obj is None:continue
  name=k.split('/')[-1];s=m.obj.moved(m.loc).translate((-X,0,-Z));x,u,y,v,z,w=box(s)
  if u<-12 or x>12 or v<32 or y>80 or z>13 or w<-13:continue
  print(name,box(s),round(s.Volume(),2))
  s.exportBrep(str(out/'CAD'/(name+'.brep')))
  if name.startswith('K-V-') and any(t in name for t in ['05-','04-MG','06-D','51-','18-','52-']):
   print(sorted({(f.geomType(),tuple(box(f))) for f in s.Faces() if f.Area()>9 and box(f)[3]>30 and box(f)[0]<8 and box(f)[1]>-8 and box(f)[4]<8 and box(f)[5]>-8})[:25])
