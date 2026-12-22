from ledning import *
from k17 import move
from route import strand
import trimesh
ref=out.parent/'Krakan-M49'
def vil(v):
 x,z=move(25)[4]+[13.713191366,172.334655264]
 return v.translate((-x,0,-z)).rotate((0,0,0),(0,1,0),-15).translate((32,0,50))
def col(n):
 for p,c1 in [('60B-Mutter',(.73,.53,.27)),('60B-Skruv',(.66,.7,.76)),('E-10',(.17,.28,.43)),('Q-',(.99,.33,.06)),('58-',(.16,.18,.22)),('59B-',(.24,.34,.43))]:
  if n.startswith(p):return c1
 return (.02,.61,.60)
def build():
 cable,r=path(points)
 wire=strand(cable,1.1)
 d=items()|{'Q-HoftV':wire}
 assert wire.isValid()
 print('Wire',wire.Volume(),min(r))
 for k,v in d.items():
  if k=='Q-HoftV':
   mesh=coil(cable)
   m0=trimesh.Trimesh(mn.getNumpyVerts(mesh),mn.getNumpyFaces(mesh.topology))
   m0.export(S/(k+'.stl'))
  else:v.exportStl(str(S/(k+'.stl')),.005,.06)
 rows=[['Fil','Antal solider','N49','Rör mot sko mm','Rör mot sadel mm','Z sko','Z däck V','Z däck H','Z min']]
 for name in ['Mekanik','Vilolage']:
  a=c.Assembly.load(str(ref/(name+'-M49.step')))
  unit=c.Assembly(name=name+'-M50')
  conv=vil if name=='Vilolage' else lambda v:v
  base={}
  for k,o in a.objects.items():
   if o.obj is None:continue
   tag=k.split('/')[-1]
   if tag in ['60-Sadel','E-10-Platta','Q-HoftV']:continue
   v=o.obj.moved(o.loc);base[tag]=v
   unit.add(v,name=tag,color=o.color)
  if name=='Mekanik':
   group=c.Assembly(name='Stjartfaste-M50')
   for k,v in (d|{n:base[n] for n in ('58-Ror','59B-Sko')}).items():
    group.add(v,name=k,color=c.Color(*col(k)))
    if k not in d:v.exportStl(str(S/(k+'.stl')),.005,.055)
   for k in ('K-V-22-Kabel','E-Badd','E-Band-1'):base[k].exportStl(str(S/(k+'.stl')),.005,.055)
   group.export(str(out/'Stjartfaste-M50.step'))
   g1=load(out/'Stjartfaste-M50.step')
   assert len(g1)==11 and all(v.isValid() and len(v.Solids())==1 for v in g1.values())
   print('Local ok')
  for k,v in d.items():unit.add(conv(v),name=k,color=c.Color(*col(k)))
  file=out/(name+'-M50.step')
  unit.export(str(file))
  print(name,'exported')
  check=load(file)
  print(len(check),[n for n,v in check.items() if not (v.isValid() and len(v.Solids())==1)])
  assert len(check)==421 and all(v.isValid() and len(v.Solids())==1 for v in check.values())
  rod=check['58-Ror']
  gaps=[rod.distance(check[k]) for k in ['59B-Sko','60B-Sadel']]
  assert max(abs(g-.1) for g in gaps)<.005
  low=[check[k].BoundingBox().zmin for k in ['59B-Sko','V-07-Dack','H-07-Dack']]
  low.append(min(v.BoundingBox().zmin for v in check.values()))
  if name=='Vilolage':assert max(abs(z) for z in low)<.005
  rows.append([name,len(check),sum(k.startswith('N49-') for k in check),*gaps,*low])
  print(rows[-1])
 save('Aterimport',rows)
if __name__=='__main__':build()
