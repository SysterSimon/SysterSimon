from system17 import *
from collections import defaultdict
def tab(n,head,rows):
 with open(out/'Data'/(n+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(rows)
def label(r):
 n,cat,_,_,_,*parts=r;source=parts[-1]
 if cat=='Reserv':return 'Monteringsreserv och kablage'
 if cat=='Halsenhet':return 'Befintligt huvud och hals'
 if cat in ['Dräkt','Tillägg','Bukreserv','Stjärt'] or source=='M16 tyg' or 'Öglor och lim' in n:return 'Dräkt, buk och övriga uppskattningar'
 if source in ['case','Schablon','M32 schablon 22 g'] or '688ZZ' in n:return 'Schabloner för köpdelar'
 if source in ['M08','M31','nut','steel','M35','R36']:return 'Tidigare modellvärden'
 return 'Geometri och materialdensitet'
def calc(root):
 d=list(csv.reader((root/'Data/Massor.csv').open(),delimiter=';'))[1:]
 total=sum(float(r[4]) for r in d)
 H=sum(float(r[8]) for r in d if r[3]=='H' and r[2]=='1')
 wheel=sum(float(r[4]) for r in d if r[1] in ('Hjul','Hjulmodul'))
 print(root.name,len(d),total,H,wheel)
 return d,total,H,wheel
old,m0,I0,W0=calc(out.parent/'Krakan-M39');new,m1,I1,W1=calc(out)
for key,f in [('Kallor',label),('Kategorier',lambda r:r[1])]:
 table=defaultdict(lambda:[0,0])
 for i,data in enumerate([old,new]):
  for r in data:table[f(r)][i]+=float(r[4])
 rows=[[name,*a,a[0]-a[1]] for name,a in sorted(table.items(),key=lambda item:-item[1][1])]
 if key=='Kallor':
  print(rows)
  tab('Kallor-del','Del;Gram;Viktgrund;Tidigare notering',[[r[0],r[4],label(r),r[9]] for r in new])
 tab(key,'Grupp;M39 g;M40 g;Sparat g',rows)
print('inertia',I1/I0-1)
def scenario(tag,motor,pack,extra):
 m=m1+2*(motor-104)+pack-180+extra
 return [tag,motor,pack,extra,m,2400-m]
r=[scenario('Grundfall',104,180,0),scenario('Tyngre hjulmotorer',115,180,0),scenario('Tyngre 3S-paket',104,200,0),scenario('Motorer och paket',115,200,0),scenario('Dessutom 10 g extra',115,200,10)]
print(r)
tab('Viktfall','Räknefall;Per motor g;Paket g;Extra g;Total g;Kvar g',r)
tab('System','Storhet;M39;M40',[['Total g',m0,m1],['Marginal g',2400-m0,2400-m1],['Hjul och hjulmodul g',W0,W1],['Tröghetsmoment per hjul g mm2',I0,I1]])
