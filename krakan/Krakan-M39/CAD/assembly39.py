from joints import *
parts=make()
d=list(csv.reader((src/'Data/Massor.csv').open(),delimiter=';'))
mapping={r[0]:r for r in d[1:]}
changes={};bom=[]
for t,i in [('V',1),('H',-1)]:
 for k,p in parts.items():
  g=mirror(p,t);n=name(k,t);changes[n]=g
  label=(('L_' if i==1 else 'R_')+k) if k.startswith('01') else ('09 '+t+'-'+k if k.startswith('09') else n)
  group='L' if k[:2] in ('09','65') else 'G' if k.startswith('25') else 'S'
  a,u,w=turn(group,radians(40),i)
  x,y,z=g.Center().toTuple();x,z=u+rot(-a)@([x,z]-w)
  mat,rho=material(k);m=g.Volume()*rho/1000;I=g.matrixOfInertia(g)[1][1]*rho/1000
  category=mapping[label][1] if label in mapping else 'Led'
  row=[label,category,i,group,m,x,y,z,I,'M39 '+mat]
  if label in mapping:
   print(label,np.round(np.array([m,x,y,z])-np.array(mapping[label][4:8],float),3),flush=True)
   mapping[label][:]=row
  else:
   assert int(k[:2])>=65
   d.append(row)
  bom.append([t,k,mat,round(m,4),*np.round(g.Center().toTuple(),4)])
print('mass',sum(float(a[4]) for a in d[1:]),flush=True)
for path,rows in [('Massor',d),('Delar',[['Sida','Del','Material','Vikt g','X','Y','Z']]+bom)]:
 with open(out/('Data/'+path+'.csv'),'w') as f:csv.writer(f,delimiter=';').writerows(rows)
tree=c.Assembly.load(str(src/'Krakan-M38.step'))
ass=c.Assembly(name='Krakan-M39');subs=0
for k,v in tree.objects.items():
 if v.obj is None:continue
 n1=k.split('/')[-1];p=v.obj.moved(v.loc)
 if n1 in changes:
  subs+=1
  t=n1[2] if n1.startswith('K-') else n1[0];k=n1[4:] if n1.startswith('K-') else n1[2:]
  if k[:2] in ['01','09','25']:
   ref=mirror(load(name(k,'V')),t)
   print('Check',n1,p.Volume(),ref.Volume(),np.array(p.Center().toTuple())-ref.Center().toTuple(),flush=True)
   if t=='H':p.exportBrep('H-'+k+'.brep')
  p=changes.pop(n1)
 ass.add(p,name=n1,color=v.color)
assert subs==10
for n,p in changes.items():ass.add(p,name=n,color=c.Color('black') if n[2:4] in ['65','68'] else c.Color('gray'))
ass.export(str(out/'Krakan-M39.step'))
for path,n in [(out/'Krakan-M39.step',369),(out/'Hasled.step',11),*[(p,1) for p in (out/'STEP').glob('*.step')]]:
 shapes=c.importers.importStep(str(path)).solids().vals();print(path.name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
 assert len(shapes)==n and all(u.isValid() for u in shapes)
