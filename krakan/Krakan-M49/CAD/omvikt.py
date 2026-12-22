from faste import *
def read(name):return list(csv.reader(open(D/name),delimiter=';'))
src=read('Grundmassa.csv')
def grams(rows):return sum(float(r[4]) for r in rows[1:])
old=grams(src);r=[t for t in src if t[0] not in ('12-Kil','Halsfästen')]
ps=read('Skivning.csv')
d=components();v=0;z=0
for k,p in d.items():
 if k.startswith('N49-0') and k[5] in '12':
  j=1 if k[5]=='1' else 2 if k[-1]=='V' else 3
  m=float(ps[j][4]);note='PETG 1,27 från skivning';v+=m
 else:
  m=p.Volume()*.00785;note='Förenklat stål 7,85 utan gängprofil';z+=m
 r.append([k,'Halsfäste',0,'K',m,*p.Center().toTuple(),c.Shape.matrixOfInertia(p)[1][1]*m/p.Volume(),note])
r.append(['Bandreserv','Halsfäste',0,'K',2.,112,0,264,2100,'Antaget för två band'])
save('Massor',r)
print('mass',v,z,v+z+2,'old',old,'new',grams(r),grams(r)-old)
