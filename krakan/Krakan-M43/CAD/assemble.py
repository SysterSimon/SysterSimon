from guard import *
from groups import *
src=out.parent/'scratch/m42/geo'
ass=c.Assembly(name='Krakan-M43')
def color(n):
 if n[2:4]=='77':return (.75,.41,.13)
 if n[2:4] in ['70','71','72']:return (.11,.26,.29)
 if n.startswith('Q-'):return (.2,.45,.5)
 return {'K':(.28,.35,.40),'H':(.15,.16,.18),'S':(.20,.24,.29),'P':(.81,.55,.25),'L':(.28,.43,.48),'G':(.90,.92,.92)}[group(n)]
for f in sorted(src.glob('*.brep'))+sorted(Path('viz').glob('*.brep')):
 n=f.stem
 if n in ['V-15-Motorhatt','H-15-Motorhatt','Q-HjulV','Q-HjulH']:continue
 p=c.Shape.importBrep(str(f));ass.add(p,name=n,color=c.Color(*color(n)))
assert len(ass.children)==393
ass.export(str(out/'Krakan-M43.step'))
with open(out/'Data'/'Solider.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['STEP','Solider','Ogiltiga'])
 for path in [*sorted((out/'Delar').glob('*.step')),*sorted(out.glob('*.step'))]:
  shapes=c.importers.importStep(str(path)).solids().vals();bad=sum(not p.isValid() for p in shapes)
  print(path.name,len(shapes),bad,flush=True)
  w.writerow([path.name,len(shapes),bad]);assert bad==0
