from clearance import *
d=dict(np.load(geo/'Bojd.npz'))
names=sorted(n for n in d if '.' not in n)
rows=[]
for side,sign in [('V',1),('H',-1)]:
 group={'Tyg':merge([side+'Tyg']),'Rörfäste':merge([side+'Rörfäste'])}
 for name in names:
  o=obj((d[name]*[1,sign,1]).astype('f'),d[name+'.f'][:,::sign].copy())
  for n,b in group.items():
   val=gap(o,b,None)
   rows.append([side,name,n,round(val,4)])
  group[name]=o
save('Inre.csv','Sida;Del;Mot;Spel mm',rows)
for what in ['Tyg','Rörfäste','Övriga']:
 print(what,min((r for r in rows if (what==r[2] if what!='Övriga' else r[2] in names)),key=lambda r:r[3]))
