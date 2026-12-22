from avstand import *
from k17 import move
import os
ref=out.parent/'Krakan-M47'
S=Path(os.environ['S'])
def vil(v):
 x,z=move(25)[4]+[13.713191366,172.334655264]
 return v.translate((-x,0,-z)).rotate((0,0,0),(0,1,0),-15).translate((32,0,50))
def shoe():
 z=123.28796959899357
 return c.importers.importStep(str(D/'59B-Stjartsko.step')).val().translate((0,0,-4.8)).rotate((0,0,0),(0,1,0),degrees(atan2(239,222-z))).translate((-275,0,z))
def col(k):
 if k.startswith('N49-Band'):return (.12,.8,.69,.65)
 if k.startswith('N49-01'):return (.03,.59,.56)
 if k.startswith('N49-02'):return (.96,.51,.1)
 if k.startswith('N49-05'):return (.72,.53,.26)
 if k.startswith('N49-'):return (.57,.62,.68)
 if k.startswith('N-Hals'):return (.05,.57,.60,.25)
 if k.startswith('Q-'):return (.96,.30,.11)
 if k.startswith('E-10'):return (.18,.26,.38)
 return (.27,.38,.49)
def export(name,dest,items):
 a=c.Assembly(name=name)
 for n,p in items.items():a.add(p,name=n,color=c.Color(*col(n)))
 a.export(str(dest))
 check=load(dest)
 assert len(check)==len(items) and all(t.isValid() and len(t.Solids())==1 for t in check.values())
 return check
def checktools(d):
 rows=[['Verktyg','Närmaste granskade detalj','Nominellt avstånd mm']]
 for x in lower:
  for y in [-12,12]:
   tool=cyl(x,y,T-104.1,8,100)
   q=[]
   for n,o in d.items():
    if n=='E-10-Platta' or n.startswith(('N49','Q-')):continue
    a=o.BoundingBox()
    if a.zmin>T-4 or a.zmax<T-107 or a.xmin>x+19 or a.xmax<x-19 or a.ymin>y+19 or a.ymax<y-19:continue
    q.append((o.distance(tool),n))
   z,k=min(q,default=(15,'Ingen inom 15 mm'))
   print(x,y,z,k)
   assert z>0
   rows.append([str(x)+','+str(y),k,round(z,3)])
 save('Verktyg',rows)
def small():
 parts=components();ass=export('Nackfaste-M49',out/'Nackfaste-M49.step',parts)
 d=load(out.parent/'Krakan-M48'/'Data/Bas.step')
 ds={n:o for n,o in d.items() if n.startswith(('E-10-Platta','W-','Q-Hals','Q-HoftH'))}
 ds=ds|parts|straps()|{'N-Halsvolym':loc(box(0,0,0,50,60,165))}
 export('Nackmodul-M49',out/'Inpassning-M49.step',ds)
 for k,v in ds.items():
  if not k.startswith('Q-'):v.exportStl(str(S/(k+'.stl')),.005,.06)
 print('Small models ready',flush=True)
def full():
 rows=[['Fil','Antal solider','Nya komponenter','Kil borttagen','Glapp stjärtsko mot rör mm','Skärning sko/rör mm3','Z sko','Z däck V','Z däck H']]
 for name in ['Mekanik','Vilolage']:
  a=c.Assembly.load(str(ref/(name+'-M47.step')))
  unit=c.Assembly(name=name+'-M49')
  conv=vil if name=='Vilolage' else lambda v:v
  base={}
  for k,o in a.objects.items():
   if o.obj is None:continue
   tag=k.split('/')[-1]
   if tag in ['N-Kil','59-Sko']:continue
   r=o.obj.moved(o.loc);base[tag]=r
   unit.add(r,name=tag,color=o.color)
  if name=='Mekanik':checktools(base)
  for k,r in (components()|{'59B-Sko':shoe()}).items():unit.add(conv(r),name=k,color=c.Color(*col(k)))
  path=out/(name+'-M49.step')
  unit.export(str(path))
  print(name,'exported',flush=True)
  d=load(path)
  assert len(d)==415
  assert all(q.isValid() and len(q.Solids())==1 for q in d.values())
  shoevol=d['59B-Sko'];rod=d['58-Ror'];gap=shoevol.distance(rod)
  vs=shoevol.intersect(rod).Volume()
  assert vs<.00001 and abs(gap-.10)<.005
  low=[d[k].BoundingBox().zmin for k in ['59B-Sko','V-07-Dack','H-07-Dack']]
  if name=='Vilolage':
   assert max(abs(z) for z in low)<.005 and min(q.BoundingBox().zmin for q in d.values())>-.01
  rows.append([name,len(d),len([k for k in d if k.startswith('N49-')]),int('N-Kil' not in d),gap,vs,*low])
  print(rows[-1],flush=True)
 save('Aterimport',rows)
if __name__=='__main__':small();full()
