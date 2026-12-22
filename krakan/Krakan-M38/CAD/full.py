from nav import *
def mass():
 rows=list(csv.reader((src/'Data/Massor.csv').open(),delimiter=';'))
 for side in 'VH':
  for k,o in new.items():
   row=next(a for a in rows if a[0]==('19 ' if k[:2]=='05' else 'K-')+side+'-'+k)
   p=to_world(o.rotate((0,0,0),(0,1,0),25*62/22),side)
   rho=.00785 if k.startswith("18") else .0027
   row[4:]=[p.Volume()*rho,*p.Center().toTuple(),p.matrixOfInertia(p)[1][1]*rho,"M38 stål 7,85" if rho>.007 else "M38 Al 2,70"]
 print('massa',sum(float(a[4]) for a in rows[1:]),flush=True)
 with open(out/'Data/Massor.csv','w') as f:csv.writer(f,delimiter=';').writerows(rows)
if __name__=='__main__':
 mass()
 tree=c.Assembly.load(str(src/'Krakan-M37.step'))
 ass=c.Assembly(name='Krakan-M38')
 changed=0
 for k,v in tree.objects.items():
  if v.obj is None:continue
  name=k.split('/')[-1];p=v.obj.moved(v.loc)
  if name.startswith(('K-V-','K-H-')) and name[4:] in new:
   print('replacing',name,p.Volume(),flush=True)
   p=to_world(new[name[4:]],name[2]);changed+=1
  ass.add(p,name=name,color=v.color)
 assert changed==6
 ass.export(str(out/'Krakan-M38.step'))
 for path,n in [(out/'Krakan-M38.step',357),(out/'Koppling.step',8),*[(p,1) for p in (out/'STEP').glob('*.step')]]:
  shapes=c.importers.importStep(str(path)).solids().vals();print(path.name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
  assert len(shapes)==n and all(u.isValid() for u in shapes)
